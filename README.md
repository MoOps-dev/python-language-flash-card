# Python Language Flash Card
Practice the most used 1000 words of FIVE different languages with word pronunciation, Language Flash Card is a project inspired from
Dr Angela Yu Python Course on Udemy with improved functionality and Multilanguage support.

## Language practices within this project:
- Tkinter library   
- GUI with Tkinter
- OOP
- Lists, dictionaries, loops
- MultiLanguage 
- Keyword arguments with '**kwargs'
    ```` python
    def __init__(self, **kwargs):
        self.main = kwargs.get("main")
        self.fl = kwargs.get("fl")
        self.sl = kwargs.get("sl")
    ````
- Google text to speech, BytesIO and Pygame Libraries:
    ```` python
    def play_tts(text, lang):
        """Pronounces the word on the card using google text to speech (required internet connection)"""
        try:
            from gtts import gTTS
            tts = gTTS(text=text, lang=lang)
            audio_bytes_io = io.BytesIO()
            tts.write_to_fp(audio_bytes_io)
            audio_bytes_io.seek(0)  # Rewind the BytesIO object to the beginning
    
            # Initialize pygame mixer
            pygame.mixer.init()
    
            # Load the audio from BytesIO
            pygame.mixer.music.load(audio_bytes_io, "mp3")  # Specify format if necessary

            # Play the audio
            pygame.mixer.music.play()
        except gTTSError:
            pass
    ````
- Working with CSV files using Pandas Library:
    ```` python
    df = pd.read_csv(f"data/{self.fl}/{self.sl}_words.csv")
    ````

## App Features:
- Choose from Two first language options to view the app and practice the second language (English, Arabic).
- Choose from Five second language options to practice the 1000 most used words of any chosen language (English, Arabic, French, German, Turkish).
- Hear the correct pronunciation of the word on the card using Google Text to Speech (requires internet connection).
- Dynamic Multilingual support.
- When the user clicks the 'right' button after viewing the card the word will be removed temporarily from the word list, However when the user clicks the 'wrong' button the word will be moved to the end of the list for a chance to pick and practice is again.

## Resources:
- Images are provided within the 100 days of code Python course by Dr Angela Yu.
- Word lists from Hermit Dave's FrequencyWords 2018 repo on GitHub: https://github.com/hermitdave/FrequencyWords
- Word translation using Google Translate. However, it needs revising and improving so contributors are welcome :)

## App Preview:

![Python Language Flash Card](https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExdzB0emRta2d4ajN2NW54OGw3NHc1b2NzYWJ5aTMxeGYwcjZqaDV4MyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/JgtxAFwgnjCktcDzD1/giphy.gif)

![Python Language Flash Card](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExc3VkeHd0dW9vdmRtZGI2MGZ5c3BmcDdkeHZhZDBtbDZpMng0aHVhNSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/9jb0UCGwvy8fpNGEZf/giphy.gif)