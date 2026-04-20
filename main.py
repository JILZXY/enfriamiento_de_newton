# main.py

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from ui.app import App

if __name__ == "__main__":
    app = App()
    app.mainloop()