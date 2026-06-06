import customtkinter as ctk
from views.crud_view import CrudView
from views.chatbot_view import ChatbotView
from views.dashboard_view import DashboardView

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
class MainView(ctk.CTk):
    
    def __init__(self):
        super().__init__()

        #fenetre principal 
        self.title("📚 Bibliothèque Intelligente")
        self.geometry("1000x650")
        #sidebar a gauche
        self.sidebar = ctk.CTkFrame(self,width=200)
        self.sidebar.pack(side="left",fill="y",padx=10,pady=10)
        #zone peincipal
        self.main = ctk.CTkFrame(self)
        self.main.pack(side="left",fill="both",expand=True)

        ctk.CTkLabel(self.sidebar,text="📚 Bibliothèque",font=("Arial",18,"bold")).pack(pady=20)
        ctk.CTkButton(self.sidebar,text="🏠 Dashboard" ,command=self.afficher_dashboard).pack(pady=10,padx=10,fill="x")

        ctk.CTkButton(self.sidebar,text="📋 Livres" ,command=self.afficher_livre).pack(pady=10,padx=10,fill="x")

        ctk.CTkButton(self.sidebar,text="🤖 Chatbot IA" ,command=self.afficher_chatbot_IA).pack(pady=10,padx=10,fill="x")

        ctk.CTkButton(self.sidebar,text="🚪 Quitter" ,command=self.quitter).pack(pady=10,padx=10,fill="x",side="bottom")

    def effacer_main(self):
        for widget in self.main.winfo_children():
            widget.destroy()  


    def afficher_livre(self):
        self.effacer_main()
        CrudView(parent=self.main)

    def afficher_dashboard(self):
        self.effacer_main()
        DashboardView(parent=self.main)

    def afficher_chatbot_IA(self):
        self.effacer_main()
        ChatbotView(parent=self.main)
    
    def quitter(self):
        self.destroy()



        

if __name__ == "__main__":
    app = MainView()
    app.mainloop()

       