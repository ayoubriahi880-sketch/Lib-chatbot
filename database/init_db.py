from database.connexion import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS livres(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   titre TEXT NOT NULL,
                   auteur TEXT NOT NULL,
                   categorie TEXT,
                   annee_publication INTEGER,
                   quantite_disponible INTEGER DEFAULT 1,
                   statut TEXT DEFAULT "disponible" CHECK (statut IN ("disponible", "emprunté", "réservé"))
                   )
        """)
    conn.commit()
    conn.close()
    print("✅ Base de données initialisée.")

    