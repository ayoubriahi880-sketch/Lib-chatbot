from database.connexion import get_connection


#ajouter un livre
def ajouter_livre(titre, auteur , categorie , annee_publication , quantite_disponible , statut ="disponible"):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
                   INSERT INTO livres(titre, auteur, categorie, annee_publication, quantite_disponible, statut)
                   VALUES(?,?,?,?,?,?)
                   """,(titre, auteur , categorie , annee_publication , quantite_disponible, statut))

    conn.commit()
    conn.close()
    print("✅ Livre ajouté avec succès.") 

# afficher tous les livres
def afficher_livres():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM livres")
    livres = cursor.fetchall()
    conn.close()
    return livres

#modifier un livre 
def modifier_livre(id, titre, auteur , categorie , annee_publication , quantite_disponible , statut):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
                   UPDATE livres
                   SET titre = ?, auteur = ? , categorie = ?, annee_publication = ?, quantite_disponible = ?, statut = ?
                   WHERE id = ?  
                   """,(titre, auteur , categorie , annee_publication , quantite_disponible , statut , id))
    
    conn.commit()
    conn.close()
    print("✅ Livre modifié avec succès.")

# supprimer un livre
def supprimer_livre(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM livres WHERE id = ?",(id,))
    if cursor.fetchone() is None:
        print("❌ Aucun livre trouvé avec cet ID.")
        conn.close()
        return 

    cursor.execute("DELETE FROM livres WHERE id=?",(id,))
    conn.commit()
    conn.close()
    print("✅ Livre supprimé avec succès.")

#recherche un livre
def rechercher_livres(mot_cle):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
                   SELECT * FROM livres
                   WHERE titre LIKE ? OR auteur like ? OR CAST(id AS TEXT) = ?
                   """,(f"%{mot_cle}%" , f"%{mot_cle}%" ,mot_cle))

    livres = cursor.fetchall()
    conn.close()
    return livres

def get_statistiques():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM livres")
    total= cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM livres WHERE statut='disponible'")
    disponibles = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM livres WHERE statut='emprunté'")
    empruntes= cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM livres WHERE statut='réservé'")
    reserves= cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT categorie) FROM livres")
    categories = cursor.fetchone()[0]
    conn.close()
    return{
        "total" : total,
        "disponibles": disponibles,
        "empruntes": empruntes,
        "reserves": reserves,
        "categories": categories
    }
      