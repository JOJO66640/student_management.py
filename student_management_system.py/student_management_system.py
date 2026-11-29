class Student:
    def __init__(self, name, student_id, email, age, department, marks=None):
        self.name = name
        self.student_id = student_id
        self.__email = email          # Private attribute (Encapsulation)
        self.age = age
        self.department = department
        self.__marks = marks if marks is not None else []  # Private attribute

    # Getter and Setter for private email (Encapsulation)
    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.__email = new_email
        else:
            print("Invalid email address!")

    # Getter and Setter for private marks
    def get_marks(self):
        return self.__marks

    def add_mark(self, mark):
        if 0 <= mark <= 100:
            self.__marks.append(mark)
        else:
            print("Mark must be between 0 and 100.")

    # Method Overloading using *args (works with 0, 1, or multiple extra/new marks)
    def calculate_result(self, *extra_marks, passing_mark=40):
        all_marks = list(self.__marks) + list(extra_marks)
        if not all_marks:
            return "No marks available"

        avg = sum(all_marks) / len(all_marks)
        status = "Passed" if avg >= passing_mark else "Failed"

        if avg >= 80:
            grade = "A+"
        elif avg >= 70:
            grade = "A"
        elif avg >= 60:
            grade = "A-"
        elif avg >= 50:
            grade = "B"
        elif avg >= 40:
            grade = "C"
        else:
            grade = "F"

        return f"Average: {avg:.2f} | Grade: {grade} | Status: {status}"

    def get_student_type(self):
        return "General Student"

    def display_info(self):
        print(f"Name        : {self.name}")
        print(f"Student ID  : {self.student_id}")
        print(f"Email       : {self.__email}")
        print(f"Age         : {self.age}")
        print(f"Department  : {self.department}")
        print(f"Student Type: {self.get_student_type()}")
        print(f"Result      : {self.calculate_result()}")


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    # Overriding display_info to include semester
    def display_info(self):
        super().display_info()
        print(f"Semester    : {self.semester}")


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic, marks=None):
        super().__init__(name, student_id, email, age, department, marks)
        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    # Overriding display_info to include research_topic
    def display_info(self):
        super().display_info()
        print(f"Research    : {self.research_topic}")


# --- Demonstration of OOP Concepts ---
if __name__ == "__main__":
    # 1. Class & Object creation
    ug_student = UndergraduateStudent(
        name="Jarif Hasan",
        student_id="UG-101",
        email="jarif.ug@example.com",
        age=19,
        department="Computer Science",
        semester="2nd Semester",
        marks=[85, 78, 90]
    )

    grad_student = GraduateStudent(
        name="Nadia Rahman",
        student_id="GR-205",
        email="nadia.gr@example.com",
        age=24,
        department="Data Science",
        research_topic="AI-Driven Financial Forecasting",
        marks=[88, 92, 84]
    )

    print("=== Student Details ===")
    ug_student.display_info()
    print("-" * 35)
    grad_student.display_info()

    # 2. Polymorphism (same method called on different objects -> different output)
    print("\n=== Polymorphism Demo (get_student_type) ===")
    students = [ug_student, grad_student]
    for s in students:
        print(f"{s.name} -> {s.get_student_type()}")

    # 3. Method Overloading (*args & default parameter)
    print("\n=== Method Overloading Demo (calculate_result) ===")
    print("Default marks only       :", ug_student.calculate_result())
    print("With 1 extra mark (95)   :", ug_student.calculate_result(95))
    print("With multiple marks + pass :", ug_student.calculate_result(80, 75, passing_mark=50))

    # 4. Encapsulation (accessing/updating private __email via getter/setter)
    print("\n=== Encapsulation Demo ===")
    print("Current email:", ug_student.get_email())
    ug_student.set_email("jarif.new@example.com")
    print("Updated email:", ug_student.get_email())