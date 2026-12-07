## REQUIREMENTS
- fastapi: Framework for creating APIs.
- uvicorn: ASGI server that runs our FastAPI application.
- python-multipart: Allows FastAPI to receive uploaded files through multipart form data.

## WHY This Structure?
- main.py: Main entry point of our application.
- routes/: Contains API endpoints.
- services/: Contains actual business logic.
- __init__.py: Helps Python recognize these directories as packages.
- requirements.txt: Stores project dependencies.

### Command To run the app.
``` uvicorn app.main:app --reload ```

## Install PyMuPDF
- Command: ```pip install pymupdf```

## What is PyMuPDF?
PyMuPDF is a Python library used to work with PDF files.

It allows us to:
- Open PDF documents.
- Read individual pages.
- Extract text.
- Extract images.
- Access document metadata.