# Configuration settings for the Text-to-Speech application

DEFAULT_VOICE_ID = 'com.apple.speech.synthesis.voice.Alex'  # Default voice ID (change based on available voices)
DEFAULT_RATE = 150  # Default speech rate
DEFAULT_VOLUME = 1.0  # Default volume (0.0 to 1.0)

# List of available voices (to be populated dynamically in the application)
AVAILABLE_VOICES = []  # This will be filled by the TTS engine at runtime

# Other constants
WINDOW_TITLE = "Text to Speech Application"
WINDOW_SIZE = "400x300"  # Default window size
BUTTON_TEXT = "Speak"  # Text for the speak button
TEXT_INPUT_PLACEHOLDER = "Enter text here..."  # Placeholder for text input field