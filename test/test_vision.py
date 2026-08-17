import os
from dotenv import load_dotenv
from google import genai
from PIL import Image

# 1. Charger la clé API
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Initialiser le client officiel
client = genai.Client(api_key=api_key)

# 3. Charger l'image du frigo depuis ton dossier
print("Chargement de l'image du réfrigérateur...")
photo_frigo = Image.open("frigo.jpg")

# 4. Envoyer l'image et la consigne à l'IA (en utilisant gemini-3.6-flash qui gère la vision)
print("Analyse de l'image par l'IA en cours...\n")
response = client.models.generate_content(
    model='gemini-3.6-flash',
    contents=[
        photo_frigo,
        "Analyse cette photo de réfrigérateur. Fais-moi une liste à puces claire des aliments que tu y vois."
    ]
)

# 5. Afficher le résultat
print("--- RÉSULTAT DE L'ANALYSE ---")
print(response.text)