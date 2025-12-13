import psycopg
""""
try:
    conn = psycopg.connect(
        dbname="rag_chatbot",
        user="postgres",
        password="Essra01",
        host="localhost",
        port=5432
    )
    cur = conn.cursor()
    print("Connexion réussie !")
except Exception as e:
    print("Erreur de connexion :", e)


# Création de la table documents
cur.execute("""
"""
CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,
    text TEXT NOT NULL,
    embedding VECTOR(1536)
)

conn.commit()
print("Table documents créée !")

# Fermer la connexion
cur.close()
conn.close()

"""
import os

corpus_folder_path = r"C:\GI3\Deep_learning_sante\CHATBOT_RAG\Chatbot-RAG\data\corpus\TRANS_TXT"

print("Chemin absolu :", os.path.abspath(corpus_folder_path))

if os.path.exists(corpus_folder_path):
    print("Le dossier existe !")
else:
    print("Le dossier n'existe pas. Vérifie le chemin.")
