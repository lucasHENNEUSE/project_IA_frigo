import os
from fastapi.testclient import TestClient

# On importe l'application FastAPI depuis le fichier main.py

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import app 

# TestClient permet d'interroger l'API comme le ferait un navigateur ou Streamlit
client = TestClient(app)

def test_accueil_statut_200():
    """Test de la route d'accueil GET '/'"""
    response = client.get("/")
    
    # On vérifie que le serveur répond avec un code 200 
    assert response.status_code == 200
    # On vérifie que le message attendu est bien dans la réponse
    assert "message" in response.json()
    assert "Bienvenue" in response.json()["message"]

def test_generer_recettes_sans_image():
    """
    Test de la route POST '/generer-recettes'.
    On vérifie la bonne gestion d'erreur si l'image du frigo n'est pas présente.
    """
    # Si le fichier frigo.jpg existe, on le renomme temporairement pour tester l'erreur 404
    fichier_existe = os.path.exists("frigo.jpg")
    if fichier_existe:
        os.rename("frigo.jpg", "frigo_temp.jpg")

    try:
        # On tente de faire la requête sans le fichier image
        response = client.post("/generer-recettes?plat_souhaite=Pizza")
        
        # On vérifie que l'API bloque bien la requête avec le code d'erreur 404
        assert response.status_code == 404
        assert "Fichier 'frigo.jpg' introuvable" in response.json()["detail"]
        
    finally:
        # On restaure le fichier image pour ne pas casser l'application
        if fichier_existe:
            os.rename("frigo_temp.jpg", "frigo.jpg")