import customtkinter as ctk
from controllers.livre_controller import get_statistiques

class DashboardView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both" , expand=True)
        self.creer_interface()

    def creer_interface(self):
        ctk.CTkLabel(self, text="📚 Tableau de Bord", font=("Arial", 24 , "bold")).pack(pady=20)

        #recuperer les stats
        stats = get_statistiques()

        #frame pour les cartes
        frame_cartes = ctk.CTkFrame(self)
        frame_cartes.pack(pady=20, padx=10)

        #les 4 cartes
        cartes = [
            ("📚 Total Livres", stats["total"], "#1f6aa5"),
            ("✅ Disponibles", stats["disponibles"], "#2d8a4e"),
            ("🔄 Empruntés", stats["empruntes"], "#a53d1f"),
            ("🔄 Réservés", stats["reserves"], "#EE82EE"),
            ("📂 Catégories", stats["categories"], "#7d3fa5")
        ]
        for titre, valeur, couleur in cartes :
            carte = ctk.CTkFrame(frame_cartes, fg_color=couleur, width=100 , height=120)
            carte.pack(side="left", padx=10, pady=10)
            carte.pack_propagate(False)

            ctk.CTkLabel(carte, text=str(valeur), font=("Arial", 36 , "bold"), text_color="white").pack(pady=15)
            ctk.CTkLabel(carte, text=titre, font=("Arial", 13), text_color="white").pack()