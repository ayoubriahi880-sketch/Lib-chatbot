class Livre:
    def __init__(self, titre, auteur, categorie, annee_publication, quantite_disponible, statut, id=None):
        self.id = id
        self.titre = titre
        self.auteur = auteur
        self.categorie = categorie
        self.annee_publication = annee_publication
        self.quantite_disponible = quantite_disponible
        self.statut = statut
        
    def __str__(self):
        return f"{self.titre} - {self.auteur} ({self.annee_publication})"