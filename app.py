import streamlit as st

# Configuration de la page
st.set_page_config(page_title="THE HYBRID PROTOCOL - V0", page_icon="🥊")

st.title("🥊 THE HYBRID PROTOCOL")
st.subheader("High Performance / Minimal Time")

# --- SIDEBAR : INPUTS DU JOUR ---
st.sidebar.header("📊 Tes Datas du Matin")
sleep_score = st.sidebar.slider("Sommeil (Garmin/Whoop)", 0, 100, 70)
body_battery = st.sidebar.slider("Body Battery", 0, 100, 70)
stress_level = st.sidebar.slider("Niveau de Stress (1-10)", 1, 10, 3)

# --- CALCUL DE L'ALGORITHME ---
readiness = (sleep_score + body_battery) / 2 - (stress_level * 5)

st.write(f"### Ton score de préparation : **{int(readiness)}/100**")

# --- LOGIQUE DE DÉCISION ---
if readiness < 30:
    st.error("🚨 ALERTE ROUGE : RÉCUPÉRATION OBLIGATOIRE")
    st.write("Ton corps est en zone de risque. Pas d'entraînement aujourd'hui. Focus : Hydratation, Sommeil, Zéro écran ce soir.")
    st.write("**Objectif :** Revenir demain en zone Orange.")

elif readiness < 60:
    st.warning("🟠 MODE ADAPTATION : SÉANCE DE SECOURS")
    st.write("Énergie moyenne. On ne casse pas la routine, mais on réduit l'intensité.")
    st.write("---")
    st.write("### 🏃‍♂️ Ton Split de 30 min :")
    st.write("- **Matin (15 min) :** Course à pied zone 2 (très lent).")
    st.write("- **Soir (15 min) :** Circuit Abdominaux / Gainage militaire.")
    st.info("💡 Motivation : La discipline, c'est de faire le minimum quand on ne peut pas faire le maximum.")

else:
    st.success("🟢 ZONE VERTE : HAUTE INTENSITÉ")
    st.write("Système nerveux prêt. Optimisation maximale.")
    
    # Choix du type de séance
    type_seance = st.selectbox("Quelle est ta priorité aujourd'hui ?", ["Boxe Technique", "Endurance Triathlon", "Renforcement Explosif"])
    
    st.write("---")
    st.write(f"### 🔥 Ton Programme Hybrid ({type_seance}) :")
    
    if type_seance == "Boxe Technique":
        st.write("- **Bloc 1 (30 min) :** Shadow boxing + Travail de déplacements (Focus : Equilibre).")
        st.write("- **Bloc 2 (30 min) :** Sac de frappe ou Pao (Focus : Explosivité et rotations).")
    elif type_seance == "Endurance Triathlon":
        st.write("- **Bloc 1 (30 min) :** Course fractionnée (Intervalles courts).")
        st.write("- **Bloc 2 (30 min) :** Home-Trainer ou Vélo (Cadence haute).")
    else:
        st.write("- **Bloc 1 (30 min) :** Pompes claquées / Burpees / Squats sautés.")
        st.write("- **Bloc 2 (30 min) :** Shadow boxing avec poids légers (0.5kg).")

    st.write("---")
    st.write("**Message du Coach :** Pas d'excuses. Tu as le temps, tu as l'énergie. Exécution.")

# --- FOOTER ---
st.markdown("---")
st.caption("Propriété exclusive de ton futur business - Test V0")
