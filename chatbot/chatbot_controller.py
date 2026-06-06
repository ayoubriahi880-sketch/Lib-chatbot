from database.connexion import get_connection
from chatbot.gemini_api import demander_gemini

def get_contexte_bibliotheque():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM livres")
    livres = cursor.fetchall()
    conn.close()

    contexte = "Voici les livres de notre bibliothèque :\n"
    for livre in livres :
        contexte += f"- ID:{livre['id']} | Titre:{livre['titre']} | Auteur:{livre['auteur']} | Catégorie:{livre['categorie']} | Année:{livre['annee_publication']} | Quantité:{livre['quantite_disponible']} | Statut:{livre['statut']}\n"

    return contexte
    
def poser_question(question):
    contexte = get_contexte_bibliotheque()

    prompt = f"""
Tu es un assistant intelligent pour une bibliothèque.
Réponds toujours en français.
Utilise UNIQUEMENT les données ci-dessous pour répondre.
Si le livre n'existe pas dans la liste, dis-le clairement .

{contexte}

Question : {question}
"""    
    reponse = demander_gemini(prompt)
    return reponse
