class teacher:
    def __init__(self,name,subject,employid,experince,):
        self.name=name
        self.subject=subject
        self.employid=employid
        self.exprience=experince
        
    def introduction(self):
       return print(f" I am {self.name} and i teach {self.subject}.")
    def information(self):
        return print(f" employid : {self.employid} \n experince : {self.exprience}.")

ajay=teacher("Ajay","fsd","0123","2 years")

ajay.introduction()
ajay.information()
