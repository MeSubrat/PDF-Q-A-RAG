import pymupdf

def extract_text_from_pdf(file_path: str):

    # Open the PDF document
    document = pymupdf.open(file_path)

    extracted_pages = []

    # Iterate through every page
    for page_number, page in enumerate(document):

        # Extract text from the current page
        text = page.get_text()

        extracted_pages.append({
            "page_number": page_number + 1,
            "text": text
        })

    # Close the PDF document
    document.close()

    return extracted_pages
