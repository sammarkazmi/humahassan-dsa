import os
import json

class Student:
    def __init__(self, roll_no, name, department, marks, age, class_name):
        self.roll_no = roll_no
        self.name = name
        self.department = department
        self.marks = marks
        self.age = age
        self.class_name = class_name

    def to_dict(self):
        return {
            "roll_no": self.roll_no,
            "name": self.name,
            "department": self.department,
            "marks": self.marks,
            "age": self.age,
            "class": self.class_name
        }

    @staticmethod
    def from_dict(data):
        return Student(
            data["roll_no"],
            data["name"],
            data["department"],
            data["marks"],
            data["age"],
            data["class"]
        )

class SchoolManagementSystem:
    def __init__(self):
        self.students = []
        self.filename = "students_data.json"
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)
                    self.students = [Student.from_dict(item) for item in data]
            except:
                self.students = []

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    def linear_search_by_roll_no(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def add_student(self, roll_no, name, department, marks, age, class_name):
        if self.linear_search_by_roll_no(roll_no):
            return False
        student = Student(roll_no, name, department, marks, age, class_name)
        self.students.append(student)
        self.save_data()
        return True

    def remove_student(self, roll_no):
        student = self.linear_search_by_roll_no(roll_no)
        if student:
            self.students.remove(student)
            self.save_data()
            return True
        return False

    def update_student(self, roll_no, name=None, department=None, marks=None, age=None, class_name=None):
        student = self.linear_search_by_roll_no(roll_no)
        if not student:
            return False
        if name:
            student.name = name
        if department:
            student.department = department
        if marks is not None:
            student.marks = marks
        if age:
            student.age = age
        if class_name:
            student.class_name = class_name
        self.save_data()
        return True

    def display_all_students(self):
        if not self.students:
            print("\nNo students found.")
            return
        print("\n" + "="*80)
        print(f"{'Roll No':<10} {'Name':<15} {'Department':<12} {'Marks':<8} {'Age':<6} {'Class':<8}")
        print("-"*80)
        for student in self.students:
            print(f"{student.roll_no:<10} {student.name:<15} {student.department:<12} {student.marks:<8} {student.age:<6} {student.class_name:<8}")
        print("="*80)

    def display_student(self, student):
        if not student:
            print("\nStudent not found.")
            return
        print("\n" + "="*50)
        print(f"Roll No: {student.roll_no}")
        print(f"Name: {student.name}")
        print(f"Department: {student.department}")
        print(f"Marks: {student.marks}")
        print(f"Age: {student.age}")
        print(f"Class: {student.class_name}")
        print("="*50)

def main():
    system = SchoolManagementSystem()
    
    while True:
        print("\n" + "="*50)
        print("SCHOOL MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Update Student")
        print("4. Search Student by Roll No")
        print("5. Display All Students")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            print("\n--- Add Student ---")
            roll_no = input("Enter Roll No: ")
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            marks = input("Enter Marks: ")
            age = input("Enter Age: ")
            class_name = input("Enter Class: ")
            
            try:
                marks = float(marks)
                age = int(age)
                if system.add_student(roll_no, name, department, marks, age, class_name):
                    print("\nStudent added successfully!")
                else:
                    print("\nStudent with this Roll No already exists!")
            except ValueError:
                print("\nInvalid input! Marks should be a number and Age should be an integer.")
        
        elif choice == "2":
            print("\n--- Remove Student ---")
            roll_no = input("Enter Roll No to remove: ")
            if system.remove_student(roll_no):
                print("\nStudent removed successfully!")
            else:
                print("\nStudent not found!")
        
        elif choice == "3":
            print("\n--- Update Student ---")
            roll_no = input("Enter Roll No to update: ")
            student = system.linear_search_by_roll_no(roll_no)
            if not student:
                print("\nStudent not found!")
                continue
            
            print("\nLeave blank to keep current value")
            print(f"Current Name: {student.name}")
            name = input("New Name: ") or None
            print(f"Current Department: {student.department}")
            department = input("New Department: ") or None
            print(f"Current Marks: {student.marks}")
            marks_input = input("New Marks: ")
            marks = float(marks_input) if marks_input else None
            print(f"Current Age: {student.age}")
            age_input = input("New Age: ")
            age = int(age_input) if age_input else None
            print(f"Current Class: {student.class_name}")
            class_name = input("New Class: ") or None
            
            if system.update_student(roll_no, name, department, marks, age, class_name):
                print("\nStudent updated successfully!")
            else:
                print("\nUpdate failed!")
        
        elif choice == "4":
            print("\n--- Search Student ---")
            roll_no = input("Enter Roll No to search: ")
            student = system.linear_search_by_roll_no(roll_no)
            system.display_student(student)
        
        elif choice == "5":
            system.display_all_students()
        
        elif choice == "6":
            print("\nExiting System. Goodbye!")
            break
        
        else:
            print("\nInvalid choice! Please try again.")

if __name__ == "__main__":
    main()