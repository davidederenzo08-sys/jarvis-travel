
import streamlit as st
from groq import Groq
import json
import math

st.set_page_config(
    page_title="JARVIS Travel 3.1",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ JARVIS Travel 3.1")
st.write("Il tuo assistente AI per organizzare viaggi culturali.")

# Controllo API Key
if "GROQ_API_KEY" not in st.secrets:
    st.error("Chiave GROQ_API_KEY non trovata. Controlla i Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.subheader("🌍 Organizza il tuo viaggio")

col1, col2 = st.columns(2)

with col1:
    departure = st.text_input("Città di partenza", value="Bari")
    destination = st.text_input("Destinazione", value="Roma")
    days = st.number_input("Numero di giorni", min_value=1, max_value=30, value=3)

with col2:
    nights = st.number_input("Numero di notti", min_value=0, max_value=30, value=2)
    travelers = st.number_input(
        "Numero di viaggiatori",
        min_value=1,
        max_value=20,
        value=1
    )
    budget = st.number_input(
        "Budget massimo COMPLESSIVO (€)",
        min_value=1,
        max_value=100000,
        value=500
    )

st.info(
    f"Budget totale disponibile: {budget:.2f} € "
    f"per tutti i {travelers} viaggiatori."
)

if st.button("🚀 Genera il mio viaggio", type="primary"):

    if not departure.strip() or not destination.strip():
        st.error("Inserisci la città di partenza e la destinazione.")
        st.stop()

    system_prompt = """
Sei JARVIS TRAVEL 3.1, un assistente esperto nella pianificazione
di viaggi culturali ed economici.

REGOLE OBBLIGATORIE:

1. Il budget indicato dall'utente è SEMPRE il budget complessivo
   per tutti i viaggiatori insieme, mai quello individuale.

2. Distingui sempre costi per persona e costi complessivi.

3. Non inventare prezzi, orari, disponibilità o prenotazioni.
   Non hai accesso automatico a informazioni in tempo reale.
   Indica chiaramente quando i prezzi sono soltanto stime.

4. Non modificare i costi per farli rientrare artificialmente
   nel budget. Se il viaggio non è realisticamente fattibile,
   dichiaralo chiaramente e proponi alternative.

5. Considera trasporto di andata e ritorno, alloggio per il
   numero di notti indicato, pasti, attrazioni e trasporti locali.

6. Controlla la coerenza tra giorni e notti. Non aggiungere
   giornate non richieste.

7. Tutti i valori numerici nella sezione expenses devono
   rappresentare il costo complessivo per TUTTI i viaggiatori.

8. Restituisci ESCLUSIVAMENTE un oggetto JSON valido.
   Non usare markdown, blocchi di codice o testo prima o dopo JSON.

STRUTTURA JSON OBBLIGATORIA:

{
  "title": "Titolo del viaggio",
  "overview": "Presentazione del viaggio",
  "transport_info": "Informazioni sul viaggio di andata e ritorno",
  "accommodation_info": "Informazioni sull'alloggio",
  "itinerary": "Itinerario dettagliato giorno per giorno",
  "attractions_info": "Attrazioni culturali e relativi costi",
  "meals_info": "Informazioni sui pasti",
  "local_transport_info": "Trasporti locali",
  "savings_tips": "Consigli per risparmiare",
  "expenses": {
    "transport": 0,
    "accommodation": 0,
    "meals": 0,
    "attractions": 0,
    "local_transport": 0,
    "extras": 0
  }
}

IMPORTANTE:
- I valori di expenses devono essere numeri, non stringhe.
- Non inserire il simbolo € nei valori numerici.
- Non usare valori negativi.
- Se un costo è incerto, inserisci una stima prudente e dichiarala
  come stima nel testo.
- La somma delle sei categorie deve rappresentare tutte le spese
  previste per il gruppo.
- Scrivi tutto in italiano, in modo ordinato e dettagliato.
"""

    user_prompt = f"""
Organizza un viaggio con queste caratteristiche:

Partenza: {departure}
Destinazione: {destination}
Durata: {days} giorni
Notti: {nights}
Viaggiatori: {travelers}
Budget massimo COMPLESSIVO per tutto il gruppo: {budget} euro.

Voglio un viaggio culturale completo.

Includi:
- Trasporto di andata e ritorno.
- Sistemazione per tutte le notti.
- Itinerario culturale giorno per giorno.
- Monumenti e musei più importanti.
- Pasti e ristoranti economici.
- Trasporti locali.
- Consigli per risparmiare.

Tutti i costi nella sezione expenses devono essere totali
per l'intero gruppo, non per singola persona.

Se il budget non è sufficiente, non nasconderlo:
spiega il problema e suggerisci come ridurre le spese.
"""

    with st.spinner("JARVIS sta organizzando il tuo viaggio..."):

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.4,
                max_tokens=6000
            )

            answer = response.choices[0].message.content

            # Estrae il JSON dalla risposta
            start = answer.find("{")
            end = answer.rfind("}")

            if start == -1 or end == -1:
                raise ValueError("La risposta non contiene un JSON valido.")

            data = json.loads(answer[start:end + 1])

            # Verifica dei costi
            expenses = data["expenses"]

            categories = [
                "transport",
                "accommodation",
                "meals",
                "attractions",
                "local_transport",
                "extras"
            ]

            costs = {}

            for category in categories:
                value = expenses[category]

                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    raise ValueError(
                        f"Il costo della categoria {category} non è numerico."
                    )

                if not math.isfinite(value) or value < 0:
                    raise ValueError(
                        f"Il costo della categoria {category} non è valido."
                    )

                costs[category] = float(value)

            total = math.fsum(costs.values())
            remaining = budget - total

            # Visualizzazione itinerario
            st.success("🎉 Itinerario generato!")
            st.header(data["title"])

            st.markdown("### 1. Presentazione")
            st.write(data["overview"])

            st.markdown("### 2. Trasporto")
            st.write(data["transport_info"])

            st.markdown("### 3. Alloggio")
            st.write(data["accommodation_info"])

            st.markdown("### 4. Itinerario giorno per giorno")
            st.markdown(data["itinerary"])

            st.markdown("### 5. Attrazioni culturali")
            st.markdown(data["attractions_info"])

            st.markdown("### 6. Pasti e ristoranti")
            st.markdown(data["meals_info"])

            st.markdown("### 7. Trasporti locali")
            st.markdown(data["local_transport_info"])

            st.markdown("### 8. Consigli per risparmiare")
            st.markdown(data["savings_tips"])

            # Riepilogo calcolato da Python
            st.divider()
            st.header("💰 Controllo automatico del budget")

            labels = {
                "transport": "Trasporto",
                "accommodation": "Alloggio",
                "meals": "Pasti",
                "attractions": "Attrazioni",
                "local_transport": "Trasporti locali",
                "extras": "Spese extra"
            }

            for category, label in labels.items():
                st.write(f"**{label}:** {costs[category]:.2f} €")

            st.divider()

            col1, col2, col3 = st.columns(3)

            col1.metric("Budget disponibile", f"{budget:.2f} €")
            col2.metric("Costo totale stimato", f"{total:.2f} €")
            col3.metric(
                "Budget residuo",
                f"{remaining:.2f} €"
            )

            if total <= budget:
                st.success(
                    f"✅ Le spese stimate rientrano nel budget. "
                    f"Restano {remaining:.2f} €."
                )
            else:
                st.error(
                    f"⚠️ ATTENZIONE: il viaggio supera il budget di "
                    f"{abs(remaining):.2f} €."
                )

            per_person = total / travelers

            st.info(
                f"Costo medio stimato per persona: {per_person:.2f} €"
            )

            st.caption(
                "Il controllo verifica la somma delle cifre fornite "
                "dall'AI. Non certifica che i prezzi siano reali o "
                "aggiornati: verifica sempre tariffe e disponibilità "
                "prima di prenotare."
            )

        except json.JSONDecodeError:
            st.error(
                "JARVIS ha restituito una risposta non leggibile. "
                "Riprova."
            )

        except KeyError as error:
            st.error(f"Manca un dato nella risposta dell'AI: {error}")

        except Exception as error:
            st.error(f"Si è verificato un errore: {error}")

st.divider()
st.caption("JARVIS Travel 3.1 | Powered by Groq")

