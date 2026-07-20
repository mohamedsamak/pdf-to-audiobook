# pyrefly: ignore [missing-import]
import PyPDF2
# pyrefly: ignore [missing-import]
from gtts import gTTS
import os

def pdf_to_audiobook(pdf_path, audio_path="audiobook.mp3"):
    """
    Reads a PDF file, extracts the text, and converts it to an MP3 audiobook.
    """
    print(f"Reading '{pdf_path}'...")
    
    try:

        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            extracted_text = ""
            

            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                extracted_text += page.extract_text()
                
        if not extracted_text.strip():
            print("No text could be extracted from the PDF.")
            return

        print("Converting text to speech via Google TTS API... (This may take a moment)")
        


        tts = gTTS(text=extracted_text, lang='en', slow=False)
        

        tts.save(audio_path)
        print(f"Success! Audiobook saved as '{audio_path}'.")
        
    except FileNotFoundError:
        print(f"Error: The file '{pdf_path}' was not found. Please check the file name and path.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":

    pdf_filename = input("Enter the name of your PDF file (e.g., book.pdf): ")
    if pdf_filename:
        pdf_to_audiobook(pdf_filename)
  