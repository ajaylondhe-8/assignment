class student:
    def __init__(self,name,student_id,course,email_id):
        self.name=name
        self.student_id=student_id
        self.course=course
        self.email_id=email_id
    def introduction(self):
        print(f" Name : {self.name} \n Student Id : {self.student_id} \n Course : {self.course} \n Email Id:{self.email_id}" )

ajay=student("Ajay","1234","FSD","xyz@gmail.com")
ajay.introduction()