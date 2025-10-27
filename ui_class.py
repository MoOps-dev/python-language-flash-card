##########################################
######### Language Flash Card ##########
###### Project by Mohamed Ibrahim ######
# github: https://github.com/MoOps-dev #
########################################

from tkinter import *
from card_class import Card
from constants import BACKGROUND_COLOR, LANG
from PIL import Image, ImageTk
from tkinter import messagebox

class MainScreen(Tk):
    """Handles all UI elements and some UI functionality"""
    def __init__(self):
        super().__init__()

        self.card_window = None

        self.title("Language Flash Card")
        self.config(background=BACKGROUND_COLOR, pady=20, padx=40)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        self.resizable(False, False)
        self.geometry(f"570x200+{x - 200}+{y - 100}") # set the windows dimensions and location on the screen on first launch

        # define the first language radio buttons - required for multilanguage support
        self.fl_option = StringVar()
        self.fl_option.set("en_source")

        # create and place main screen elements on the screen
        self.fl_label = Label(text=f"{LANG[self.fl_option.get()]['fl_select']}", anchor="center", background=BACKGROUND_COLOR, highlightthickness=0, font=("Arial", 12, "bold"))
        self.fl_label.grid(row=0, column=1, columnspan=3)

        self.radio_ar = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['ar_source']}", variable=self.fl_option, value="ar_source", command=self.on_radio_select, background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)
        self.radio_en = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['en_source']}", variable=self.fl_option, value="en_source", command=self.on_radio_select, background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)

        self.radio_ar.grid(row=1, column=3)
        self.radio_en.grid(row=1, column=1)

        self.fl_option.set("en_source")  # Sets "English" first language as initially selected

        self.sl_label = Label(text=f"{LANG[self.fl_option.get()]['sl_select']}", anchor="center", background=BACKGROUND_COLOR, highlightthickness=0, font=("Arial", 12, "bold"))
        self.sl_label.grid(row=2, column=1, columnspan=3)

        self.sl_option = StringVar()

        self.radio_ar2 = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['ar']}", variable=self.sl_option, value="ar", command=self.on_radio_select,
                                background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)
        self.radio_en2 = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['en']}", variable=self.sl_option, value="en", command=self.on_radio_select,
                                background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)
        self.radio_fr = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['fr']}", variable=self.sl_option, value="fr", command=self.on_radio_select,
                               background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)
        self.radio_de = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['de']}", variable=self.sl_option, value="de", command=self.on_radio_select,
                               background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)
        self.radio_tr = Radiobutton(self, text=f"{LANG[self.fl_option.get()]['tr']}", variable=self.sl_option, value="tr", command=self.on_radio_select,
                               background=BACKGROUND_COLOR, font=("Arial", 12, "normal"), padx=10)

        self.radio_ar2.grid(row=3, column=4)
        self.radio_en2.grid(row=3, column=1)
        self.radio_fr.grid(row=3, column=2)
        self.radio_de.grid(row=3, column=3)
        self.radio_tr.grid(row=3, column=0)

        self.sl_option.set("ar")  # Sets "Arabic" practice language as initially selected

        self.start_button = Button(self, text=f"{LANG[self.fl_option.get()]['start']}", width=35, height=2, highlightthickness=0, anchor="center")
        self.start_button.grid(row=5, column=1, columnspan=3, pady=15)
        self.start_button.config(command=self.launch_button)

    def launch_button(self):
        """Opens the practice window and starts the flash card practice"""

        # make sure first language and practice language are different
        if self.fl_option.get() == "ar_source" and self.sl_option.get() == "ar":
            messagebox.showerror(title=f"{LANG[self.fl_option.get()]['invalid_selection']}", message=f"{LANG[self.fl_option.get()]['invalid_message']}")
            return

        if self.fl_option.get() == "en_source" and self.sl_option.get() == "en":
            messagebox.showerror(title=f"{LANG[self.fl_option.get()]['invalid_selection']}", message=f"{LANG[self.fl_option.get()]['invalid_message']}")
            return

        # create the card practice window and all its elements
        if not self.card_window:
            self.card_window = Toplevel(self)
            self.card_window.title("Language Flash Card Practice")
            self.card_window.resizable(False, False)
            self.card_window.config(background=BACKGROUND_COLOR, padx=50, pady=20)
            self.card_window.wm_transient(self)
            self.card_window.bind("<Destroy>", self.destroy_child)

            x = self.winfo_x()
            y = self.winfo_y()
            if self.fl_option.get() == "ar_source":
                self.card_window.geometry(f"500x450+{x + 530}+{y - 0}")
            else:
                self.card_window.geometry(f"500x450+{x + 580}+{y - 0}")


            image_width = 400  # Desired new width
            image_height = 250  # Desired new height

            front_image = Image.open("images/card_front.png")
            back_image = Image.open("images/card_back.png")

            resized_image_front = front_image.resize((image_width, image_height), Image.Resampling.LANCZOS)
            resized_image_back = back_image.resize((image_width, image_height), Image.Resampling.LANCZOS)

            self.card_window.card_image_front = ImageTk.PhotoImage(resized_image_front)
            self.card_window.card_image_back = ImageTk.PhotoImage(resized_image_back)

            self.card_window.canvas = Canvas(self.card_window, width=400, height=250, highlightthickness=0, background=BACKGROUND_COLOR)
            self.card_window.canvas_image = self.card_window.canvas.create_image(0, 0, image=self.card_window.card_image_front, anchor="nw")
            self.card_window.canvas.grid(row=0, column=0, columnspan=3)

            right_image = PhotoImage(file="images/right.png")
            wrong_image = PhotoImage(file="images/wrong.png")

            self.card_window.wrong_button = Button(self.card_window, image=wrong_image, highlightthickness=0, background=BACKGROUND_COLOR, relief="flat")
            self.card_window.wrong_button.image = wrong_image
            self.card_window.wrong_button.grid(row=2, column=0)

            self.card_window.right_button = Button(self.card_window, image=right_image, highlightthickness=0, background=BACKGROUND_COLOR, relief="flat")
            self.card_window.right_button.image = right_image
            self.card_window.right_button.grid(row=2, column=2)

            self.card_window.language = self.card_window.canvas.create_text(200 , 80, text="", anchor="center", font=("Arial", 20, "normal"))
            self.card_window.word = self.card_window.canvas.create_text(200, 120, text="", anchor="center", font=("Arial", 24, "bold"))
            self.card_window.used = self.card_window.canvas.create_text(200, 180, text="", anchor="center", font=("Arial", 12, "normal"))

            self.card_window.counter = Label(self.card_window, text="" ,background=BACKGROUND_COLOR, highlightthickness=0, font=("Arial", 25, "bold"), anchor="center", pady=10)
            self.card_window.counter.grid(row=1, column=0, columnspan=3)

            card = Card(main=self, fl=self.fl_option.get(), sl=self.sl_option.get())
            card.pick()
            self.card_window.right_button.config(command=card.correct)
            self.card_window.wrong_button.config(command=card.wrong)

        else: # book windows is already open close and destroy it
            self.card_window.destroy()
            self.destroy_child("")

    def update_counter(self, text):
        """This function is used by the card class to update the text of the counter"""
        if self.card_window.counter:
            self.card_window.counter.config(text=text)

    def move_child_with_parent(self, event):
        """Binds the card window movement to the parent window 'MainScreen'."""
        if self.card_window is not None:
            x = self.winfo_x()
            y = self.winfo_y()
            if self.fl_option.get() == "ar_source":
                self.card_window.geometry(f"500x450+{x + 530}+{y - 0}")
            else:
                self.card_window.geometry(f"500x450+{x + 580}+{y - 0}")

    def destroy_child(self, event):
        """Destroys the card window"""
        if self.card_window:
            self.card_window = None

    def on_radio_select(self):
        """Applies changes to the language of the app upon radio button selection change"""
        self.radio_ar.config(text=f"{LANG[self.fl_option.get()]['ar_source']}")
        self.radio_en.config(text=f"{LANG[self.fl_option.get()]['en_source']}")
        self.radio_ar2.config(text=f"{LANG[self.fl_option.get()]['ar']}")
        self.radio_en2.config(text=f"{LANG[self.fl_option.get()]['en']}")
        self.radio_fr.config(text=f"{LANG[self.fl_option.get()]['fr']}")
        self.radio_de.config(text=f"{LANG[self.fl_option.get()]['de']}")
        self.radio_tr.config(text=f"{LANG[self.fl_option.get()]['tr']}")
        self.fl_label.config(text=f"{LANG[self.fl_option.get()]['fl_select']}")
        self.sl_label.config(text=f"{LANG[self.fl_option.get()]['sl_select']}")
        self.sl_label.config(text=f"{LANG[self.fl_option.get()]['sl_select']}")
        self.start_button.config(text=f"{LANG[self.fl_option.get()]['start']}")

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width - self.winfo_reqwidth()) // 2
        y = (screen_height - self.winfo_reqheight()) // 2

        if self.fl_option.get() == "ar_source":
            self.geometry(f"520x200")
        else:
            self.geometry(f"570x200")

        if self.card_window:
            self.card_window.destroy()
            self.destroy_child('')

    def update_card_info(self, lang, word, times):
        """Updates card text (Language, Word, Number of times the word was used)"""
        if lang == 0:
            self.card_window.canvas.itemconfig(self.card_window.language, text=f"{LANG[self.fl_option.get()][self.sl_option.get()]}")
            self.card_window.canvas.itemconfig(self.card_window.used, text=f"{LANG[self.fl_option.get()]["repeated"]}: {times} {LANG[self.fl_option.get()]["times"]}")
        else:
            self.card_window.canvas.itemconfig(self.card_window.language, text=f"{LANG[self.fl_option.get()][self.fl_option.get()]}")
            self.card_window.canvas.itemconfig(self.card_window.used, text=f"{LANG[self.fl_option.get()]["repeated"]}: {times} {LANG[self.fl_option.get()]["times"]}")

        self.card_window.canvas.itemconfig(self.card_window.word, text=word)

    def update_canvas_bg(self, direction):
        """Updates card image (Flipping the card)"""
        if direction == 0:
            self.card_window.canvas.itemconfig(self.card_window.canvas_image, image=self.card_window.card_image_front)
        else:
            self.card_window.canvas.itemconfig(self.card_window.canvas_image, image=self.card_window.card_image_back)
