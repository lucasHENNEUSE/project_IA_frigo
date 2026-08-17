import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from google import genai
from PIL import Image
import pydantic
from typing import List

# 1. Chargement de l'environnement et configuration de l'API Gemini
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# 2. Initialisation de l'application FastAPI
app = FastAPI(
    title="API Frigo Intelligent & Recettes",
    description="API complète : Recette populaire, recette de chef et alternative anti-gaspi basée sur le frigo.",
    version="2.0.0"
)

# Schéma Pydantic pour structurer la réponse finale attendue par ton application
class RecetteAlternativeReponse(pydantic.BaseModel):
    plat_demande: str
    ingredients_detectes_frigo: List[str]
    recette_populaire: str
    recette_chef_etoile: str
    recette_alternative_anti_gaspi: str
    explication_coherence: str

@app.get("/")
def accueil():
    return {"message": "Bienvenue sur l'API de recettes intelligentes ! Le serveur est opérationnel."}

@app.post("/generer-recettes", response_model=RecetteAlternativeReponse)
def generer_recettes_intelligentes(plat_souhaite: str):
    image_path = "frigo.jpg"
    
    if not os.path.exists(image_path):
        raise HTTPException(
            status_code=404, 
            detail="Fichier 'frigo.jpg' introuvable dans le dossier du projet."
        )
    
    try:
        # Chargement de l'image du frigo
        photo_frigo = Image.open(image_path)
        
        # Prompt expert pour guider l'agent IA sur la logique métier demandée
        prompt_expert = f"""
        Tu es un chef cuisinier expert et un agent anti-gaspi intelligent.
        L'utilisateur souhaite cuisiner le plat suivant : "{plat_souhaite}".
        
        Analyse la photo de son réfrigérateur fournie pour identifier les ingrédients disponibles.
        
        Ensuite, génère un contenu structuré respectant exactement le schéma demandé comprenant :
        1. La liste des ingrédients détectés dans le frigo.
        2. La recette classique la mieux notée sur le net pour ce plat.
        3. Une version revisitée de ce même plat par un grand chef étoilé.
        4. Une proposition de recette alternative cohérente qui adapte le plat en utilisant en priorité les ingrédients disponibles dans le frigo (avec des substitutions logiques et savoureuses si certains éléments manquent).
        5. Une explication de la cohérence culinaire de l'alternative proposée.
        """
        
        # Appel à Gemini avec le schéma de données strict
        response = client.models.generate_content(
            model='gemini-3.6-flash',
            contents=[photo_frigo, prompt_expert],
            config={
                'response_mime_type': 'application/json',
                'response_schema': RecetteAlternativeReponse,
            },
        )
        
        import json
        return json.loads(response.text)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
# uvicorn main:app --reload (http://127.0.0.1:8000/docs)