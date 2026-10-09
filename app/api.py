from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from app.rag import build_rag_chain, ask_question
import shutil
import os

app = FastAPI(
    title="LearnFlow API",
    description="PDF dosyalarına soru sorabildiğin RAG sistemi",
    version="1.0.0"
)

# Global chain — upload sonrası burada tutulur
chain = None
UPLOAD_DIR = "uploaded_pdfs"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class QuestionRequest(BaseModel):
    question: str


class QuestionResponse(BaseModel):
    question: str
    answer: str


class UploadResponse(BaseModel):
    message: str
    filename: str
    chunks_info: str


@app.get("/")
async def root():
    return {"status": "LearnFlow API çalışıyor 🚀"}


@app.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    """PDF yükle ve RAG chain'i hazırla"""
    global chain
    
    # Sadece PDF kabul et
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Sadece PDF dosyaları kabul edilir"
        )
    
    # PDF'i kaydet — filename'i sanitize et, path traversal'a izin verme
    safe_filename = os.path.basename(file.filename)
    pdf_path = os.path.join(UPLOAD_DIR, safe_filename)
    if not os.path.abspath(pdf_path).startswith(os.path.abspath(UPLOAD_DIR) + os.sep):
        raise HTTPException(status_code=400, detail="Geçersiz dosya adı")
    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    print(f"📄 PDF yüklendi: {file.filename}")
    print("🔄 RAG chain hazırlanıyor...")
    
    # Chain'i oluştur
    chain = build_rag_chain(pdf_path)
    
    print("✅ RAG chain hazır!")
    
    return UploadResponse(
        message="PDF başarıyla yüklendi ve işlendi!",
        filename=safe_filename,
        chunks_info="RAG chain hazır, soru sorabilirsiniz"
    )


@app.post("/ask", response_model=QuestionResponse)
async def ask(request: QuestionRequest):
    """Yüklenen PDF'e soru sor"""
    global chain
    
    # Önce PDF yüklenmeli
    if chain is None:
        raise HTTPException(
            status_code=400,
            detail="Önce /upload endpoint'i ile bir PDF yükleyin"
        )
    
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Soru boş olamaz"
        )
    
    cevap = ask_question(chain, request.question)
    
    return QuestionResponse(
        question=request.question,
        answer=cevap
    ) 