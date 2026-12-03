
import streamlit as st

st.set_page_config(
    page_title="JARVIS Travel",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ JARVIS Travel")
st.subheader("Il tuo assistente intelligente per viaggiare")

st.write(
    "Ciao! Sono JARVIS. Ti aiuterò a organizzare "
    "viaggi, itinerari culturali e spostamenti."
)

destination = st.text_input("Dove vuoi andare?")

days = st.number_input(
    "Quanti giorni durerà il viaggio?",
    min_value=1,
    max_value=30,
    value=5
)

budget = st.number_input(
    "Qual è il tuo budget in euro?",
    min_value=0,
    value=500
)

if st.button("Organizza il mio viaggio"):
    if destination:
        st.success(f"Preparazione del viaggio a {destination}!")
        st.write(f"Durata: {days} giorni")
        st.write(f"Budget: {budget} €")
        st.info("JARVIS Travel è pronto per essere potenziato con l'intelligenza artificiale!")
    else:
        st.warning("Inserisci prima una destinazione.")
