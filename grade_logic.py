from PyQt6.QtWidgets import *
from gui_final_2 import *
import csv
import statistics

class GradeLogic(QMainWindow, Ui_MainWindow):
    def __init__(self, ):
        super().__init__()


        self.setupUi(self)
        self.low = self.label_6  # low
        self.high = self.label  # high
        self.mid = self.label_7  # mid
        self.attemps = self.attemps
        self.plainTextEdit_2 = self.plainTextEdit_2  # error
        self.name1 = self.name
        self.grade1 = self.grade_1
        self.grade2 = self.grade_2
        self.grade3 = self.grade_3
        self.grade4 = self.lineEdit_6
        self.pushButton_2.clicked.connect(self.submit1)
        self.pushButton.clicked.connect(self.submit)
        self.text_and_error = self.plainTextEdit_2

    def submit(self):
        ''' this function handles getting the grades and calculating the high, low, and median values.
        :param grades: a list of grades entered by the user
        :param name: the name of the student
        :param low: the lowest grade
        :param mid: the median 
        :param high: the highest grade
        '''
        grades = []

        for grade in [self.grade1, self.grade2, self.grade3, self.grade4]:
            txt = grade.text()

            if txt != "":
                try:
                    
                    grades.append(float(txt))#this may not be changing to reable text
                    
                except ValueError:
                    self.text_and_error.setPlainText("please put a number.")
                    return


        grades.sort()

        n = len(grades)

        if n == 0:
            self.text_and_error.setText("No grades entered.")
            return

        low = grades[0]
        high = grades[-1]
        mid = grades[len(grades)//2]
        
        #if n >= 3:
         #   mid = sum(grades[1:-1]) / (n - 2)
        #elif n == 2:
         #   mid = grades[len(grades)/2]
        ##   mid = grades[0]

        
        self.low.setText(str(low))
        self.high.setText(str(high))

        self.mid.setText(str(mid))

        self.text_and_error.setPlainText(f"Low={low}, Mid={mid}, High={high}")
        

        grade_book ={}
        a = high-10
        b = high-20
        c = high-30
        d = high-40
        the_grade = ""
        for i in range(len(grades)):
            if grades[i] > a:
                the_grade = "a"
                grade_book[grades[i]] = the_grade
            elif grades[i] < b:
                the_grade = "b"
                grade_book[grades[i]] = the_grade
            elif grades[i] > c:
                the_grade = "c"
                grade_book[grades[i]] = the_grade
            elif grades[i] < d:
                the_grade = "d"
                grade_book[grades[i]] = the_grade
            else:
                the_grade = "f"
                grade_book[grades[i]] = the_grade
        grade_book_values = list(grade_book.values())


        with open("data.csv", "w", newline="") as f:

            
            writer = csv.writer(f)
            writer.writerow(["name", "low", "mid", "high"])
            writer.writerow([self.name.text(), low, mid, high])
            writer.writerow([grades])
            writer.writerow([grade_book_values])
            







    def submit1(self):
        '''
        this function handles checking the value for names and the number of attemps entered
        :param name: the name of the student
        :param attemps: the value that the user entered for the number of student they want to use
        :param grade1: the first grade input field
        :param grade2: the second grade input field
        :param grade3: the third grade input field
        :param grade4: the fourth grade input field
        :param text_and_error: the area for error codes and final results
        :param low: the lowest grade
        :param mid: the median grade
        :param high: the highest grade
        '''
        try:
            attemps = int(self.attemps.text().strip())
        except ValueError:
            self.text_and_error.setPlainText("please put a number 1 2 3 or 4 and a name")
            return
        try:

         if self.name.text() and self.name.text().isalpha():
            name = self.name.text().split

        
         if attemps == 1:
            self.grade1.setEnabled(True)
         elif attemps == 2:
            self.grade1.setEnabled(True)
            self.grade2.setEnabled(True)
         elif attemps == 3:
            
            self.grade1.setEnabled(True)
            self.grade2.setEnabled(True)
            self.grade3.setEnabled(True)
         elif attemps == 4:
             self.grade1.setEnabled(True)
             self.grade2.setEnabled(True)
             self.grade3.setEnabled(True)
             self.grade4.setEnabled(True)
        except ValueError:
            self.text_and_error.setPlainText("please put in letters with spaces.")
            return



    def __str__(self):
        return f' low = {self.low.text()} median = {self.mid.text()} high = {self.high.text()}'





