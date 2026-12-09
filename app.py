import streamlit as st
from utils import charger_donnees, calculer_total_ventes

st.set_page_config(page_title="Tableau de bord des ventes", page_icon="📊", layout="wide")
st.title("Tableau de bord des ventes")
st.write("Visualisation des ventes mensuelles et comparaison avec les objectifs.")

df = charger_donnees()
total = calculer_total_ventes(df)
objectif_total = int(df["Objectif"].sum())

col1, col2 = st.columns(2)
col1.metric("Total des ventes", f"{total} €")
col2.metric("Objectif total", f"{objectif_total} €")

st.subheader("Ventes et objectifs par mois")
st.bar_chart(df.set_index("Mois")[["Ventes", "Objectif"]])
st.subheader("Détail des ventes")
st.dataframe(df, use_container_width=True, hide_index=True)
