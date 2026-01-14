from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import fitz  

from app.ai_service import analisar_email_com_ia

app = FastAPI(title="Email AI Classifier")

#  CORS (React → FastAPI)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def ler_pdf(upload_file: UploadFile) -> str:
    with fitz.open(stream=upload_file.file.read(), filetype="pdf") as doc:
        texto = ""
        for page in doc:
            texto += page.get_text()
    return texto.strip()


@app.post("/analisar-email")
async def analisar_email(
    text: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None)
):
    if not text and not file:
        return {
            "error": "Envie um texto ou um arquivo (.txt ou .pdf)"
        }

    # Arquivo TXT
    if file and file.filename.endswith(".txt"):
        email_text = (await file.read()).decode("utf-8")

    #  Arquivo PDF
    elif file and file.filename.endswith(".pdf"):
        email_text = ler_pdf(file)

    #  Texto direto
    else:
        email_text = text

    resultado = analisar_email_com_ia(email_text)

    return resultado


