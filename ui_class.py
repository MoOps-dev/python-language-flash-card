from tkinter import *

from constants import BACKGROUND_COLOR
from PIL import Image, ImageTk


class MainScreen(Tk):
    def __init__(self):
        super().__init__()

        self.title("Flash Card (TR-EN) Edition")
        self.config(background=BACKGROUND_COLOR, pady=20, padx=50)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        self.resizable(False, False)
        self.geometry(f"500x450+{x - 160}+{y - 100}")

        image_width = 400  # Desired new width
        image_height = 250  # Desired new height

        front_image = Image.open("images/card_front.png")
        back_image = Image.open("images/card_back.png")

        resized_image_front = front_image.resize((image_width, image_height), Image.Resampling.LANCZOS)
        resized_image_back = back_image.resize((image_width, image_height), Image.Resampling.LANCZOS)

        self.card_image_front = ImageTk.PhotoImage(resized_image_front)
        self.card_image_back = ImageTk.PhotoImage(resized_image_back)

        self.canvas = Canvas(self, width=400, height=250, highlightthickness=0, background=BACKGROUND_COLOR)
        self.canvas_image = self.canvas.create_image(0, 0, image=self.card_image_front, anchor="nw")
        self.canvas.grid(row=0, column=0, columnspan=3)

        right_image = PhotoImage(file="images/right.png")
        wrong_image = PhotoImage(file="images/wrong.png")

        self.wrong_button = Button(self, image=wrong_image, highlightthickness=0, background=BACKGROUND_COLOR, relief="flat")
        self.wrong_button.image = wrong_image
        self.wrong_button.grid(row=2, column=0)

        self.right_button = Button(self, image=right_image, highlightthickness=0, background=BACKGROUND_COLOR, relief="flat")
        self.right_button.image = right_image
        self.right_button.grid(row=2, column=2)

        self.language = self.canvas.create_text(200 , 80, text="", anchor="center", font=("Arial", 20, "normal"))
        self.word = self.canvas.create_text(200, 120, text="", anchor="center", font=("Arial", 24, "bold"))

        self.counter = Label(text="5" ,background=BACKGROUND_COLOR, highlightthickness=0, font=("Arial", 25, "bold"), anchor="center", pady=10)
        self.counter.grid(row=1, column=0, columnspan=3)

        self.update()

    def update_card_info(self, lang, word):
        if lang == 0:
            self.canvas.itemconfig(self.language, text="Turkish")
        else:
            self.canvas.itemconfig(self.language, text="English")

        self.canvas.itemconfig(self.word, text=word)

    def update_canvas_bg(self, direction):
        if direction == 0:
            self.canvas.itemconfig(self.canvas_image, image=self.card_image_front)
        else:
            self.canvas.itemconfig(self.canvas_image, image=self.card_image_back)

        self.canvas.update()