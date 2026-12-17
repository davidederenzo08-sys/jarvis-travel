
import streamlit as st
from groq import Groq
import json
import math
import html

# =========================================================
# 1. CONFIGURAZIONE
# =========================================================

st.set_page_config(
    page_title="JARVIS Travel 4.2",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. STILE GRAFICO
# =========================================================

st.markdown("""
<style>

/* PAGINA */

.stApp {
    background:
        radial-gradient(ellipse at 50% 38%, rgba(19, 76, 143, .25), transparent 42%),
        radial-gradient(ellipse at 10% 10%, rgba(0, 111, 190, .12), transparent 35%),
        linear-gradient(160deg, #02091b 0%, #06142d 55%, #020a18 100%);
    color: #f4f8ff;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* TESTI */

h1, h2, h3, h4, p, label {
    color: #f4f8ff;
}

p, li {
    line-height: 1.65;
}

small {
    color: #a9bad4;
}

/* HEADER */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 12px 25px 12px;
}

.brand {
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #ffffff;
}

.brand span {
    color: #29d9ff;
}

.status {
    font-size: 11px;
    color: #9db8d9;
    letter-spacing: 2px;
}

/* HERO */

.hero {
    position: relative;
    min-height: 510px;
    overflow: hidden;
    border-radius: 22px;
    background:
        radial-gradient(circle at 50% 80%, rgba(23, 112, 190, .24), transparent 38%),
        radial-gradient(circle at 15% 15%, rgba(255,255,255,.09) 1px, transparent 2px),
        radial-gradient(circle at 70% 22%, rgba(255,255,255,.7) 1px, transparent 2px),
        radial-gradient(circle at 88% 40%, rgba(255,255,255,.6) 1px, transparent 2px),
        radial-gradient(circle at 28% 42%, rgba(255,255,255,.7) 1px, transparent 2px),
        radial-gradient(circle at 62% 55%, rgba(255,255,255,.5) 1px, transparent 2px),
        linear-gradient(180deg, #081638 0%, #06142c 65%, #03101f 100%);
    border: 1px solid rgba(95, 155, 230, .22);
    box-shadow: 0 18px 60px rgba(0,0,0,.3);
    margin-bottom: 24px;
}

.hero-content {
    position: relative;
    z-index: 3;
    text-align: center;
    padding-top: 55px;
}

.hero-kicker {
    color: #62dfff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
    text-transform: uppercase;
}

.hero-title {
    color: #ffffff;
    font-size: clamp(32px, 5vw, 56px);
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-top: 15px;
    text-shadow: 0 0 30px rgba(88, 174, 255, .18);
}

.hero-subtitle {
    color: #b6c8e2;
    font-size: 15px;
    margin-top: 14px;
}

.hero-tag {
    display: inline-block;
    margin-top: 15px;
    padding: 8px 17px;
    background: #f4c928;
    color: #10182b;
    font-size: 12px;
    font-weight: 800;
    border-radius: 5px;
}

/* PIANETA */

.earth {
    position: absolute;
    z-index: 1;
    width: 110%;
    height: 330px;
    left: -5%;
    bottom: -215px;
    border-radius: 50% 50% 0 0;
    background:
        radial-gradient(ellipse at 50% 0%, rgba(255,255,255,.95) 0%, rgba(112,202,255,.85) 3%, transparent 13%),
        radial-gradient(ellipse at 35% 12%, rgba(105,174,225,.8), transparent 27%),
        radial-gradient(ellipse at 70% 15%, rgba(53,133,197,.8), transparent 30%),
        radial-gradient(ellipse at 50% 25%, #1a5d9c 0%, #0c3569 38%, #061b3d 70%, #020b1a 100%);
    border-top: 3px solid rgba(150, 224, 255, .9);
    box-shadow:
        0 -12px 55px rgba(59, 177, 255, .48),
        inset 0 20px 55px rgba(93, 186, 255, .18);
}

.earth:before {
    content: "";
    position: absolute;
    inset: 12px 5% auto 5%;
    height: 85px;
    border-radius: 50%;
    background:
        repeating-linear-gradient(165deg, transparent 0 12px, rgba(190,230,255,.10) 13px 15px),
        radial-gradient(ellipse at 50% 0%, rgba(220,244,255,.42), transparent 65%);
    filter: blur(5px);
}

.earth:after {
    content: "";
    position: absolute;
    top: 28px;
    left: 18%;
    width: 64%;
    height: 100px;
    border-top: 1px solid rgba(204,239,255,.45);
    border-radius: 50%;
    transform: rotate(-4deg);
}

/* ROTTA */

.route-line {
    position: absolute;
    z-index: 2;
    top: 72%;
    left: 17%;
    width: 66%;
    border-top: 1px dashed rgba(216,239,255,.8);
    transform: rotate(-5deg);
}

.route-label {
    position: absolute;
    z-index: 3;
    top: 68%;
    left: 47%;
    padding: 5px 12px;
    border-radius: 20px;
    background: rgba(215,235,255,.2);
    border: 1px solid rgba(255,255,255,.3);
    color: white;
    font-size: 10px;
}

/* PANNELLI */

.glass-card {
    background: linear-gradient(145deg, rgba(26,48,78,.88), rgba(11,28,51,.88));
    border: 1px solid rgba(116,173,226,.23);
    border-radius: 17px;
    padding: 19px;
    box-shadow: 0 10px 30px rgba(0,0,0,.18);
    backdrop-filter: blur(14px);
    margin-bottom: 16px;
}

.card-heading {
    color: #f5f8ff;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 12px;
}

.mini-label {
    color: #8da9ca;
    font-size: 10px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.big-number {
    color: white;
    font-size: 35px;
    font-weight: 700;
    line-height: 1.2;
}

.muted {
    color: #9db1cd;
    font-size: 12px;
}

/* FORM */

[data-testid="stForm"] {
    background: rgba(10, 26, 49, .85);
    border: 1px solid rgba(98,170,230,.25);
    border-radius: 18px;
    padding: 22px;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #10233e !important;
    color: white !important;
    border: 1px solid #365578 !important;
    border-radius: 9px !important;
}

.stTextInput label,
.stNumberInput label,
.stTextArea label,
.stSelectbox label,
.stMultiSelect label {
    color: #dceaff !important;
}

div[data-baseweb="select"] > div {
    background: #10233e !important;
    border-color: #365578 !important;
    color: white !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

/* PULSANTI */

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #087cb8, #19c4df) !important;
    color: #ffffff !important;
    border: 1px solid #61dfff !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    min-height: 43px;
    transition: .2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    box-shadow: 0 0 22px rgba(34,190,255,.4);
    transform: translateY(-2px);
}

/* METRICHE */

[data-testid="stMetric"] {
    background: rgba(18,42,70,.85);
    border: 1px solid rgba(102,173,230,.25);
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stMetricLabel"] {
    color: #9cb9d9 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 7px;
}

.stTabs [data-baseweb="tab"] {
    background: #122a49;
    color: #c8d9ef;
    border-radius: 8px 8px 0 0;
    padding: 10px 15px;
}

.stTabs [aria-selected="true"] {
    background: #17628e !important;
    color: white !important;
}

/* GRAFICO */

.bar-chart {
    height: 145px;
    display: flex;
    align-items: end;
    justify-content: space-around;
    gap: 12px;
    padding: 12px 8px 0 8px;
}

.bar {
    width: 20%;
    min-height: 8px;
    border-radius: 7px 7px 2px 2px;
    background: linear-gradient(180deg, #31f3e7, #0ba7c7);
    box-shadow: 0 0 18px rgba(24,222,230,.22);
}

.footer {
    text-align: center;
    color: #718eaf;
    font-size: 11px;
    letter-spacing: 1.5px;
    padding: 28px 0 12px 0;
    border-top: 1px solid rgba(112,164,215,.15);
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. HEADER E NAVIGAZIONE
# =========================================================

st.markdown("""
<div class="topbar">
    <div class="brand">JARVIS<span>✦</span> TRAVEL</div>
    <div class="status">ADVANCED AI TRAVEL SYSTEM &nbsp; ● ONLINE</div>
</div>
""", unsafe_allow_html=True)

page = st.radio(
    "Navigazione",
    ["🌍 Pianifica", "📊 Statistiche", "ℹ️ Informazioni"],
    horizontal=True,
    label_visibility="collapsed"
)

# =========================================================
# 4. HERO
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-content">
        <div class="hero-kicker">Your world. Reimagined.</div>
        <div class="hero-title">Plan your travel<br>with AI</div>
        <div class="hero-subtitle">
            Scopri il mondo. JARVIS progetta il viaggio perfetto per te.
        </div>
        <div class="hero-tag">✦ POWERED BY ARTIFICIAL INTELLIGENCE ✦</div>
    </div>
    <div class="route-line"></div>
    <div class="route-label">YOUR NEXT JOURNEY</div>
    <div class="earth"></div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 5. CONNESSIONE AI
# =========================================================

if "GROQ_API_KEY" not in st.secrets:
    st.error("Chiave GROQ_API_KEY non trovata. Controlla i Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# =========================================================
# 6. SESSION STATE
# =========================================================

if "trip_data" not in st.session_state:
    st.session_state.trip_data = None

if "trip_budget" not in st.session_state:
    st.session_state.trip_budget = 0

if "trip_travelers" not in st.session_state:
    st.session_state.trip_travelers = 1

# =========================================================
# 7. PAGINA PIANIFICAZIONE
# =========================================================

if page == "🌍 Pianifica":

    left, right = st.columns([1.2, 1])

    with left:
        st.markdown("""
        <div class="glass-card">
            <div class="card-heading">✈️ Travel overview</div>
            <div class="mini-label">YOUR PERSONAL AI TRAVEL PLANNER</div>
            <br>
            <div class="muted">
                Crea un'esperienza su misura: scegli la destinazione,
                definisci il budget e lascia che JARVIS organizzi
                il tuo itinerario.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="glass-card">
            <div class="card-heading">🤖 System status</div>
            <div class="mini-label">AI CONNECTION</div>
            <div class="big-number">ONLINE</div>
            <div class="muted">Motore AI collegato tramite Groq</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## ✦ Create your journey")
    st.caption("Configura il viaggio e genera il tuo itinerario personalizzato.")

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

    with st.form("travel_form"):

        st.markdown("### 📍 Destinazione")

        col1, col2 = st.columns(2)

        with col1:
            departure = st.text_input("Città di partenza", "Bari")

        with col2:
            destination = st.text_input("Destinazione", "Roma")

        st.divider()
        st.markdown("### 🗓️ Dettagli del viaggio")

        c1, c2, c3 = st.columns(3)

        with c1:
            days = st.number_input("Giorni", 1, 30, 3)

        with c2:
            nights = st.number_input("Notti", 0, 30, 2)

        with c3:
            travelers = st.number_input("Viaggiatori", 1, 20, 1)

        budget = st.number_input(
            "Budget massimo complessivo (€)",
            min_value=1,
            max_value=100000,
            value=500,
            step=50
        )

        st.caption("Il budget indicato è totale per tutto il gruppo.")

        st.divider()
        st.markdown("### 🎯 Personalizza la tua esperienza")

        tour_type = st.selectbox("Tipo di tour", tour_options)

        interests = st.multiselect(
            "I tuoi interessi",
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

        pace = st.selectbox("Ritmo del viaggio", pace_options)

        special_requests = st.text_area(
            "Richieste particolari",
            placeholder="Es. Preferisco attività gratuite, evitare lunghe camminate..."
        )

        submitted = st.form_submit_button(
            "🚀 GENERA IL MIO VIAGGIO",
            use_container_width=True
        )

    # =====================================================
    # 8. CHIAMATA AI
    # =====================================================

    if submitted:

        if not departure.strip() or not destination.strip():
            st.error("Inserisci la città di partenza e la destinazione.")
            st.stop()

        system_prompt = """
Sei JARVIS TRAVEL 4.2, un assistente AI professionale
specializzato nella pianificazione di viaggi.

Crea itinerari personalizzati, chiari, realistici e dettagliati.

REGOLE:
1. Il budget è complessivo per tutti i viaggiatori.
2. Tutti i costi numerici sono totali per il gruppo.
3. Non inventare disponibilità, orari o prezzi verificati.
4. Non affermare di aver consultato informazioni in tempo reale.
5. Rispetta giorni, notti e numero di viaggiatori.
6. Adatta il viaggio al tipo di tour e agli interessi.
7. Se il budget è insufficiente, dichiaralo.
8. Non modificare i costi per farli rientrare nel budget.
9. Restituisci esclusivamente JSON valido.

FORMATO JSON:

{
  "title": "Titolo del viaggio",
  "overview": "Presentazione",
  "highlights": "Punti forti",
  "transport_info": "Trasporto andata e ritorno",
  "accommodation_info": "Alloggio",
  "itinerary": "Programma dettagliato giorno per giorno",
  "attractions_info": "Attrazioni e attività",
  "meals_info": "Pasti e gastronomia",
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

I sei costi devono essere numeri non negativi,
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

Tipo di tour: {tour_type}
Interessi: {", ".join(interests) if interests else "Nessuna preferenza"}
Ritmo: {pace}
Richieste: {special_requests if special_requests else "Nessuna"}

Crea un itinerario dettagliato e personalizzato.
Includi trasporto, alloggio, pasti, attrazioni,
esperienze e trasporti locali.
Tutti i costi devono essere complessivi per il gruppo.
"""

        with st.spinner("✦ JARVIS sta progettando il tuo viaggio..."):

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

                answer = response.choices[0].message.content or ""
                start = answer.find("{")

                if start < 0:
                    raise ValueError("Risposta JSON non trovata.")

                data, _ = json.JSONDecoder().raw_decode(answer[start:])

                required = [
                    "title", "overview", "highlights",
                    "transport_info", "accommodation_info",
                    "itinerary", "attractions_info",
                    "meals_info", "local_transport_info",
                    "experience_info", "savings_tips", "expenses"
                ]

                for field in required:
                    if field not in data:
                        raise ValueError(f"Campo mancante: {field}")

                categories = [
                    "transport", "accommodation", "meals",
                    "attractions", "local_transport", "extras"
                ]

                costs = {}

                for category in categories:
                    value = data["expenses"][category]

                    if isinstance(value, bool) or not isinstance(value, (int, float)):
                        raise ValueError(f"Costo non numerico: {category}")

                    if not math.isfinite(value) or value < 0:
                        raise ValueError(f"Costo non valido: {category}")

                    costs[category] = float(value)

                total = math.fsum(costs.values())

                st.session_state.trip_data = {
                    "data": data,
                    "costs": costs,
                    "total": total,
                    "budget": float(budget),
                    "travelers": int(travelers),
                    "days": int(days),
                    "nights": int(nights),
                    "departure": departure,
                    "destination": destination,
                    "tour_type": tour_type
                }

                st.session_state.trip_budget = float(budget)
                st.session_state.trip_travelers = int(travelers)

            except json.JSONDecodeError:
                st.error("La risposta di JARVIS non è un JSON valido. Riprova.")

            except KeyError as error:
                st.error(f"Manca un dato nella risposta: {error}")

            except Exception as error:
                st.error(f"Si è verificato un errore: {error}")

    # =====================================================
    # 9. VISUALIZZAZIONE RISULTATI
    # =====================================================

    trip = st.session_state.trip_data

    if trip:

        data = trip["data"]
        costs = trip["costs"]
        total = trip["total"]
        budget_value = trip["budget"]
        travelers_value = trip["travelers"]

        remaining = budget_value - total
        per_person = total / travelers_value

        st.divider()
        st.markdown("## ✦ Your journey")

        st.markdown(f"""
        <div class="glass-card">
            <div class="mini-label">PERSONALIZED AI ITINERARY</div>
            <div class="big-number">{html.escape(str(data["title"]))}</div>
            <div class="muted">
                {html.escape(trip["departure"])} → {html.escape(trip["destination"])}
                &nbsp; | &nbsp; {trip["days"]} giorni
                &nbsp; | &nbsp; {travelers_value} viaggiatori
            </div>
        </div>
        """, unsafe_allow_html=True)

        a, b, c = st.columns(3)

        a.metric("💰 Budget", f"{budget_value:.2f} €")
        b.metric("🧾 Costo stimato", f"{total:.2f} €")
        c.metric("👤 Per persona", f"{per_person:.2f} €")

        tab1, tab2, tab3, tab4 = st.tabs([
            "🌍 Panoramica",
            "🗓️ Itinerario",
            "✨ Esperienze",
            "💰 Budget"
        ])

        with tab1:

            st.markdown("### La tua destinazione")
            st.write(data["overview"])

            st.markdown("### ⭐ Punti forti")
            st.info(data["highlights"])

            x, y = st.columns(2)

            with x:
                st.markdown("#### 🚌 Trasporto")
                st.write(data["transport_info"])

            with y:
                st.markdown("#### 🏨 Alloggio")
                st.write(data["accommodation_info"])

        with tab2:

            st.markdown("### 📅 Programma giorno per giorno")
            st.markdown(data["itinerary"])

        with tab3:

            st.markdown("### 🏛️ Attrazioni")
            st.markdown(data["attractions_info"])

            st.divider()
            st.markdown("### 🍽️ Pasti e gastronomia")
            st.markdown(data["meals_info"])

            st.divider()
            st.markdown("### 🚆 Trasporti locali")
            st.markdown(data["local_transport_info"])

            st.divider()
            st.markdown("### 🎉 Esperienze speciali")
            st.markdown(data["experience_info"])

        with tab4:

            st.markdown("### 📊 Analisi del budget")

            labels = {
                "transport": "🚌 Trasporto",
                "accommodation": "🏨 Alloggio",
                "meals": "🍽️ Pasti",
                "attractions": "🎟️ Attrazioni",
                "local_transport": "🚇 Trasporti locali",
                "extras": "🛍️ Extra"
            }

            for category, label in labels.items():
                st.write(f"**{label}:** {costs[category]:.2f} €")

            st.divider()

            m1, m2, m3 = st.columns(3)

            m1.metric("Budget massimo", f"{budget_value:.2f} €")
            m2.metric("Spesa stimata", f"{total:.2f} €")
            m3.metric("Differenza", f"{remaining:.2f} €")

            progress = min(total / budget_value, 1.0)
            st.progress(progress)

            if remaining >= 0:
                st.success(f"Budget rispettato. Restano {remaining:.2f} €.")
            else:
                st.error(f"Budget superato di {abs(remaining):.2f} €.")

            st.markdown("### 💡 Consigli per risparmiare")
            st.markdown(data["savings_tips"])

            with st.expander("Visualizza dati delle spese"):
                st.json(costs)

        st.caption(
            "I costi sono stime generate dall'AI. "
            "Il controllo verifica la somma matematica, "
            "ma non certifica prezzi o disponibilità reali."
        )

# =========================================================
# 10. STATISTICHE
# =========================================================

elif page == "📊 Statistiche":

    st.markdown("## 📊 Travel statistics")

    trip = st.session_state.trip_data

    if trip:

        costs = trip["costs"]
        total = trip["total"]

        st.markdown("### Ultimo viaggio generato")

        a, b, c = st.columns(3)
        a.metric("Costo totale", f"{total:.2f} €")
        b.metric("Viaggiatori", trip["travelers"])
        c.metric("Durata", f'{trip["days"]} giorni')

        st.markdown("### Distribuzione delle spese")

        names = {
            "transport": "Trasporto",
            "accommodation": "Alloggio",
            "meals": "Pasti",
            "attractions": "Attrazioni",
            "local_transport": "Trasporti locali",
            "extras": "Extra"
        }

        for key, name in names.items():
            value = costs[key]
            st.write(f"**{name}** — {value:.2f} €")
            st.progress(min(value / max(total, 1), 1.0))

    else:

        st.info("Genera prima un viaggio per visualizzare le statistiche.")

# =========================================================
# 11. INFORMAZIONI
# =========================================================

elif page == "ℹ️ Informazioni":

    st.markdown("## 🤖 About JARVIS Travel")

    st.markdown("""
    <div class="glass-card">
        <div class="card-heading">JARVIS TRAVEL 4.2</div>
        <p>
        Un assistente intelligente progettato per aiutarti
        a organizzare viaggi personalizzati.
        </p>
        <div class="mini-label">FEATURES</div>
        <p>✦ Itinerari personalizzati</p>
        <p>✦ Tour culturali, religiosi, sportivi e di divertimento</p>
        <p>✦ Analisi del budget</p>
        <p>✦ Organizzazione delle attività</p>
        <p>✦ Stime dei costi per tutto il gruppo</p>
        <br>
        <div class="mini-label">AI ENGINE</div>
        <p>Groq · openai/gpt-oss-20b</p>
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "JARVIS non verifica ancora prezzi, prenotazioni o disponibilità "
        "in tempo reale. Le informazioni economiche sono stime AI."
    )

# =========================================================
# 12. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    JARVIS TRAVEL 4.2<br>
    FUTURE OF TRAVEL INTELLIGENCE<br>
    <span style="color:#36d7f0;">
        YOUR WORLD. YOUR JOURNEY. YOUR AI.
    </span>
</div>
""", unsafe_allow_html=True)

