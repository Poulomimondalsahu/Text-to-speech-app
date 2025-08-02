import pyttsx3

class TextToSpeechEngine:
    def __init__(self):
        self.engine = pyttsx3.init()

    def getProperty(self, name):
        return self.engine.getProperty(name)

    def setProperty(self, name, value):
        self.engine.setProperty(name, value)

    def say(self, text):
        self.engine.say(text)

    def runAndWait(self):
        self.engine.runAndWait()