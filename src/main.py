from tkinter import Tk
from gui import TextToSpeechGUI
from tts_engine import TextToSpeechEngine

def main():
    # Initialize the TTS engine
    tts_engine = TextToSpeechEngine()

    # Create the main application window
    root = Tk()
    root.title("Text to Speech Application")

    # Initialize the GUI
    app = TextToSpeechGUI(root, tts_engine)

    # Start the main event loop
    root.mainloop()

if __name__ == "__main__":
    main()