class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
print("Person Name:", person("Bob", 30).name, "Age:", person("Bob", 30).age)    
class student(person):
    def __init__(self, name, age, grade):
        self.grade = grade
        super().__init__(name, age)
print("Student Name:", student("Alice", 20, "A").name, "Age:", student("Alice", 20, "A").age, "Grade:", student("Alice", 20, "A").grade)