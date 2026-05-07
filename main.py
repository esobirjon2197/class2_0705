class Student:
    def __init__(self, name, age, grade, password):
        self.name = name
        self.age = age
        self._grade = grade
        self.__password = password

    def study(self, hours):
        self._grade += hours

    def check_password(self, pw):
        print(pw == self.__password)

    def info(self):
        print(f"{self.name} Grade:{self._grade}")


# TEST
s1 = Student("Ali", 18, 70, "1234")

s1.study(10)
s1.info()

s1.check_password("1234")
s1.check_password("0000")
