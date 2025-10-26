import io
import random
import pandas as pd
import pygame
from gtts import gTTSError


def play_tts(text, lang):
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


class Card:
    def __init__(self, **kwargs):
        self.main = kwargs.get("main")
        self.canvas = kwargs.get("canvas")

        self.picked_card = None

        df = pd.read_csv("data/turkish_words.csv")
        self.word_list = df.values.tolist()

        self.countdown = 3

    def pick(self):
        self.main.update_canvas_bg(0)
        if self.word_list:
            random_card = random.choice(self.word_list)

            self.picked_card = {(self.word_list.index(random_card)): random_card}

            card_key = list(self.picked_card.keys())
            self.main.update_card_info(0, self.picked_card[card_key[0]][0])
            play_tts(self.picked_card[card_key[0]][0], "tr")

            self.countdown = 3
            self.start_counter()

    def start_counter(self):
        if self.countdown >= 0:
            self.main.counter.config(text= f"Time left: {self.countdown}")
            self.main.after(1000, self.start_counter)
            self.countdown -= 1
        else:
            self.main.counter.config(text="Did you know it?")
            self.flip_card()

    def flip_card(self):
        self.main.update_canvas_bg(1)
        card_key = list(self.picked_card.keys())
        self.main.update_card_info(1, self.picked_card[card_key[0]][1])

    def correct(self):
        if self.countdown > -1:
            pass
        else:
            card_key = list(self.picked_card.keys())
            self.word_list.remove(self.picked_card[card_key[0]])
            self.pick()

    def wrong(self):
        if self.countdown > -1:
            pass
        else:
            card_key = list(self.picked_card.keys())
            self.word_list.remove(self.picked_card[card_key[0]])
            self.word_list.append(self.picked_card[card_key[0]])
            self.pick()

