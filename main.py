from card_class import Card
from ui_class import MainScreen
import pandas as pd

# ---------------------------- UI SETUP ------------------------------- #
main = MainScreen()
main.bind("<Configure>", main.move_child_with_parent)

main.mainloop()