import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Load environment variables
load_dotenv()

# Chroma database directory
DB_DIRECTORY = "chroma_db"


####################################
# Create Vector Store
####################################
def create_vector_store(pdf_path):

    # Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create vector database
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIRECTORY
    )

    vector_db.persist()

    return vector_db


####################################
# Create RAG Chain
####################################
def get_chain():

    if not os.path.exists(DB_DIRECTORY):
        raise Exception(
            "No vector database found. Please upload a PDF first."
        )

    # Embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load existing Chroma DB
    vector_db = Chroma(
        persist_directory=DB_DIRECTORY,
        embedding_function=embeddings
    )

    # Retriever
    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    # Gemini LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.2
    )

    # Prompt
    prompt = ChatPromptTemplate.from_template(
        """
You are a helpful AI assistant.

Use ONLY the provided context to answer the question.

If the answer is not available in the context, say:

"I could not find the answer in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""
    )

    # LCEL Chain
    chain = (
        {
            "context": retriever,
            "question": lambda x: x
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain


####################################
# Ask Question
####################################
def ask_question(question):

    chain = get_chain()

    response = chain.invoke(question)

    return response