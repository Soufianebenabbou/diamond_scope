# =============================================================
# Mini Streamlit — Ta passion  (échauffement)
# =============================================================
# But : vérifier que tu sais LANCER une app Streamlit.
# Choisis un de tes centres d'intérêt (musique, cinéma, cuisine,
# sport, jeux vidéo, voyages…) et personnalise cette page.
#
# Lancer :   streamlit run starter_streamlit_passion.py
#   (ou :    uv run streamlit run starter_streamlit_passion.py)
#
# L'app tourne déjà telle quelle : lance-la d'abord pour vérifier,
# puis remplace les TODO par ta passion à toi.
# =============================================================

import streamlit as st

# 1. Un titre et un en-tête
st.title("Ma passion : voyages du monde")          # TODO : mets ta passion
st.header("Bienvenue sur mon app")
st.write("Cette page présente un de mes centres d'intérêt.")

# 2. Un menu déroulant (selectbox)
choix = st.selectbox(
    "Choisis une catégorie :",
    ["pays", "villes", "centre touristiques"]          # TODO : mets tes propres options
)
st.write(f"Tu as choisi : **{choix}**")

# 3. Un widget de saisie en plus (slider, checkbox, text_input…)
note = st.slider("Ma note sur 10", 0, 10, 8)  # TODO : adapte à ta passion
st.write(f"Ta note : {note}/10")

# 4. Un bouton
if st.button("Valider"):
    st.success("Bravo, ton app Streamlit tourne ! 🎉")
else:
    st.info("Clique sur le bouton pour valider.")

# --- Idées pour aller un peu plus loin (facultatif) ---
# st.image("une_image.jpg")          # afficher une image
# st.checkbox("Je recommande")       # une case à cocher
# st.text_input("Ton commentaire")   # un champ texte

