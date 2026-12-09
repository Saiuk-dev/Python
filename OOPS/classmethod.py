class student:

    count = 0

    def __init__(self,name,gpa):
        self.name = self
        self.gpa = gpa
        student.count += 1

    #Instance method
    def get_info(self):
        return f"{self.name} {self.gpa}"

    @classmethod
    def fet_count(cls):
        return f"Total # of students: {cls.count}"

s1 = student("Sai",8.4)
s2 = student("Saii",8.6)
print(student.fet_count())