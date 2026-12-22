class A:
    L=[]
    def __init__(self,name):
        self.name = name
    def add_ability(self,ability):
        self.L.append(ability)
    def display(self):
        print(f"charancter name: {self.name}\nability: {L}")
c1=A("BOOM")
c1.add_ability("NUKE")
c1.display()

