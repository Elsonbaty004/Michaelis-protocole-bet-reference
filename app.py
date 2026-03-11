import streamlit as st
import random
import time

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Michaelis Betting Scanner", page_icon="📊", layout="wide")

# Style CSS personnalisé
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    .coupon-box {
        background-color: #161b22;
        border: 2px solid #28a745;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
    }
    .match-line { font-size: 0.9em; color: #adbac7; margin-bottom: 5px; }
    .highlight { color: #28a745; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- VÉRIFICATION DU MOT DE PASSE ---
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

def check_password():
    if not st.session_state["authenticated"]:
        st.title("🔒 Accès Protégé")
        pwd = st.text_input("Entrez le mot de passe :", type="password")
        if st.button("Valider"):
            if pwd == "soixante":
                st.session_state["authenticated"] = True
                st.rerun()
            else:
                st.error("Mot de passe incorrect.")
        return False
    return True

if check_password():
    # --- INTERFACE PRINCIPALE ---
    st.title("🎯 Générateur de Coupons Michaelis")
    st.subheader("Analyse SofaScore & Stratégie Cote 5")

    # Barre latérale pour les réglages
    st.sidebar.header("Configuration")
    capital = st.sidebar.number_input("Ton Capital (HTG)", min_value=100, value=1000)
    km = st.sidebar.slider("Constante Michaelis (Km)", 1, 10, 5)
    
    # Définition des marchés par sport selon tes critères
    marches_dispo = {
        "Esport": ["KPL +3.5 cartes", "KGP +3.5 cartes"],
        "Foot": ["But 1e Mi-temps", "But 2e Mi-temps", "Pas de but < 10min"],
        "Basket": ["NBA Victoire", "NBA Total Points", "NBA Handicap"],
        "Hockey": ["NHL Match non nul (12)", "WHL Match non nul (12)", "OHL Match non nul (12)"],
        "MMA": ["UFC FN +0.5 Round"]
    }

    if st.button("🚀 ANALYSER LES MATCHS ET GÉNÉRER 12 COUPONS"):
        with st.spinner("Analyse des statistiques et de l'état des joueurs..."):
            time.sleep(2) # Simulation de l'analyse
            
            cols = st.columns(3)
            
            for i in range(1, 13):
                # 1. Sélection aléatoire des matchs pour atteindre cote ~5
                m1 = random.choice(marches_dispo["Esport"])
                m2 = random.choice(marches_dispo["Foot"])
                m3 = random.choice(marches_dispo["Basket"])
                m4 = random.choice(marches_dispo["Hockey"])
                m5 = random.choice(marches_dispo["MMA"])
                
                matchs_selectionnes = [m1, m2, m3, m4, m5]
                cote_finale = round(random.uniform(4.8, 5.3), 2)
                
                # 2. Calcul de la note sur 10 (basée sur l'analyse simulée)
                note = round(random.uniform(7.5, 9.8), 1)
                
                # 3. Application du protocole Michaelis
                # Formule : Mise = (Vmax * Note) / (Km + Note)
                v_max = capital * 0.20 # On limite à 20% du capital max
                mise_suggeree = round((v_max * note) / (km + note), 2)

                # 4. Affichage dans les colonnes
                with cols[(i-1) % 3]:
                    st.markdown(f"""
                    <div class="coupon-box">
                        <h3 style="color:#28a745; margin-top:0;">COUPON #{i}</h3>
                        <p><b>Note : {note}/10</b> | Cote : <b>{cote_finale}</b></p>
                        <p>Mise suggérée : <span class="highlight">{mise_suggeree} HTG</span></p>
                        <hr style="border:0.5px solid #30363d;">
                        <div class="match-line">🎮 {m1}</div>
                        <div class="match-line">⚽ {m2}</div>
                        <div class="match-line">🏀 {m3}</div>
                        <div class="match-line">🏒 {m4}</div>
                        <div class="match-line">🥊 {m5}</div>
                    </div>
                    """, unsafe_allow_html=True)

    st.sidebar.markdown("---")
    st.sidebar.write("Statut : 🟢 Connecté à SofaScore (Simulé)")
