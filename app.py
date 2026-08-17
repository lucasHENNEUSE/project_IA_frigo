import streamlit as st
import requests

# Configuration de la page Streamlit
st.set_page_config(page_title="Frigo Intelligent IA", page_icon="🥗", layout="centered")

st.title("Mon Frigo Intelligent & Agent Anti-Gaspi")
st.write("Télécharge une photo de ton frigo, indique le plat que tu souhaites cuisiner, et l'IA s'occupe du reste !")

# 1. Saisie du plat souhaité par l'utilisateur
plat_souhaite = st.text_input("Quel plat souhaites-tu cuisiner aujourd'hui ?", "Ratatouille")

# 2. Section d'import de l'image
uploaded_file = st.file_uploader("Choisis une photo de ton frigo (JPG, PNG)...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Affichage de l'image choisie
    st.image(uploaded_file, caption="Photo de ton réfrigérateur", use_container_width=True)
    
    # Bouton pour lancer l'analyse intelligente
    if st.button("Générer les recettes et alternatives "):
        with st.spinner("Analyse du frigo et recherche des meilleures recettes par l'IA..."):
            
            # Sauvegarde temporaire de l'image pour l'API
            with open("frigo.jpg", "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Appel à notre API FastAPI (route v2)
            try:
                url_api = f"http://127.0.0.1:8000/generer-recettes?plat_souhaite={plat_souhaite}"
                response = requests.post(url_api)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    st.success("Analyse et génération réussies !")
                    
                    # Ingrédients détectés
                    st.subheader("Ingrédients détectés dans le frigo :")
                    ingredients_str = ", ".join(data.get("ingredients_detectes_frigo", []))
                    st.info(ingredients_str)
                    
                    # Onglets pour structurer l'affichage des recettes
                    tab1, tab2, tab3 = st.tabs(["Recette Populaire", "Recette de Chef Étoilé", "Alternative Anti-Gaspi"])
                    
                    with tab1:
                        st.subheader("La version classique du net la mieux notée :")
                        st.write(data.get("recette_populaire"))
                        
                    with tab2:
                        st.subheader("La version revisitée par un grand chef :")
                        st.write(data.get("recette_chef_etoile"))
                        
                    with tab3:
                        st.subheader("La recette adaptée avec ton frigo :")
                        st.success(data.get("recette_alternative_anti_gaspi"))
                        
                        st.markdown("---")
                        st.markdown("### Pourquoi cette alternative fonctionne (Cohérence culinaire) :")
                        st.write(data.get("explication_coherence"))
                    
                else:
                    st.error(f"Erreur de l'API : {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Impossible de se connecter à l'API FastAPI. Vérifie que ton serveur Uvicorn est bien lancé (`uvicorn main:app --reload`) !")

# streamlit run app.py