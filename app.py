
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="JARVIS TRAVEL 3.0",
    page_icon="✈️",
    layout="wide"
)

# CONFIGURAZIONE
st.title("✈️ JARVIS TRAVEL 3.0")
st.subheader("Il tuo assistente intelligente per viaggiare")

st.markdown("""
Benvenuto! Sono JARVIS, il tuo assistente personale
per organizzare viaggi, itinerari culturali e spostamenti.
""")

st.divider()

# DATI DEL VIAGGIO
st.header("🌍 Organizza il tuo viaggio")

col1, col2 = st.columns(2)

with col1:
    departure = st.text_input(
        "📍 Città di partenza",
        placeholder="Es. Bari"
    )

    destination = st.text_input(
        "🎯 Destinazione",
        placeholder="Es. Roma"
    )

with col2:
    days = st.number_input(
        "📅 Durata del viaggio (giorni)",
        min_value=1,
        max_value=30,
        value=3
    )

    budget = st.number_input(
        "💰 Budget totale in euro",
        min_value=1,
        value=500
    )

travelers = st.number_input(
    "👥 Numero di viaggiatori",
    min_value=1,
    max_value=20,
    value=1
)

st.divider()

# GENERAZIONE DEL VIAGGIO
if st.button("✈️ ORGANIZZA IL MIO VIAGGIO", use_container_width=True):

    if not departure or not destination:
        st.warning("Inserisci sia la città di partenza sia la destinazione.")

    else:
        try:
            client = Groq(
                api_key=st.secrets["GROQ_API_KEY"]
            )

            system_prompt = """
Sei JARVIS TRAVEL 3.0, un assistente AI specializzato
nell'organizzazione di viaggi.

OBIETTIVI:
- Organizzare viaggi completi e realistici.
- Creare itinerari culturali giorno per giorno.
- Pianificare spostamenti e logistica.
- Ottimizzare il budget disponibile.

REGOLE SUL BUDGET:
- Rispetta rigorosamente il budget indicato.
- Distingui costi per persona e costi complessivi.
- Considera alloggio, pasti, trasporti e attrazioni.
- Non superare il budget.
- Se il budget è insufficiente, proponi alternative.
- Specifica sempre quali spese sono escluse.

REGOLE SULL'ACCURATEZZA:
- Non inventare prezzi, orari o disponibilità.
- Distingui stime indicative da prezzi verificati.
- Non presentare informazioni vecchie come aggiornate.
- Segnala quando servono verifiche prima della prenotazione.

STILE:
- Rispondi sempre in italiano.
- Usa titoli, tabelle ed elenchi.
- Sii preciso, organizzato e professionale.
- Produci itinerari completi e dettagliati.

STRUTTURA DELLA RISPOSTA:

1. Presentazione del viaggio.
2. Riepilogo del budget.
3. Trasporto dalla città di partenza.
4. Sistemazione e alloggio.
5. Itinerario dettagliato giorno per giorno.
6. Attrazioni culturali.
7. Ristoranti e pasti.
8. Trasporti locali.
9. Consigli per risparmiare.
10. Riepilogo finale dei costi.

Non dichiarare di aver verificato disponibilità o prezzi
in tempo reale se non hai effettivamente consultato fonti aggiornate.
"""

            user_prompt = f"""
Organizza un viaggio con queste caratteristiche:

Città di partenza: {departure}
Destinazione: {destination}
Durata: {days} giorni
Budget massimo complessivo: {budget} euro
Numero di viaggiatori: {travelers}

Voglio un viaggio culturale completo, con:
- Itinerario giorno per giorno.
- Monumenti e attrazioni principali.
- Spostamenti dalla partenza alla destinazione.
- Alloggio e ristoranti.
- Distribuzione dettagliata del budget.

Il budget indicato è il limite massimo per tutti
i viaggiatori insieme.

Se non puoi stimare una spesa con affidabilità,
indicalo chiaramente e non inventare prezzi.
"""

            with st.spinner("JARVIS sta progettando il tuo viaggio..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": system_prompt
                        },
                        {
                            "role": "user",
                            "content": user_prompt
                        }
                    ],
                    temperature=0.6,
                    max_tokens=6000
                )

            answer = response.choices[0].message.content

            st.success("JARVIS ha completato la pianificazione!")

            st.markdown("## ✈️ Il tuo viaggio")
            st.markdown(answer)

        except Exception as e:
            st.error(f"Si è verificato un errore: {e}")

st.divider()

st.caption("JARVIS TRAVEL 3.0 | Powered by Groq AI")
