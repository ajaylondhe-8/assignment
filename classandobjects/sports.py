class sports:
    def __init__(self,name,team_size,equipment):
        self.name=name
        self.team_size=team_size
        self.equipment=equipment

    def details(self):
        print(f" Sports name : {self.name} \n Team Size   : {self.team_size} \n Equipment   : {self.equipment}")

cricket=sports("Cricket","11","Bat,Ball,stumps")

cricket.details()

