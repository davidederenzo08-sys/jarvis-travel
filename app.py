
import streamlit as st
from groq import Groq
import json
import math
import html

# =========================================================
# 1. CONFIGURAZIONE
# =========================================================

st.set_page_config(
    page_title="JARVIS Travel 4.1",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. GRAFICA FUTURISTICA PREMIUM
# =========================================================

st.markdown("""
<style>

/* SFONDO GENERALE */

.stApp {
    background:
        radial-gradient(circle at 10% 5%, rgba(0, 174, 255, 0.13), transparent 30%),
        radial-gradient(circle at 90% 30%, rgba(40, 100, 220, 0.12), transparent 35%),
        linear-gradient(135deg, #07111f 0%, #0c1b2e 55%, #10243b 100%);
    color: #f1f7ff;
}

/* TESTI GENERALI */

html, body, [class*="css"] {
    color: #edf5ff;
}

h1, h2, h3, h4 {
    color: #f4f9ff !important;
    font-weight: 700 !important;
}

p, label, li, span {
    color: #d7e6f5;
}

[data-testid="stHeader"] {
    background: rgba(7, 17, 31, 0.85);
}

/* BARRA LATERALE - PIU' CHIARA E LEGGIBILE */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #203b5a 0%, #172f4a 100%);
    border-right: 1px solid rgba(95, 190, 255, 0.35);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #e4f2ff !important;
    line-height: 1.6;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(180, 220, 255, 0.28);
}

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #294d70;
    border: 1px solid #69bfff;
    border-radius: 12px;
}

/* INTESTAZIONE */

.hero {
    position: relative;
    overflow: hidden;
    padding: 34px;
    border-radius: 24px;
    background: linear-gradient(115deg, #123657, #145d83 60%, #167a9c);
    border: 1px solid rgba(102, 207, 255, 0.55);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.25);
    margin-bottom: 25px;
}

.hero:after {
    content: "✈";
    position: absolute;
    right: 35px;
    top: 10px;
    font-size: 100px;
    opacity: 0.12;
    transform: rotate(-15deg);
}

.hero h1 {
    color: white !important;
    font-size: 40px;
    margin: 8px 0;
    letter-spacing: 1px;
}

.hero p {
    color: #e2f5ff !important;
    font-size: 16px;
    margin-bottom: 0;
}

.eyebrow {
    color: #79dcff !important;
    text-transform: uppercase;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

/* CARD */

.panel {
    background: linear-gradient(145deg, rgba(28, 57, 84, 0.95),
                                      rgba(17, 39, 62, 0.95));
    border: 1px solid rgba(110, 190, 240, 0.25);
    border-radius: 18px;
    padding: 20px;
    margin: 8px 0 16px 0;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

.panel-title {
    color: #8cddff !important;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* CAMPI DI INSERIMENTO */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #152b43 !important;
    color: white !important;
    border: 1px solid #426b8d !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #55c9ff !important;
    box-shadow: 0 0 0 2px rgba(85, 201, 255, 0.15) !important;
}

div[data-baseweb="select"] > div {
    background-color: #152b43 !important;
    border-color: #426b8d !important;
    color: white !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

[data-testid="stMultiSelect"] span {
    color: white !important;
}

/* PULSANTI */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #087eae, #16a5d4);
    color: white !important;
    border: 1px solid #62d7ff;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 800;
    transition: all 0.2s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #119dce, #36c5ed);
    border-color: white;
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(0, 180, 255, 0.25);
}

/* METRICHE */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #193b5b, #142d47);
    border: 1px solid rgba(100, 190, 245, 0.35);
    border-radius: 16px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #a9d8f5 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* SCHEDE E FORM */

[data-testid="stForm"] {
    background: rgba(17, 39, 62, 0.7);
    border: 1px solid rgba(100, 190, 245, 0.3);
    border-radius: 20px;
    padding: 22px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: #18334e;
    color: #d9edff;
    border-radius: 10px 10px 0 0;
    padding: 12px 18px;
}

.stTabs [aria-selected="true"] {
    background: #12658c !important;
    color: white !important;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #00a6d9, #62e0ff);
}

/* AVVISI */

[data-testid="stAlert"] {
    border-radius: 14px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #8fb4d0;
    padding: 25px 10px;
    border-top: 1px solid rgba(120, 190, 235, 0.2);
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. INTESTAZIONE
# =========================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">Advanced AI Travel System</div>
    <h1>✈️ JARVIS TRAVEL 4.1</h1>
    <p>La tua prossima destinazione. Progettata dalla tua intelligenza artificiale.</p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 4. COLLEGAMENTO GROQ
# =========================================================

if "GROQ_API_KEY" not in st.secrets:
    st.error("Chiave GROQ_API_KEY non trovata. Controlla i Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# =========================================================
# 5. BARRA LATERALE
# =========================================================

with st.sidebar:

    st.markdown("## 🤖 JARVIS")
    st.markdown("### TRAVEL INTELLIGENCE")
    st.caption("PERSONAL AI ASSISTANT")

    st.divider()

    st.markdown("### 🌍 LE TUE POSSIBILITÀ")

    st.markdown("""
    **✈️ Viaggi personalizzati**

    Crea itinerari costruiti sulle tue preferenze.

    **🏛️ Esperienze culturali**

    Scopri monumenti, musei e tradizioni.

    **⛪ Tour religiosi**

    Organizza visite a luoghi sacri e spirituali.

    **🎢 Divertimento**

    Pianifica attività, eventi e attrazioni.

    **💰 Budget intelligente**

    Controlla le spese previste del viaggio.
    """)

    st.divider()

    st.markdown("### ⚙️ SISTEMA")

    st.success("AI collegata tramite Groq")

    st.markdown("""
    **Versione:** 4.1 Premium

    **Interfaccia:** Futuristic UI

    **Motore AI:** Groq
    """)

    st.divider()

    st.caption("JARVIS TRAVEL 4.1")
    st.caption("Your journey starts here.")

# =========================================================
# 6. FORM DI PERSONALIZZAZIONE
# =========================================================

st.markdown("## 🧭 Progetta la tua esperienza")
st.write("Personalizza ogni dettaglio del tuo prossimo viaggio.")

tour_options = [
    "🏛️ Culturale",
    "⛪ Religioso",
    "🎢 Divertimento",
    "🌿 Natura",
    "🍝 Gastronomico",
    "🏔️ Avventura",
    "🏖️ Relax e mare",
    "🛍️ Shopping",
    "⚽ Sportivo",
    "✨ Viaggio misto"
]

pace_options = [
    "Tranquillo – poche attività e molto tempo libero",
    "Equilibrato – visite e tempo libero",
    "Intenso – tante attività ogni giorno"
]

with st.form("jarvis_travel_form"):

    st.markdown("### 📍 DESTINAZIONE")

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

    st.markdown("---")
    st.markdown("### 🗓️ DURATA E PARTECIPANTI")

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

    st.markdown("---")
    st.markdown("### 💎 BUDGET DEL VIAGGIO")

    budget = st.number_input(
        "Budget massimo complessivo (€)",
        min_value=1,
        max_value=100000,
        value=500,
        step=50
    )

    st.caption(
        f"Budget totale per tutti i {travelers} viaggiatori: {budget:.2f} €."
    )

    st.markdown("---")
    st.markdown("### 🎯 SCEGLI IL TUO TIPO DI TOUR")

    tour_type = st.selectbox(
        "Quale esperienza vuoi vivere?",
        tour_options
    )

    st.markdown("### ❤️ I TUOI INTERESSI")

    interests = st.multiselect(
        "Seleziona le attività che preferisci",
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

    st.markdown("### ⏱️ RITMO DEL VIAGGIO")

    pace = st.selectbox(
        "Come preferisci organizzare le giornate?",
        pace_options,
        index=1
    )

    special_requests = st.text_area(
        "Richieste particolari",
        placeholder="Es. Preferisco attività gratuite, evitare lunghe camminate..."
    )

    submitted = st.form_submit_button(
        "🚀 GENERA IL MIO VIAGGIO"
    )

# =========================================================
# 7. GENERAZIONE ITINERARIO
# =========================================================

if submitted:

    if not departure.strip() or not destination.strip():
        st.error("Inserisci la città di partenza e la destinazione.")
        st.stop()

    system_prompt = """
Sei JARVIS TRAVEL 4.1, un assistente AI professionale
specializzato nella pianificazione di viaggi.

Devi creare itinerari personalizzati, realistici e organizzati.

REGOLE OBBLIGATORIE:

1. Il budget è SEMPRE complessivo per tutti i viaggiatori.
2. Tutti i costi numerici devono essere totali per il gruppo.
3. Distingui nel testo i costi individuali dai costi totali.
4. Non inventare prezzi, orari o disponibilità.
5. Non affermare di aver verificato informazioni in tempo reale.
6. Rispetta il numero di giorni e notti.
7. Adatta l'itinerario al tipo di tour scelto.
8. Considera tutti gli interessi selezionati.
9. Rispetta il ritmo del viaggio.
10. Se il budget è insufficiente, dichiaralo chiaramente.
11. Non modificare i costi per farli rientrare artificialmente.
12. Restituisci esclusivamente JSON valido.

FORMATO:

{
  "title": "Titolo del viaggio",
  "overview": "Presentazione del viaggio",
  "highlights": "Esperienze principali",
  "transport_info": "Trasporto andata e ritorno",
  "accommodation_info": "Informazioni alloggio",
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

I sei valori expenses devono essere numeri non negativi,
non stringhe, e rappresentare il costo complessivo del gruppo.
"""

    user_prompt = f"""
Organizza questo viaggio:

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

Crea un itinerario dettagliato, realistico e personalizzato.
Includi trasporto di andata e ritorno, alloggio, pasti,
attrazioni, esperienze e trasporti locali.

Non superare artificialmente il budget.
Tutti i costi devono essere complessivi per il gruppo.
"""

    with st.spinner("🤖 JARVIS sta progettando il tuo viaggio..."):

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

            # Estrazione JSON
            start = answer.find("{")

            if start == -1:
                raise ValueError("Risposta JSON non trovata.")

            data, _ = json.JSONDecoder().raw_decode(answer[start:])

            # Controllo campi richiesti
            required_fields = [
                "title",
                "overview",
                "highlights",
                "transport_info",
                "accommodation_info",
                "itinerary",
                "attractions_info",
                "meals_info",
                "local_transport_info",
                "experience_info",
                "savings_tips",
                "expenses"
            ]

            for field in required_fields:
                if field not in data:
                    raise ValueError(f"Campo mancante: {field}")

            # Controllo spese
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
                    raise ValueError(f"Costo non numerico: {category}")

                if not math.isfinite(value) or value < 0:
                    raise ValueError(f"Costo non valido: {category}")

                costs[category] = float(value)

            total = math.fsum(costs.values())
            remaining = budget - total
            per_person = total / travelers

            # =================================================
            # 8. RISULTATI
            # =================================================

            st.success("✨ Il tuo viaggio è pronto!")

            safe_title = html.escape(str(data["title"]))

            st.markdown(f"""
            <div class="hero">
                <div class="eyebrow">Your personalized journey</div>
                <h1>{safe_title}</h1>
                <p>{html.escape(tour_type)} · {days} giorni · {travelers} viaggiatori</p>
            </div>
            """, unsafe_allow_html=True)

            # Indicatori principali
            c1, c2, c3 = st.columns(3)

            c1.metric("💰 Budget disponibile", f"{budget:.2f} €")
            c2.metric("🧾 Costo stimato", f"{total:.2f} €")
            c3.metric("👤 Costo per persona", f"{per_person:.2f} €")

            st.markdown("### 🌐 IL TUO VIAGGIO")

            tab1, tab2, tab3, tab4 = st.tabs([
                "🌍 PANORAMICA",
                "🗓️ ITINERARIO",
                "✨ ESPERIENZE",
                "💰 BUDGET"
            ])

            with tab1:

                st.markdown("#### ✈️ Presentazione")
                st.write(data["overview"])

                st.markdown("#### ⭐ Punti forti")
                st.info(data["highlights"])

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("""
                    <div class="panel">
                        <div class="panel-title">🚌 TRASPORTO</div>
                    </div>
                    """, unsafe_allow_html=True)

                    st.write(data["transport_info"])

                with col2:
                    st.markdown("""
                    <div class="panel">
                        <div class="panel-title">🏨 ALLOGGIO</div>
                    </div>
                    """, unsafe_allow_html=True)

                    st.write(data["accommodation_info"])

            with tab2:

                st.markdown("#### 📅 Programma giorno per giorno")
                st.markdown(data["itinerary"])

            with tab3:

                st.markdown("#### 🏛️ Attrazioni e attività")
                st.markdown(data["attractions_info"])

                st.divider()

                st.markdown("#### 🍽️ Ristoranti e gastronomia")
                st.markdown(data["meals_info"])

                st.divider()

                st.markdown("#### 🚆 Trasporti locali")
                st.markdown(data["local_transport_info"])

                st.divider()

                st.markdown("#### 🎉 Esperienze speciali")
                st.markdown(data["experience_info"])

            with tab4:

                st.markdown("#### 📊 Analisi delle spese")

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

                c1, c2, c3 = st.columns(3)

                c1.metric("Budget massimo", f"{budget:.2f} €")
                c2.metric("Totale stimato", f"{total:.2f} €")
                c3.metric("Residuo", f"{remaining:.2f} €")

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

                st.markdown("#### 💡 Consigli per risparmiare")
                st.markdown(data["savings_tips"])

                with st.expander("Visualizza i dati tecnici delle spese"):
                    st.json(costs)

            st.caption(
                "Le cifre sono stime generate dall'AI. "
                "Il controllo verifica la somma matematica, "
                "ma non certifica prezzi e disponibilità reali."
            )

        except json.JSONDecodeError:
            st.error("La risposta di JARVIS non è un JSON valido. Riprova.")

        except KeyError as error:
            st.error(f"Manca un dato nella risposta: {error}")

        except Exception as error:
            st.error(f"Si è verificato un errore: {error}")

# =========================================================
# 9. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <b>JARVIS TRAVEL 4.1</b><br>
    FUTURISTIC PREMIUM AI EXPERIENCE<br>
    <span style="color:#62cfff;">YOUR JOURNEY. YOUR CHOICES. YOUR WORLD.</span>
</div>
""", unsafe_allow_html=True)
