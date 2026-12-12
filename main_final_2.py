
from PyQt6.QtWidgets import *
from grade_logic import *
from gui_final_2 import *

def main():
    application = QApplication([])
    window = GradeLogic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()