class Student:
    def __init__(self, name, reg_no):
        self.name = name
        self.reg_no = reg_no

    def display(self):
        print("Name:", self.name, "| Register number:", self.reg_no)

students = []

def add_student():
    name = input("Enter name: ")
    reg_no = input("Enter Register number: ")
    s = Student(name, reg_no)
    students.append(s)
    print("Student added successfully!")

def display_students():
    if not students:
        print("No students found.")
    else:
        for s in students:
            s.display()

def search_student():
    reg_no = input("Enter Register number to search: ")
    found = False
    for s in students:
        if s.reg_no == reg_no:
            s.display()
            found = True
            break
    if not found:
        print("Student not found.")

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        break
    else:
        print("Invalid choice!")
        
        