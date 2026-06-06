import customtkinter as ctk
from chatbot.chatbot_controller import poser_question

class ChatbotView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        self.creer_interface()

    def creer_interface(self):
        ctk.CTkLabel(self, text="🤖 Chatbot Bibliothèque",font=("Arial", 18 , "bold")).pack(pady=10)

        #zone de message
        self.zone_message = ctk.CTkTextbox(self, state="disabled")
        self.zone_message.pack(fill="both", expand=True , pady=10, padx=10)

        #zone de saisie en bas
        frame_saisie = ctk.CTkFrame(self)
        frame_saisie.pack(fill="x", pady=10, padx=10)
        self.entry_question = ctk.CTkEntry(
            frame_saisie,
            placeholder_text="Ecris ta question ...",
            width=500
        )
        self.entry_question.pack(side="left", padx=10, pady=10)
        self.entry_question.bind("<Return>", self.envoyer)

        ctk.CTkButton(
            frame_saisie,
            text="Envoyer",
            command=self.envoyer
        ).pack(side="left", pady=5)

        #message bienvenue
        self.ajouter_message("🤖 Bonjour ! Je suis votre assistant bibliothèque. Posez-moi une question sur les livres !")

    def ajouter_message(self,message):
            self.zone_message.configure(state="normal")
            self.zone_message.insert("end", message + "\n\n")
            self.zone_message.configure(state="disabled")
            self.zone_message.see("end")

    def envoyer(self, event=None):
            question = self.entry_question.get().strip()

            if question == "":
                return
            
            #affiche la question de l'utilisateur
            self.ajouter_message(f"👤 Toi : {question}")

            #vide le champ
            self.entry_question.delete(0,"end")

            #affiche le champ
            self.ajouter_message("🤖 En cours de réflexion...")

            #affiche la reponse
            reponse = poser_question(question)
            self.ajouter_message(f"🤖 Assistant : {reponse}")