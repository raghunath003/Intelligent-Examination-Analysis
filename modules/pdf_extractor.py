
import pdfplumber
import io

def extract_text_from_pdf(pdf_file):

    extracted_text = []

    try:
        pdf_bytes = pdf_file.getvalue()
        pdf_stream = io.BytesIO(pdf_bytes)

        with pdfplumber.open(pdf_stream) as pdf:

            for page_number, page in enumerate(pdf.pages, start=1):

                text = page.extract_text()

                if text:
                    extracted_text.append(
                        f"\n--- Page {page_number} ---\n{text}"
                    )

        return "\n".join(extracted_text)

    except Exception as e:
        return f"ERROR: {str(e)}"
