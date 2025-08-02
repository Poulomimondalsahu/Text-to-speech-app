# Text-to-Speech Application

This project is a simple Text-to-Speech (TTS) application built using Python's `pyttsx3` library for speech synthesis and `Tkinter` for the graphical user interface (GUI). The application allows users to input text and convert it to speech with customizable voice settings.

## Features

- Offline text-to-speech conversion
- User-friendly GUI for easy interaction
- Voice customization options (rate, volume, and voice selection)

## Project Structure

```
text_to_speech_app
├── src
│   ├── main.py          # Entry point of the application
│   ├── gui.py           # GUI components and user interactions
│   ├── tts_engine.py    # TTS engine functionality
│   └── config.py        # Configuration settings
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd text_to_speech_app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python src/main.py
   ```

2. Enter the text you want to convert to speech in the input field.

3. Adjust the voice settings as desired (rate, volume, voice type).

4. Click the "Speak" button to hear the text spoken aloud.

## Voice Customization

The application allows users to customize the following voice properties:

- **Rate**: Speed of speech (default is 200 words per minute).
- **Volume**: Loudness of the speech (range from 0.0 to 1.0).
- **Voice**: Select from available voices on your system.

## License

This project is open-source and available under the MIT License.