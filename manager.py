import csv
import os
class StudentManager:
    def __init__(self):
        self.filename = "students.csv"

    def add_student(self):
        sid = input("Enter ID: ")
        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if row and row[0] == sid:
                        print("ID already exists!")
                        return

        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([sid, name, grade])

        print("Student Added Successfully!")

    def view_students(self):
        with open(self.filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)

    def update_student(self):
        print("Update Student")

    def delete_student(self):
        print("Delete Student")