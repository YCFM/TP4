class model_file:
    def __init__(self):
        self.data = {}   # dictionnaire: nom ➜ (prenom, tel)

    def ajouter(self, familyname, firstname, tel):
        self.data[familyname] = (firstname, tel)
        return f"{familyname} ajouté"

    def rechercher(self, familyname):
        return self.data.get(familyname, None)

    def get_all(self):
        return self.data
