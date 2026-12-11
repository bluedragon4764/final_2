
from PyQt6.QtWidgets import *
from grade_logic import *
from untitled2 import *

def main():
    application = QApplication([])
    window = GradeLogic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()