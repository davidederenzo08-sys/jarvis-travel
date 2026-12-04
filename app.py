import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="JARVIS TRAVEL 3.0",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ JARVIS TRAVEL 3.0")
st.subheader("Il tuo assistente intelligente per viaggiare")

st.write(
    "Ciao! Sono JARVIS. Posso aiutarti a organizzare "
    "viaggi, itinerari culturali e spostamenti."
)

destination = st.text_input("Dove vuoi andare?")
days = st.number_input(
    "Durata del viaggio (giorni)",
    min_value=1,
    max_value=30,
    value=5
)
budget = st.number_input(
    "Budget totale in euro",
    min_value=0,
    value=500
)

if st.button("✈️ Organizza il mio viaggio"):
    if not destination:
        st.warning("Inserisci una destinazione.")
    else:
        try:
            client = Groq(
                api_key=st.secrets["GROQ_API_KEY"]
            )

            with st.spinner("JARVIS sta organizzando il viaggio..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "Sei JARVIS TRAVEL, un assistente "
                                "esperto di viaggi e cultura. "
                                "Rispondi sempre in italiano. "
                                "Organizza itinerari chiari, "
                                "realistici e adatti al budget. "
                                "Non inventare prezzi o disponibilità."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Organizza un viaggio a {destination}. "
                                f"Durata: {days} giorni. "
                                f"Budget totale: {budget} euro. "
                                "Crea un itinerario giorno per giorno, "
                                "con attrazioni culturali, spostamenti "
                                "e consigli pratici."
                            )
                        }
                    ]
                )

            st.success("JARVIS ha completato il tuo itinerario!")
            st.markdown(response.choices[0].message.content)

        except Exception as e:
            st.error(f"Errore: {e}")
