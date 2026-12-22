import io
from pypdf import PdfReader


class FileService:
    """Extracts readable text from uploaded PDF, TXT, and Markdown files."""

    def extract_text(self, uploaded_file, max_chars: int = 12000) -> str | None:
        """
        Reads an uploaded Streamlit file object and returns extracted text.
        """
        if uploaded_file is None:
            return None

        filename = uploaded_file.name.lower()
        raw_bytes = uploaded_file.getvalue()

        try:
            if filename.endswith(".pdf"):
                reader = PdfReader(io.BytesIO(raw_bytes))
                pages = [page.extract_text() or "" for page in reader.pages]
                text = "\n\n".join(pages).strip()
            elif filename.endswith((".txt", ".md", ".py", ".json", ".csv")):
                text = raw_bytes.decode("utf-8", errors="ignore").strip()
            else:
                return None

            return text[:max_chars] if text else None
        except Exception:
            return None
