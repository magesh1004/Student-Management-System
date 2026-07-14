class Student:
    def __init__(self,name,rollno,course,marks):
        self.name=name
        self.rollno=rollno
        self.course=course
        self.marks=marks

    def display(self):
        print(f"{self.name}\t{self.rollno}\t{self.course}\t{self.marks}")


class StudentMS:
    def __init__(self):
        self.students=[]

    def add_student(self):
        name=input("Enter the name :")
        rollno=int(input("Enter the rollno :"))
        course=input("Enter the course :")
        marks=int(input("Enter the mark in percentage :"))

        student=Student(name,rollno,course,marks)
        self.students.append(student)
        print("Student added successfully")

    def display_student(self):
        if len(self.students) == 0:
            print("No student record found!")
            return

        print("\nname\t rollno \t course \t marks")
        print("-----------------------------")
        for s in self.students:
            s.display()

    def search_student(self):
        rollno=int(input("Enter roll no to search student: "))
        for s in self.students:
            if s.rollno == rollno:
                print("Student Found")
                s.display()
                return
        print("student not found!")

    def update_student(self):
        rollno=int(input("Enter roll no to update student: "))
        for s in self.students:
            if s.rollno == rollno:
                s.name=input("Enter new name: ")
                s.course=input("Enter new course: ")
                s.marks=int(input("Enter the new mark in percentage: "))
                print("Student updated successfully!")
                return
        print("student not found!")

    def delete_student(self):
        rollno=int(input("Enter roll no to delete student: "))
        for s in self.students:
            if s.rollno == rollno:
                self.students.remove(s)
                print("student deleted successfully")
                return
            print("student not found!")


obj=StudentMS()

while True:
    print("-------Student Management System----------")
    print("1.Add Student")
    print("2.Dispaly Student")
    print("3.search Student")
    print("4.Update Student")
    print("5.Delete Student")
    print("6.Exit")

    choice = int(input("Enter the above choice: "))

    if choice == 1:
        obj.add_student()
    elif choice == 2:
        obj.display_student()
    elif choice == 3:
        obj.search_student()
    elif choice == 4:
        obj.update_student()
    elif choice == 5:
        obj.delete_student()
    elif choice == 6:
        print("Thank you student")
        break
    else:
        print("Invalid choice")











                
