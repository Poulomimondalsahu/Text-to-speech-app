from tkinter import Tk, Label, Text, Button, StringVar, OptionMenu, messagebox
import pyttsx3

class TextToSpeechGUI:
    def __init__(self, root, tts_engine):
        self.root = root
        self.tts_engine = tts_engine
        root.title("Text to Speech Application")

        self.label = Label(root, text="Enter text:")
        self.label.pack()

        self.text_input = Text(root, height=10, width=50)
        self.text_input.pack()

        self.voice_var = StringVar(root)
        self.voice_var.set("Select Voice")  # default value

        self.voice_options = self.get_voice_options()
        self.voice_menu = OptionMenu(root, self.voice_var, *self.voice_options)
        self.voice_menu.pack()

        self.speak_button = Button(root, text="Speak", command=self.speak)
        self.speak_button.pack()

        self.quit_button = Button(root, text="Quit", command=root.quit)
        self.quit_button.pack()

    def get_voice_options(self):
        voices = self.tts_engine.getProperty('voices')
        return [voice.name for voice in voices]

    def speak(self):
        text = self.text_input.get("1.0", "end-1c").strip()
        selected_voice = self.voice_var.get()

        if not text:
            messagebox.showwarning("Input Required", "Please enter some text to speak.")
            return

        if selected_voice == "Select Voice":
            messagebox.showwarning("Voice Required", "Please select a voice.")
            return

        # Set the selected voice
        for voice in self.tts_engine.getProperty('voices'):
            if voice.name == selected_voice:
                self.tts_engine.setProperty('voice', voice.id)
                break

        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

if __name__ == "__main__":
    root = Tk()
    tts_engine = pyttsx3.init()
    app = TextToSpeechGUI(root, tts_engine)
    root.mainloop()