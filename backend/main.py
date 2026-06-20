from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from pdf_parser import extract_text_from_pdf
from llm_service import analyze_invoice

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AuditAI Running"
    }


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    pdf_bytes = await file.read()

    text = extract_text_from_pdf(pdf_bytes)

    print("========== PDF TEXT ==========")
    print(text[:3000])
    print("========== END ==========")

    result = analyze_invoice(text)

    return result