from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client_groq = Groq()

def decoupage_fichier(dossiers):
    dossier = Path(dossiers)
    contenue = []
    for element in dossier.iterdir():
        if element.is_file() and element.suffix in [".txt"]:
            with open(element, "r", encoding="utf-8") as fichier:
                for paragraph in fichier.read().split("\n\n"):
                    if paragraph.strip():
                        contenue.append((element.name, paragraph.strip()))
    return contenue

def indexer_documents(contenue):
    client = chromadb.PersistentClient(path="base_vecteurs")
    modele_embedding = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="paraphrase-multilingual-MiniLM-L12-v2"
    )
    collection = client.get_or_create_collection(
        name="mes_cours",
        embedding_function=modele_embedding
    )
    documents = []
    metadatas = []
    ids = []

    for place in range(0, len(contenue)):
        documents.append(contenue[place][1])
        metadatas.append({"source": contenue[place][0]})
        ids.append(f"id_{place}")
    collection.upsert(documents=documents, metadatas=metadatas, ids=ids)

def rechercher_cours(question, nb_resultats=3):
    client = chromadb.PersistentClient(path="base_vecteurs")
    modele_embedding = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="paraphrase-multilingual-MiniLM-L12-v2"
    )
    collection = client.get_collection(
        name="mes_cours",
        embedding_function=modele_embedding
    )

    resultats = collection.query(
        query_texts=[question],
        n_results=nb_resultats
    )

    textes = resultats["documents"][0]
    sources = resultats["metadatas"][0]

    # On construit une chaîne de texte avec les extraits et on la RENVOIE (return)
    contexte = ""
    for i in range(len(textes)):
        contexte += f"[Source : {sources[i]['source']}]\n{textes[i]}\n\n"
    return contexte

def poser_question(question):
    contexte = rechercher_cours(question)

    prompt = f"""Tu es un assistant de révision. Réponds à la question en utilisant UNIQUEMENT les extraits de cours ci-dessous. Cite toujours le nom du fichier source. Si l'information n'est pas dans les extraits, dis simplement que tu ne sais pas.

EXTRAITS DE COURS :
{contexte}

QUESTION :
{question}"""

    reponse = client_groq.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}]
    )

    print(reponse.choices[0].message)

# --- Exécution ---
mes_chunks = decoupage_fichier("data")
indexer_documents(mes_chunks)

# On appelle poser_question (et non plus rechercher_cours)
poser_question("le python existe ?")