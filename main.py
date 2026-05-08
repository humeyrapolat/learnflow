import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langfuse.langchain import CallbackHandler
load_dotenv()

# 1. PDF yükle ve chunk'la
loader = PyPDFLoader("test.pdf")
pages = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(pages)

# 2. Embedding + FAISS
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(chunks, embeddings)
vectorstore.save_local("faiss_index")

# 3. FAISS'i yükle
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# 4. Retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 5. Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)
# LangFuse callback handler
langfuse_handler = CallbackHandler()

# LangFuse callback handler
langfuse_handler = CallbackHandler()
# 6. Prompt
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
# 7. Chain — LCEL ile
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

# 8. Soru sor
soru = "Yazarlar, makine öğrenmesi modellerinin yaşam bilimlerinde 'güvenilir' (trustworthy) kabul edilebilmesi için neden sadece detaylı raporlamanın yeterli olmadığını, bunun yerine neden kod ve veri paylaşımını zorunlu kılan standartları savunduklarını açıklayabilir misin?"
cevap = chain.invoke(
    soru,
    config={"callbacks": [langfuse_handler]}
)
print(f"\n🤖 Answer:\n{cevap}")