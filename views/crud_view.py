import customtkinter as ctk
import tkinter.ttk as ttk
from controllers.livre_controller import(
    ajouter_livre,
    afficher_livres,
    modifier_livre,
    supprimer_livre,
    rechercher_livres
)

class CrudView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both" , expand=True)
        self.creer_interface()

    def creer_interface(self):
        #une boite horizantale
        frame_recherche = ctk.CTkFrame(self)
        frame_recherche.pack(fill="x" , padx=10 , pady=10)
        # zone de text
        self.entry_recherche = ctk.CTkEntry(
            frame_recherche,
            placeholder_text="🔍 Rechercher..." ,
            width=400
        )
        self.entry_recherche.pack(side="left" , padx=10 , pady=10)
        #button recherche 
        ctk.CTkButton(
            frame_recherche,
            text="Rechercher",
            command=self.rechercher ).pack(side="left" , padx=5)
        # boite pour les button
        frame_button = ctk.CTkFrame(self)
        frame_button.pack(fill="x" , padx=10 , pady=10)
        ctk.CTkButton(
            frame_button,
            text="➕ Ajouter",
            command=self.ouvrir_formulaire_ajout
        ).pack(side="left", padx=10 ,pady=10)

        ctk.CTkButton(
            frame_button ,
            text="✏️ Modifier",
            command=self.ouvrir_formulaire_modification
        ).pack(side="left", padx=5 ,pady=10)

        ctk.CTkButton(
            frame_button,
            text="🗑️ Supprimer",
            fg_color="red",
            hover_color="darkred",
            command=self.supprimer,
        ).pack(side="left" , padx=10 ,pady=10)

        # partie tableau pour l affichage
        frame_tableau = ctk.CTkFrame(self)
        frame_tableau.pack(fill="both" , expand=True , padx=10 , pady=10)
        #les colones 
        colones = ("id","titre","auteur","categorie","annee","quantite","statut")
        self.tableau = ttk.Treeview(
            frame_tableau,
            columns= colones,
            show="headings"
        )
        #titre des colones
        self.tableau.heading("id", text="ID")
        self.tableau.heading("titre", text="Titre")
        self.tableau.heading("auteur", text="Auteur")
        self.tableau.heading("categorie", text="Categorie")
        self.tableau.heading("annee", text="Annee")
        self.tableau.heading("quantite", text="Quantite")
        self.tableau.heading("statut", text="Statut")

        #largeur des colone
        self.tableau.column("id", width=40)
        self.tableau.column("titre", width=200)
        self.tableau.column("auteur", width=150)
        self.tableau.column("categorie", width=100)
        self.tableau.column("annee", width=60)
        self.tableau.column("quantite", width=70)
        self.tableau.column("statut", width=100)

        self.tableau.pack(fill="both",expand=True)
        #charger les livre au demarrage
        self.charger_livres()

    def charger_livres(self):
            for ligne in self.tableau.get_children():
                self.tableau.delete(ligne)

            livres= afficher_livres()
            for livre in livres :
                self.tableau.insert("","end",values=(
                    livre["id"],
                    livre["titre"],
                    livre["auteur"],
                    livre["categorie"],
                    livre["annee_publication"],
                    livre["quantite_disponible"],
                    livre["statut"]
                ))

    def rechercher(self):
            mot_cle = self.entry_recherche.get()
            if mot_cle == "" :
                self.charger_livres()
                return
            livres= rechercher_livres(mot_cle)
            for ligne in self.tableau.get_children():
                self.tableau.delete(ligne)
            for livre in livres :
                self.tableau.insert("","end",values=(
                    livre["id"],
                    livre["titre"],
                    livre["auteur"],
                    livre["categorie"],
                    livre["annee_publication"],
                    livre["quantite_disponible"],
                    livre["statut"]
                ))

    def get_livre_selectionne(self):
            selection = self.tableau.selection()
            if not selection :
                return None
            valeurs = self.tableau.item(selection[0],"values")
            return valeurs
        
    def supprimer(self):
            livre = self.get_livre_selectionne()
            if livre is None:
                print("❌ Sélectionne un livre d'abord !")
                return
            id_livre = livre[0]
            supprimer_livre(id_livre)
            self.charger_livres()

    def ouvrir_formulaire_ajout(self):
         #creer la fenetre 
         popup = ctk.CTkToplevel(self)
         popup.title("➕ Ajouter un livre")
         popup.geometry("400x400")

         #les champs
         ctk.CTkLabel(popup,text="Titre :").pack(pady=5)
         entry_titre = ctk.CTkEntry(popup,width=300)
         entry_titre.pack()
         
         ctk.CTkLabel(popup,text="Auteur :").pack(pady=5)
         entry_auteur = ctk.CTkEntry(popup,width=300)
         entry_auteur.pack()

         ctk.CTkLabel(popup,text="Categorie :").pack(pady=5)
         entry_categorie = ctk.CTkEntry(popup,width=300)
         entry_categorie.pack()

         ctk.CTkLabel(popup,text="Année :").pack(pady=5)
         entry_annee = ctk.CTkEntry(popup,width=300)
         entry_annee.pack()

         ctk.CTkLabel(popup,text="Quantité :").pack(pady=5)
         entry_quantite = ctk.CTkEntry(popup,width=300)
         entry_quantite.pack()

         ctk.CTkLabel(popup, text="Statut :").pack(pady=5)
         statut_var = ctk.StringVar(value="disponible")
         ctk.CTkOptionMenu(
              popup,
              values=["disponible","emprunté","réservé"],
              variable=statut_var,
              width=300
         ).pack()

         def enregistrer():
              titre = entry_titre.get().strip()
              auteur = entry_auteur.get().strip()
              categorie = entry_categorie.get().strip()
              annee = entry_annee.get().strip()
              quantite = entry_quantite.get().strip()
              statut = statut_var.get().strip()
              
              #verifier le champs obligatoire
              if titre == "" or auteur == "" or categorie == "" :
                   ctk.CTkLabel(popup, text="❌ Titre, Auteur et Quantité sont obligatoires !" , text_color="red").pack()
                   return
              #verifier que annee et quantite sont des nombres
              if not annee.isdigit() or not quantite.isdigit() :
                   ctk.CTkLabel(popup, text="❌ Année et Quantité doivent être des nombres !" , text_color="red").pack()
                   return
              ajouter_livre(titre, auteur, categorie, int(annee), int(quantite), statut)
              self.charger_livres()
              popup.destroy()
              
        #bouttons
         ctk.CTkButton(popup , text="Annuler", command=popup.destroy).pack(side="left" , padx=20 ,pady=20)
         ctk.CTkButton(popup , text="Enregistrer", command=enregistrer).pack(side="left" , padx=20 ,pady=20)

    def ouvrir_formulaire_modification(self):
         livre = self.get_livre_selectionne()
         if livre is None :
              print("❌ Sélectionne un livre d'abord !")
              return
         
         popup = ctk.CTkToplevel(self)
         popup.title("✏️ Modifier un livre")
         popup.geometry("400x400")

         ctk.CTkLabel(popup, text="Titre :").pack(pady=5)
         entry_titre = ctk.CTkEntry(popup, width=300)
         entry_titre.insert(0, livre[1])
         entry_titre.pack()

         ctk.CTkLabel(popup, text="Auteur :").pack(pady=5)
         entry_auteur = ctk.CTkEntry(popup, width=300)
         entry_auteur.insert(0, livre[2])
         entry_auteur.pack()

         ctk.CTkLabel(popup, text="Categorie :").pack(pady=5)
         entry_categorie = ctk.CTkEntry(popup, width=300)
         entry_categorie.insert(0, livre[3])
         entry_categorie.pack()

         ctk.CTkLabel(popup, text="Annee :").pack(pady=5)
         entry_annee = ctk.CTkEntry(popup, width=300)
         entry_annee.insert(0, livre[4])
         entry_annee.pack()

         ctk.CTkLabel(popup, text="Quantite :").pack(pady=5)
         entry_quantite = ctk.CTkEntry(popup, width=300)
         entry_quantite.insert(0, livre[5])
         entry_quantite.pack()

         ctk.CTkLabel(popup, text="Statut :").pack(pady=5)
         statut_var = ctk.StringVar(value=livre[6])
         ctk.CTkOptionMenu(
              popup,
              values=["disponible", "emprunté", "réservé"],
              variable=statut_var,
              width=300
         ).pack()

         def enregistrer():
              titre = entry_titre.get().strip()
              auteur = entry_auteur.get().strip()
              categorie = entry_categorie.get().strip()
              annee = entry_annee.get().strip()
              quantite = entry_quantite.get().strip()
              statut = statut_var.get().strip()

              if titre == "" or auteur == "" or categorie == "" :
                   ctk.CTkLabel(popup, text="❌ Titre, Auteur et Quantité sont obligatoires !" ,text_color="red").pack()
                   return
              if not annee.isdigit() or not quantite.isdigit() :
                   ctk.CTkLabel(popup, text="❌ Année et Quantité doivent être des nombres !", text_color="red").pack()
                   return
              
              modifier_livre(livre[0], titre, auteur, categorie, int(annee), int(quantite), statut)
              self.charger_livres()
              popup.destroy()
              
              

         ctk.CTkButton(popup, text="Annuler", command=popup.destroy).pack(side="left", pady=20 , padx=20)
         ctk.CTkButton(popup, text="Enregistrer", command=enregistrer).pack(side="right" , padx=20, pady=20)
