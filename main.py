from card_class import Card
from ui_class import MainScreen
import pandas as pd

# ---------------------------- UI SETUP ------------------------------- #
main = MainScreen()

# ---------------------------- CARD FUNCTIONALITY ------------------------------- #
card = Card(main=main, canvas=main.canvas)
card.pick()

main.right_button.config(command=card.correct)
main.wrong_button.config(command=card.wrong)

main.mainloop()