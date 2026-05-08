from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv

load_dotenv()

# Embedding modeli — bir kere yükle, hep kullan
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def build_rag_chain(pdf_path: str):
    """PDF'den RAG chain oluşturur"""
    
    loader = PyPDFLoader(pdf_path)
    pages = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(pages)
    
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
    )
    
    prompt = PromptTemplate(
        template="""You are an academic paper assistant.
Answer the question using only the context below.
If the answer is not in the context, say "This information is not in the paper."
Do not use your own knowledge. Always answer in the same language as the question.

Context:
{context}

Question: {question}

Answer:
""",
        input_variables=["context", "question"]
    )
    
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
    
    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain


def ask_question(chain, soru: str) -> str:
    langfuse_handler = CallbackHandler()
    return chain.invoke(
        soru,
        config={"callbacks": [langfuse_handler]}
    )