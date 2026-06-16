#schoolsystem
class Person:
    def walk(self):
        print("I can walk")

class  Teacher(Person):
    def teach(self):
        print("I can teach")
        
class Student(Person):
    def learn(self):
        print("I can learn")
        
class StudentTeacher(Teacher, Student):
    def work(self):
        print("I can work")
        
#objects
person = Person()
teacher = Teacher()
student = Student()
student_teacher = StudentTeacher()

# Testing the methods
person.walk()
teacher.teach()
student.learn()
student_teacher.work()