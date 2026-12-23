from pypdf import PdfReader
from gtts import gTTS

class Reader:
    def __init__(self, book):
        # 1. Extract text from the PDF
        reader = PdfReader(book)
        full_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

        # 2. Convert text to audio and save as MP3
        tts = gTTS(text=full_text)
        tts.save("./static/audio/audiobook.mp3")