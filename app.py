# ===== IMPORTS =====
import streamlit as st
import pandas as pd
import joblib
import base64

# ===== FONCTION POUR CHARGER L'IMAGE DE FOND =====
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = get_base64_image("palais.jpeg")

# ===== CONFIGURATION DE LA PAGE =====
st.set_page_config(page_title="Jawhara", page_icon="💎", layout="centered")

# ===== STYLE VISUEL (palais + jardin en fond) =====
st.markdown(f"""
<style>
    .stApp {{
        background-image: 
            linear-gradient(rgba(10, 5, 20, 0.35), rgba(10, 5, 20, 0.55)),
            url("data:image/jpeg;base64,{img_base64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}

    .main .block-container {{
        border: 3px solid #FFD700;
        border-radius: 20px;
        padding: 2rem 3rem;
        background: rgba(20, 10, 40, 0.55);
        box-shadow: 0 0 40px rgba(255, 215, 0, 0.4), inset 0 0 20px rgba(255, 215, 0, 0.15);
    }}

    h1 {{
        color: #FFD700 !important;
        text-shadow: 0 0 20px rgba(255, 215, 0, 0.8), 2px 2px 4px rgba(0,0,0,0.5);
        font-family: 'Georgia', serif;
        text-align: center;
        font-size: 3rem !important;
        border-bottom: 2px solid #FFD700;
        padding-bottom: 20px;
    }}
    h1::after {{
        content: "✦ ✧ ✦";
        display: block;
        color: #FFD700;
        font-size: 1.5rem;
        margin-top: 10px;
    }}

    h2, h3 {{
        color: #E8C547 !important;
        font-family: 'Georgia', serif;
        border-left: 4px solid #FFD700;
        padding-left: 15px;
    }}

    p, label, .stMarkdown {{
        color: #F5F0E1 !important;
    }}

    .stButton > button {{
        background: linear-gradient(135deg, #FFD700, #B8860B, #FFD700);
        color: #1a1a2e;
        border: 2px solid #FFF8DC;
        border-radius: 50px;
        padding: 15px 40px;
        font-weight: bold;
        font-size: 18px;
        box-shadow: 0 4px 20px rgba(255, 215, 0, 0.6);
        width: 100%;
    }}
    .stButton > button:hover {{
        transform: scale(1.03);
        box-shadow: 0 6px 30px rgba(255, 215, 0, 0.9);
    }}

    .stSlider > div > div > div > div {{
        background-color: #FFD700 !important;
    }}

    .stAlert {{
        border: 2px solid #FFD700 !important;
        border-radius: 15px !important;
    }}
</style>
""", unsafe_allow_html=True)

# ===== CHARGEMENT DES MODÈLES ENTRAÎNÉS =====
model_reg = joblib.load("model_regression.joblib")
model_clf = joblib.load("model_classification.joblib")
scaler = joblib.load("scaler.joblib")

# ===== TITRE ET DÉFINITION =====
st.title("💎 جوهرة Jawhara")
st.caption("Jawhara (prononcé : jaw-ha-ra) = Pierre précieuse")
st.write("Estime le prix et le positionnement d'un diamant selon ses caractéristiques.")

# ===== SECTION : SAISIE DES CARACTÉRISTIQUES =====
st.header("Caractéristiques du diamant")

carat = st.slider("Poids (carat)", min_value=0.2, max_value=5.0, value=1.0, step=0.01)

options_cut = {
    "Fair (Passable / مقبول)": "Fair",
    "Good (Bien / جيد)": "Good",
    "Very Good (Très bien / جيد جدا)": "Very Good",
    "Premium (Premium / ممتاز)": "Premium",
    "Ideal (Idéal / مثالي)": "Ideal"
}
cut_label = st.selectbox("Qualité de la taille (cut)", list(options_cut.keys()))
cut = options_cut[cut_label]

options_color = {
    "D (Incolore / عديم اللون)": "D",
    "E (Incolore / عديم اللون)": "E",
    "F (Incolore / عديم اللون)": "F",
    "G (Presque incolore / شبه عديم اللون)": "G",
    "H (Presque incolore / شبه عديم اللون)": "H",
    "I (Légèrement teinté / ملون قليلا)": "I",
    "J (Légèrement teinté / ملون قليلا)": "J"
}
color_label = st.selectbox("Couleur", list(options_color.keys()))
color = options_color[color_label]

options_clarity = {
    "I1 (Inclusions visibles / شوائب مرئية)": "I1",
    "SI2 (Petites inclusions / شوائب صغيرة)": "SI2",
    "SI1 (Petites inclusions / شوائب صغيرة)": "SI1",
    "VS2 (Très légères inclusions / شوائب طفيفة جدا)": "VS2",
    "VS1 (Très légères inclusions / شوائب طفيفة جدا)": "VS1",
    "VVS2 (Inclusions minimes / شوائب ضئيلة)": "VVS2",
    "VVS1 (Inclusions minimes / شوائب ضئيلة)": "VVS1",
    "IF (Sans inclusion / بدون شوائب)": "IF"
}
clarity_label = st.selectbox("Pureté (clarity)", list(options_clarity.keys()))
clarity = options_clarity[clarity_label]

depth = st.slider("Profondeur (%)", min_value=40.0, max_value=80.0, value=61.5, step=0.1)
table = st.slider("Table (%)", min_value=40.0, max_value=100.0, value=57.0, step=0.1)
x = st.slider("Longueur (x, mm)", min_value=0.1, max_value=11.0, value=5.7, step=0.01)
y = st.slider("Largeur (y, mm)", min_value=0.1, max_value=11.0, value=5.7, step=0.01)
z = st.slider("Hauteur (z, mm)", min_value=0.1, max_value=8.0, value=3.5, step=0.01)

# ===== SECTION : BOUTON ET RÉSULTAT =====
st.header("Résultat")

if st.button("Estimer le diamant"):
    input_data = pd.DataFrame({
        'carat': [carat],
        'depth': [depth],
        'table': [table],
        'x': [x],
        'y': [y],
        'z': [z],
        'cut': [cut],
        'color': [color],
        'clarity': [clarity]
    })

    input_encoded = pd.get_dummies(input_data, columns=['cut', 'color', 'clarity'])

    colonnes_modele = model_reg.feature_names_in_
    for col in colonnes_modele:
        if col not in input_encoded.columns:
            input_encoded[col] = 0

    input_encoded = input_encoded[colonnes_modele]

    prix_estime = max(0, model_reg.predict(input_encoded)[0])

    input_scaled = scaler.transform(input_encoded)
    haut_de_gamme = model_clf.predict(input_scaled)[0]

    st.success(f"💰 Prix estimé : {prix_estime:.2f} $")

    if haut_de_gamme == 1:
        st.info("💎 Ce diamant est classé **haut de gamme**.")
    else:
        st.info("📦 Ce diamant est classé **standard**.")