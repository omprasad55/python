class Student:
    class_year = 2024

    def __init__ (self, name: str, age: int):
        self.name = name
        self.age = age

student1 = Student("Spongebob", 30)
student2 = Student("Patrick", 35)
student3: Student = Student(name ='volvo', age = '12')

print(student3.name)
print(student1.name)
print(student2.age)
print(Student.class_year)