
# Class de la class, lol

class card:
    def __init__(self, Matiere, Question, Reponse):
        self.Matiere = Matiere
        self.Question = Question
        self.Reponse = Reponse

    def Get_Matiere(self):
        return self.Matiere

    def Get_Question(self):
        return self.Question

    def Get_Reponsse(self):
        return self.Reponse

    def __repr__(self):
        return f"[{self.Matiere}] Q: {self.Question} | R: {self.Reponse}"
