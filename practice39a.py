class CollegeStudent:
    college_name="LPU"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_college(cls,new_college):
        cls.college_name=new_college
s1=CollegeStudent("Mausam Kumar")
s2=CollegeStudent("Rahul Kumar")
print(s1.college_name,s2.college_name)
CollegeStudent.change_college("IIT Bombay")
print(s1.college_name,s2.college_name)