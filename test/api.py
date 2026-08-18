import os
from dotenv import load_dotenv
from google import genai

# 1. Charger les variables du fichier .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Initialiser le client officiel avec la clé
client = genai.Client(api_key=api_key)

# 3. Envoyer une requête avec gemini-2.0-flash
print("Envoi de la requête à l'IA en cours...\n")
response = client.models.generate_content(
    model='gemini-3.6-flash',
    contents="Bonjour, es-tu prêt à m'aider à cuisiner ? Réponds en une seule phrase."
)

# 4. Afficher la réponse
print("Réponse de l'IA :")
print(response.text)