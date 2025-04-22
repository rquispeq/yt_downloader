import tkinter as tk
from gui.app import App
from PyQt5.QtWidgets import QApplication
import sys

def main():
    app_general = QApplication(sys.argv)
    app = App()
    app.show()
    sys.exit(app_general.exec_())

if __name__ == "__main__":
    main()