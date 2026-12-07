
import os
import shutil
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.pdf_service import extract_text_from_pdf


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    # Validate file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}.pdf"

    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    try:
        # Save uploaded PDF
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract PDF text
        extracted_pages = extract_text_from_pdf(file_path)

        if not any(page["text"].strip() for page in extracted_pages):
            raise HTTPException(
                status_code=422,
                detail="No extractable text found in PDF"
            )

        return {
            "message": "PDF uploaded successfully",
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "pages": extracted_pages
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )

    finally:
        file.file.close()
