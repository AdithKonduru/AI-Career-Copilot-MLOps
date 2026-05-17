from pypdf import PdfReader
import tempfile


def load_pdf(uploaded_file):

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:

        temp_file.write(uploaded_file)

        temp_path = temp_file.name

    reader = PdfReader(temp_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text