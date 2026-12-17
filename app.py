
import streamlit as st
from groq import Groq
import json
import math

# --------------------------------------------------
# CONFIGURAZIONE
# --------------------------------------------------

st.set_page_config(
    page_title="JARVIS Travel 4.0",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# GRAFICA
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0b1220 0%, #111d32 55%, #172b43 100%);
        color: #f1f5f9;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #101b2c;
    }

    .hero {
        padding: 30px;
        border-radius: 22px;
        background: linear-gradient(120deg, #173b60, #245c78);
        border: 1px solid #477995;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 38px;
        margin-bottom: 5px;
    }

    .hero p {
        color: #d7eaf5;
        font-size: 16px;
    }

    .section-card {
        background: rgba(255,255,255,0.055);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .small-label {
        color: #9db8ce;
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    div.stButton > button[kind="primary"] {
        width: 100%;
        border-radius: 12px;
        height: 52px;
        background: linear-gradient(90deg, #1686b8, #276caa);
        border: none;
        color: white;
        font-size: 17px;
        font-weight: bold;
    }

    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.06);
        padding: 15px;
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.10);
    }

    .stTabs [data-baseweb="tab"] {
        font-size: 15px;
        font-weight: 600;
    }

    div[data-testid="stForm"] {
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 18px;
        padding: 20px;
        background: rgba(255,255,255,0.035);
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# INTESTAZIONE
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="small-label">YOUR PERSONAL AI TRAVEL ASSISTANT</div>
    <h1>✈️ JARVIS TRAVEL 4.0</h1>
    <p>Il mondo è la tua prossima destinazione. 
    Progettiamo insieme il tuo viaggio ideale.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# CONNESSIONE GROQ
# --------------------------------------------------

if "GROQ_API_KEY" not in st.secrets:
    st.error("Chiave GROQ_API_KEY non trovata. Controlla i Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("🤖 JARVIS")
    st.caption("Travel Intelligence System")
    st.divider()

    st.markdown("### 🌍 Cosa posso fare?")
    st.write("• Creare itinerari personalizzati")
    st.write("• Organizzare viaggi culturali")
    st.write("• Suggerire esperienze")
    st.write("• Stimare i costi")
    st.write("• Controllare il budget")

    st.divider()
    st.markdown("### ⚙️ Versione")
    st.info("JARVIS Travel 4.0")
    st.caption("Powered by Groq AI")

# --------------------------------------------------
# FORM DI VIAGGIO
# --------------------------------------------------

st.subheader("🧭 Progettiamo il tuo viaggio")
st.write("Inserisci le informazioni e personalizza la tua esperienza.")

tour_options = [
    "🏛️ Culturale",
    "⛪ Religioso",
    "🎢 Divertimento",
    "🌿 Natura",
    "🍝 Gastronomico",
    "🏔️ Avventura",
    "🏖️ Relax e mare",
    "🛍️ Shopping",
    "✨ Viaggio misto"
]

pace_options = [
    "Tranquillo – poche attività e molto tempo libero",
    "Equilibrato – visite e tempo libero",
    "Intenso – tante attività ogni giorno"
]

with st.form("travel_form"):

    st.markdown("### 📍 Destinazione")

    col1, col2 = st.columns(2)

    with col1:
        departure = st.text_input(
            "Città di partenza",
            value="Bari",
            placeholder="Es. Bari"
        )

    with col2:
        destination = st.text_input(
            "Destinazione",
            value="Roma",
            placeholder="Es. Parigi"
        )

    st.divider()
    st.markdown("### 🗓️ Durata e partecipanti")

    col1, col2, col3 = st.columns(3)

    with col1:
        days = st.number_input(
            "Giorni",
            min_value=1,
            max_value=30,
            value=3
        )

    with col2:
        nights = st.number_input(
            "Notti",
            min_value=0,
            max_value=30,
            value=2
        )

    with col3:
        travelers = st.number_input(
            "Viaggiatori",
            min_value=1,
            max_value=20,
            value=1
        )

    st.divider()
    st.markdown("### 💰 Il tuo budget")

    budget = st.number_input(
        "Budget massimo complessivo (€)",
        min_value=1,
        max_value=100000,
        value=500,
        step=50
    )

    st.caption(
        "Il budget inserito è riferito a tutti i viaggiatori insieme."
    )

    st.divider()
    st.markdown("### 🎯 Scegli il tipo di tour")

    tour_type = st.selectbox(
        "Quale esperienza desideri?",
        tour_options,
        index=0
    )

    st.markdown("### ❤️ I tuoi interessi")

    interests = st.multiselect(
        "Seleziona ciò che vuoi includere",
        [
            "Monumenti e luoghi storici",
            "Musei e arte",
            "Chiese e luoghi sacri",
            "Eventi e spettacoli",
            "Parchi divertimento",
            "Natura ed escursioni",
            "Spiagge e mare",
            "Cibo e tradizioni locali",
            "Vita notturna",
            "Shopping",
            "Sport",
            "Esperienze locali"
        ],
        default=["Monumenti e luoghi storici", "Musei e arte"]
    )

    st.markdown("### ⏱️ Ritmo del viaggio")

    pace = st.selectbox(
        "Come preferisci organizzare le giornate?",
        pace_options,
        index=1
    )

    special_requests = st.text_area(
        "Richieste particolari (facoltativo)",
        placeholder="Es. Evitare lunghe camminate, preferire attività gratuite..."
    )

    submitted = st.form_submit_button(
        "🚀 CREA IL MIO VIAGGIO"
    )

# --------------------------------------------------
# GENERAZIONE ITINERARIO
# --------------------------------------------------

if submitted:

    if not departure.strip() or not destination.strip():
        st.error("Inserisci sia la città di partenza sia la destinazione.")
        st.stop()

    system_prompt = """
Sei JARVIS TRAVEL 4.0, un assistente AI specializzato
nella pianificazione di viaggi personalizzati.

Il tuo obiettivo è creare un viaggio coerente con le
preferenze dell'utente, il tipo di tour e il budget.

REGOLE:

1. Il budget è SEMPRE complessivo per tutti i viaggiatori.
2. Distingui costi individuali e costi totali.
3. Non inventare prezzi, orari o disponibilità.
4. Non affermare di aver prenotato o verificato servizi.
5. Se non conosci un prezzo, dichiaralo come stima.
6. Rispetta il numero di giorni e di notti.
7. Adatta le attività al tipo di tour scelto.
8. Considera interessi e ritmo del viaggio.
9. Non inserire attività incompatibili con le preferenze.
10. Se il budget è insufficiente, dichiaralo chiaramente.
11. La somma delle categorie di spesa deve essere coerente.
12. Restituisci esclusivamente JSON valido.

FORMATO OBBLIGATORIO:

{
  "title": "Titolo del viaggio",
  "overview": "Presentazione del viaggio",
  "highlights": "Esperienze principali",
  "transport_info": "Trasporto",
  "accommodation_info": "Alloggio",
  "itinerary": "Programma dettagliato giorno per giorno",
  "attractions_info": "Attrazioni e attività",
  "meals_info": "Pasti e ristoranti",
  "local_transport_info": "Trasporti locali",
  "experience_info": "Esperienze speciali",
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

I sei valori di expenses devono essere numeri positivi
o uguali a zero e rappresentare il costo complessivo
per tutti i viaggiatori.
"""

    user_prompt = f"""
ORGANIZZA QUESTO VIAGGIO PERSONALIZZATO:

Partenza: {departure}
Destinazione: {destination}
Giorni: {days}
Notti: {nights}
Viaggiatori: {travelers}
Budget massimo complessivo: {budget} euro.

TIPO DI TOUR:
{tour_type}

INTERESSI:
{", ".join(interests) if interests else "Nessuna preferenza specifica"}

RITMO:
{pace}

RICHIESTE PARTICOLARI:
{special_requests if special_requests else "Nessuna"}

Crea un itinerario dettagliato e realistico.
Adatta tutte le attività al tipo di tour scelto.

Includi trasporto di andata e ritorno, alloggio,
pasti, attrazioni, esperienze e trasporti locali.

Tutti i costi devono essere complessivi per il gruppo.
Se il budget non basta, non nasconderlo.
"""

    with st.spinner("🤖 JARVIS sta progettando la tua esperienza..."):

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

            # Lettura del JSON
            start = answer.find("{")

            if start == -1:
                raise ValueError("Risposta JSON non trovata.")

            data, _ = json.JSONDecoder().raw_decode(answer[start:])

            # Controllo dei costi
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
                    raise ValueError("Uno dei costi non è numerico.")

                if not math.isfinite(value) or value < 0:
                    raise ValueError("Uno dei costi non è valido.")

                costs[category] = float(value)

            total = math.fsum(costs.values())
            remaining = budget - total
            per_person = total / travelers

            # --------------------------------------------------
            # RISULTATI
            # --------------------------------------------------

            st.success("✨ Il tuo viaggio è pronto!")

            st.markdown(f"""
            <div class="hero">
                <div class="small-label">YOUR PERSONALIZED JOURNEY</div>
                <h1>{data["title"]}</h1>
                <p>{tour_type} · {days} giorni · {travelers} viaggiatori</p>
            </div>
            """, unsafe_allow_html=True)

            # Riepilogo superiore
            c1, c2, c3 = st.columns(3)

            c1.metric("💰 Budget", f"{budget:.2f} €")
            c2.metric("🧾 Costo stimato", f"{total:.2f} €")
            c3.metric("👤 Per persona", f"{per_person:.2f} €")

            # Schede dei risultati
            tab1, tab2, tab3, tab4 = st.tabs([
                "🌍 Panoramica",
                "🗓️ Itinerario",
                "✨ Esperienze",
                "💰 Budget"
            ])

            with tab1:

                st.markdown("### ✈️ Presentazione")
                st.write(data["overview"])

                st.markdown("### ⭐ I punti forti del viaggio")
                st.info(data["highlights"])

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("#### 🚌 Trasporto")
                    st.write(data["transport_info"])

                with col2:
                    st.markdown("#### 🏨 Alloggio")
                    st.write(data["accommodation_info"])

            with tab2:

                st.markdown("### 📅 Il tuo programma")
                st.markdown(data["itinerary"])

            with tab3:

                st.markdown("### 🏛️ Attrazioni e attività")
                st.markdown(data["attractions_info"])

                st.divider()

                st.markdown("### 🍽️ Ristoranti e gastronomia")
                st.markdown(data["meals_info"])

                st.divider()

                st.markdown("### 🚆 Trasporti locali")
                st.markdown(data["local_transport_info"])

                st.divider()

                st.markdown("### 🎉 Esperienze speciali")
                st.markdown(data["experience_info"])

            with tab4:

                st.markdown("### 📊 Analisi delle spese")

                labels = {
                    "transport": "🚌 Trasporto",
                    "accommodation": "🏨 Alloggio",
                    "meals": "🍽️ Pasti",
                    "attractions": "🎟️ Attrazioni",
                    "local_transport": "🚇 Trasporti locali",
                    "extras": "🛍️ Spese extra"
                }

                for category, label in labels.items():
                    st.write(f"**{label}:** {costs[category]:.2f} €")

                st.divider()

                col1, col2, col3 = st.columns(3)

                col1.metric("Budget massimo", f"{budget:.2f} €")
                col2.metric("Totale stimato", f"{total:.2f} €")
                col3.metric("Residuo", f"{remaining:.2f} €")

                progress = min(total / budget, 1.0)
                st.progress(progress)

                if total <= budget:
                    st.success(
                        f"✅ Le spese stimate rientrano nel budget. "
                        f"Restano {remaining:.2f} €."
                    )
                else:
                    st.error(
                        f"⚠️ Il viaggio supera il budget di "
                        f"{abs(remaining):.2f} €."
                    )

                st.markdown("### 💡 Consigli per risparmiare")
                st.markdown(data["savings_tips"])

                with st.expander("Visualizza il riepilogo tecnico dei costi"):
                    st.json(costs)

            st.caption(
                "I costi sono stime generate dall'AI. "
                "Il controllo matematico verifica la somma, "
                "ma non certifica prezzi e disponibilità reali."
            )

        except json.JSONDecodeError:
            st.error("JARVIS ha restituito una risposta JSON non valida. Riprova.")

        except KeyError as error:
            st.error(f"Manca un'informazione nella risposta: {error}")

        except Exception as error:
            st.error(f"Si è verificato un errore: {error}")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px; color:#9db8ce;">
    <b>JARVIS TRAVEL 4.0</b><br>
    Your journey. Your choices. Your world. ✈️
</div>
""", unsafe_allow_html=True)
