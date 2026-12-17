
import streamlit as st
from groq import Groq
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderUnavailable
import plotly.graph_objects as go
import json
import math
import html

# =========================================================
# JARVIS TRAVEL 5.0 - GALAXY EDITION
# =========================================================

st.set_page_config(
    page_title="JARVIS Travel 5.0",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# GRAFICA E ANIMAZIONI
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --cyan: #35e5ff;
    --blue: #168bff;
    --purple: #9272ff;
    --panel: rgba(13, 30, 58, .88);
}

.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, rgba(35,85,180,.25), transparent 50%),
        radial-gradient(ellipse at 10% 70%, rgba(37,111,205,.12), transparent 40%),
        linear-gradient(145deg, #020716, #07152e 55%, #020716);
    color: #f4f8ff;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.3rem;
}

[data-testid="stSidebar"] {
    display: none;
}

h1, h2, h3, h4, p, label {
    color: #f2f7ff;
}

[data-testid="stMarkdownContainer"] p {
    line-height: 1.65;
}

/* ANIMAZIONE STELLE */

.space-header {
    position: relative;
    overflow: hidden;
    min-height: 410px;
    padding: 45px 25px 0;
    border-radius: 24px;
    border: 1px solid rgba(89,174,255,.3);
    background:
        radial-gradient(circle at 15% 20%, white 1px, transparent 2px),
        radial-gradient(circle at 75% 15%, #7ddfff 1px, transparent 2px),
        radial-gradient(circle at 85% 70%, white 1px, transparent 2px),
        radial-gradient(circle at 35% 65%, white 1px, transparent 2px),
        radial-gradient(circle at 55% 25%, #83baff 1px, transparent 2px),
        radial-gradient(ellipse at 50% 100%, rgba(22,109,200,.25), transparent 60%),
        #06122b;
    background-size: 180px 180px, 230px 230px, 190px 190px,
                     250px 250px, 210px 210px, auto, auto;
    box-shadow: 0 15px 65px rgba(0,0,0,.4);
    animation: space-glow 7s ease-in-out infinite alternate;
}

@keyframes space-glow {
    from { box-shadow: 0 10px 40px rgba(0,100,255,.12); }
    to { box-shadow: 0 10px 65px rgba(0,180,255,.24); }
}

.space-header:after {
    content: "";
    position: absolute;
    left: 10%;
    right: 10%;
    bottom: -180px;
    height: 300px;
    border-radius: 50%;
    background: radial-gradient(ellipse, rgba(20,130,255,.3), transparent 68%);
    pointer-events: none;
}

.top-brand {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #c8dfff;
    font-size: 13px;
    letter-spacing: 2px;
}

.online-dot {
    color: #36ffc4;
    font-size: 11px;
}

.hero-content {
    position: relative;
    z-index: 2;
    text-align: center;
    padding-top: 65px;
}

.hero-kicker {
    color: var(--cyan);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 5px;
}

.hero-title {
    font-size: clamp(36px, 5vw, 65px);
    line-height: 1.05;
    font-weight: 800;
    letter-spacing: -2px;
    color: white;
    margin-top: 18px;
    text-shadow: 0 0 35px rgba(50,170,255,.35);
}

.hero-description {
    color: #a9bfdc;
    font-size: 15px;
    margin-top: 18px;
}

.hero-chip {
    display: inline-block;
    margin-top: 20px;
    padding: 9px 18px;
    border-radius: 30px;
    color: #8beaff;
    background: rgba(20,140,220,.12);
    border: 1px solid rgba(60,200,255,.45);
    font-size: 10px;
    letter-spacing: 2px;
}

/* CARD */

.glass {
    background: linear-gradient(145deg, rgba(19,43,75,.9), rgba(8,24,47,.9));
    border: 1px solid rgba(104,176,255,.25);
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 10px 35px rgba(0,0,0,.2);
    backdrop-filter: blur(12px);
}

.glass-title {
    color: #80e6ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.glass-number {
    font-size: 32px;
    color: white;
    font-weight: 800;
    margin-top: 8px;
}

.glass-description {
    color: #9eb5d4;
    font-size: 12px;
}

/* FORM */

[data-testid="stForm"] {
    background: rgba(8,24,48,.85);
    border: 1px solid rgba(89,170,245,.25);
    border-radius: 18px;
    padding: 22px;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #102441 !important;
    color: white !important;
    border: 1px solid #34577d !important;
    border-radius: 10px !important;
}

.stTextInput label,
.stNumberInput label,
.stTextArea label,
.stSelectbox label,
.stMultiSelect label {
    color: #d7e8ff !important;
}

div[data-baseweb="select"] > div {
    background: #102441 !important;
    border-color: #34577d !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(100deg, #0879c9, #14c9dd) !important;
    color: white !important;
    border: 1px solid #61eaff !important;
    border-radius: 10px !important;
    min-height: 46px;
    font-weight: 800 !important;
    transition: all .2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    box-shadow: 0 0 25px rgba(38,195,255,.45);
    transform: translateY(-2px);
}

/* METRICHE */

[data-testid="stMetric"] {
    background: rgba(16,39,69,.85);
    border: 1px solid rgba(92,169,235,.3);
    border-radius: 15px;
    padding: 16px;
}

[data-testid="stMetricLabel"] {
    color: #9db9dc !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    background: #102746;
    color: #d7e8ff;
    border-radius: 9px 9px 0 0;
    padding: 12px;
}

.stTabs [aria-selected="true"] {
    background: #126b99 !important;
    color: white !important;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #168bff, #35e5ff);
}

/* FOOTER */

.footer {
    border-top: 1px solid rgba(95,160,225,.2);
    text-align: center;
    padding: 30px;
    margin-top: 35px;
    color: #718eaf;
    font-size: 10px;
    letter-spacing: 2px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# CONNESSIONE AI
# =========================================================

if "GROQ_API_KEY" not in st.secrets:
    st.error("GROQ_API_KEY non trovata nei Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# =========================================================
# FUNZIONI GEOGRAFICHE
# =========================================================

@st.cache_data(ttl=86400)
def get_coordinates(city):

    geolocator = Nominatim(
        user_agent="jarvis_travel_galaxy_5"
    )

    location = geolocator.geocode(
        city,
        timeout=12
    )

    if location is None:
        return None

    return {
        "lat": location.latitude,
        "lon": location.longitude,
        "address": location.address
    }


def great_circle_points(lat1, lon1, lat2, lon2, count=80):
    """Calcola punti intermedi lungo una rotta sferica."""

    p1 = math.radians(lat1)
    l1 = math.radians(lon1)
    p2 = math.radians(lat2)
    l2 = math.radians(lon2)

    delta = 2 * math.asin(math.sqrt(
        math.sin((p2-p1)/2)**2 +
        math.cos(p1)*math.cos(p2)*math.sin((l2-l1)/2)**2
    ))

    if delta < 1e-8:
        return [lat1, lat2], [lon1, lon2]

    lats = []
    lons = []

    for i in range(count + 1):
        f = i / count

        a = math.sin((1-f)*delta) / math.sin(delta)
        b = math.sin(f*delta) / math.sin(delta)

        x = a*math.cos(p1)*math.cos(l1) + b*math.cos(p2)*math.cos(l2)
        y = a*math.cos(p1)*math.sin(l1) + b*math.cos(p2)*math.sin(l2)
        z = a*math.sin(p1) + b*math.sin(p2)

        lat = math.atan2(z, math.sqrt(x*x+y*y))
        lon = math.atan2(y, x)

        lats.append(math.degrees(lat))
        lons.append(math.degrees(lon))

    return lats, lons


def create_globe(origin, destination):

    lat1, lon1 = origin["lat"], origin["lon"]
    lat2, lon2 = destination["lat"], destination["lon"]

    route_lat, route_lon = great_circle_points(
        lat1, lon1, lat2, lon2
    )

    center_lat = (lat1 + lat2) / 2
    center_lon = (lon1 + lon2) / 2

    fig = go.Figure()

    # Rotta
    fig.add_trace(go.Scattergeo(
        lat=route_lat,
        lon=route_lon,
        mode="lines",
        line=dict(
            width=3,
            color="#38eaff"
        ),
        name="Rotta"
    ))

    # Città di partenza e destinazione
    fig.add_trace(go.Scattergeo(
        lat=[lat1, lat2],
        lon=[lon1, lon2],
        text=["PARTENZA", "DESTINAZIONE"],
        mode="markers+text",
        textposition="top center",
        textfont=dict(
            color="white",
            size=12
        ),
        marker=dict(
            size=12,
            color=["#39eaff", "#a58bff"],
            line=dict(
                color="white",
                width=1.5
            )
        ),
        name="Città"
    ))

    fig.update_layout(
        height=570,
        margin=dict(l=0, r=0, t=10, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        showlegend=False,
        geo=dict(
            projection=dict(
                type="orthographic",
                rotation=dict(
                    lon=center_lon,
                    lat=center_lat
                ),
                scale=1.12
            ),
            showland=True,
            landcolor="#173e65",
            showocean=True,
            oceancolor="#06152e",
            showlakes=True,
            lakecolor="#0b2949",
            showcountries=True,
            countrycolor="#4d83b6",
            showcoastlines=True,
            coastlinecolor="#68c7f5",
            bgcolor="rgba(0,0,0,0)",
            showframe=False
        )
    )

    return fig


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="top-brand">
    <div><b>JARVIS</b> ✦ TRAVEL</div>
    <div class="online-dot">● SYSTEM ONLINE</div>
</div>

<div class="space-header">
    <div class="hero-content">
        <div class="hero-kicker">GALAXY EDITION · 5.0</div>
        <div class="hero-title">EXPLORE THE<br>WORLD WITH AI</div>
        <div class="hero-description">
            Il tuo universo di viaggi. Una nuova destinazione alla volta.
        </div>
        <div class="hero-chip">✦ NEXT GENERATION TRAVEL INTELLIGENCE ✦</div>
    </div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# NAVIGAZIONE
# =========================================================

page = st.radio(
    "Sezione",
    ["🌍 Travel planner", "📊 Dashboard", "🤖 About JARVIS"],
    horizontal=True,
    label_visibility="collapsed"
)

# =========================================================
# SESSION STATE
# =========================================================

if "trip" not in st.session_state:
    st.session_state.trip = None

# =========================================================
# TRAVEL PLANNER
# =========================================================

if page == "🌍 Travel planner":

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="glass">
            <div class="glass-title">AI ENGINE</div>
            <div class="glass-number">ONLINE</div>
            <div class="glass-description">Groq intelligence connected</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="glass">
            <div class="glass-title">3D PLANET</div>
            <div class="glass-number">ACTIVE</div>
            <div class="glass-description">Interactive globe visualization</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="glass">
            <div class="glass-title">TRAVEL SYSTEM</div>
            <div class="glass-number">5.0</div>
            <div class="glass-description">Galaxy edition</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## ✦ CREA IL TUO VIAGGIO")
    st.caption("Configura la missione e lascia che JARVIS organizzi il tuo itinerario.")

    tours = [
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

    paces = [
        "Tranquillo",
        "Equilibrato",
        "Intenso"
    ]

    with st.form("jarvis_form"):

        st.markdown("### 📍 DESTINAZIONE")

        x, y = st.columns(2)

        with x:
            departure = st.text_input("Città di partenza", "Bari")

        with y:
            destination = st.text_input("Destinazione", "Roma")

        st.divider()
        st.markdown("### 🗓️ DETTAGLI")

        x, y, z = st.columns(3)

        with x:
            days = st.number_input("Giorni", 1, 30, 3)

        with y:
            nights = st.number_input("Notti", 0, 30, 2)

        with z:
            travelers = st.number_input("Viaggiatori", 1, 20, 1)

        budget = st.number_input(
            "Budget totale del gruppo (€)",
            min_value=1,
            max_value=100000,
            value=500,
            step=50
        )

        st.divider()
        st.markdown("### ✦ PERSONALIZZA LA MISSIONE")

        tour_type = st.selectbox("Tipo di tour", tours)

        interests = st.multiselect(
            "Interessi",
            [
                "Monumenti e storia",
                "Musei e arte",
                "Chiese e luoghi sacri",
                "Eventi e spettacoli",
                "Parchi divertimento",
                "Natura ed escursioni",
                "Spiagge e mare",
                "Gastronomia",
                "Vita notturna",
                "Shopping",
                "Sport",
                "Esperienze locali"
            ],
            default=["Monumenti e storia", "Musei e arte"]
        )

        pace = st.selectbox("Ritmo del viaggio", paces, index=1)

        special = st.text_area(
            "Richieste particolari",
            placeholder="Scrivi qui le tue preferenze..."
        )

        submitted = st.form_submit_button(
            "🚀 AVVIA LA MISSIONE",
            use_container_width=True
        )

    if submitted:

        if not departure.strip() or not destination.strip():
            st.error("Inserisci partenza e destinazione.")
            st.stop()

        with st.spinner("🤖 JARVIS sta elaborando la missione..."):

            try:

                system_prompt = """
Sei JARVIS Travel 5.0, assistente AI per viaggi.

Crea itinerari realistici, organizzati e personalizzati.

REGOLE:
- Il budget è totale per il gruppo.
- I costi numerici sono totali per il gruppo.
- Rispetta giorni, notti e viaggiatori.
- Non inventare prenotazioni o disponibilità verificate.
- Non dichiarare di aver consultato prezzi in tempo reale.
- Se il budget non basta, dichiaralo.
- Restituisci esclusivamente JSON valido.

FORMATO:

{
"title": "Titolo",
"overview": "Presentazione",
"highlights": "Punti forti",
"transport_info": "Trasporto",
"accommodation_info": "Alloggio",
"itinerary": "Programma giorno per giorno",
"attractions_info": "Attrazioni",
"meals_info": "Pasti",
"local_transport_info": "Trasporti locali",
"experience_info": "Esperienze",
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

I costi devono essere numeri non negativi.
"""

                user_prompt = f"""
Partenza: {departure}
Destinazione: {destination}
Giorni: {days}
Notti: {nights}
Viaggiatori: {travelers}
Budget totale: {budget} euro.
Tipo tour: {tour_type}
Interessi: {", ".join(interests)}
Ritmo: {pace}
Richieste: {special}

Organizza il viaggio in modo dettagliato.
"""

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

                if start == -1:
                    raise ValueError("JSON non trovato nella risposta AI.")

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
                        raise ValueError(f"Costo non valido: {category}")

                    if not math.isfinite(value) or value < 0:
                        raise ValueError(f"Costo non valido: {category}")

                    costs[category] = float(value)

                total = math.fsum(costs.values())

                # Coordinate delle città
                origin = None
                target = None
                map_error = None

                try:
                    origin = get_coordinates(departure)
                    target = get_coordinates(destination)

                    if not origin or not target:
                        map_error = "Non sono riuscito a trovare una delle due città."

                except (GeocoderTimedOut, GeocoderUnavailable):
                    map_error = "Il servizio geografico non risponde al momento."

                except Exception:
                    map_error = "Errore durante la ricerca delle coordinate."

                st.session_state.trip = {
                    "data": data,
                    "costs": costs,
                    "total": total,
                    "budget": float(budget),
                    "travelers": int(travelers),
                    "days": int(days),
                    "nights": int(nights),
                    "departure": departure,
                    "destination": destination,
                    "origin": origin,
                    "target": target,
                    "map_error": map_error
                }

            except Exception as error:
                st.error(f"Errore durante la generazione: {error}")

    # =====================================================
    # RISULTATI
    # =====================================================

    trip = st.session_state.trip

    if trip:

        data = trip["data"]
        costs = trip["costs"]
        total = trip["total"]
        budget_value = trip["budget"]
        remaining = budget_value - total
        per_person = total / trip["travelers"]

        st.divider()
        st.markdown("## 🌌 LA TUA MISSIONE È PRONTA")

        st.markdown(f"""
        <div class="glass">
            <div class="glass-title">YOUR DESTINATION</div>
            <div class="glass-number">{html.escape(str(data["title"]))}</div>
            <div class="glass-description">
                {html.escape(trip["departure"])} → {html.escape(trip["destination"])}
            </div>
        </div>
        """, unsafe_allow_html=True)

        m1, m2, m3 = st.columns(3)
        m1.metric("Budget totale", f"{budget_value:.2f} €")
        m2.metric("Costo stimato", f"{total:.2f} €")
        m3.metric("Per persona", f"{per_person:.2f} €")

        # GLOBO 3D
        st.markdown("### 🌍 PLANET EARTH — 3D ROUTE")

        if trip["origin"] and trip["target"]:

            fig = create_globe(trip["origin"], trip["target"])

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={
                    "displayModeBar": True,
                    "scrollZoom": True,
                    "displaylogo": False,
                    "responsive": True
                }
            )

            st.caption(
                "Globo terrestre interattivo: puoi ruotare la visualizzazione "
                "e osservare la rotta tra partenza e destinazione."
            )

        else:
            st.warning(
                trip["map_error"] or
                "Mappa non disponibile per queste località."
            )

        # SCHEDE
        tab1, tab2, tab3, tab4 = st.tabs([
            "🌍 Panoramica",
            "🗓️ Itinerario",
            "✨ Esperienze",
            "💰 Budget"
        ])

        with tab1:

            st.markdown("### La tua esperienza")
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
            st.markdown("### 🍽️ Pasti")
            st.markdown(data["meals_info"])

            st.divider()
            st.markdown("### 🚆 Trasporti locali")
            st.markdown(data["local_transport_info"])

            st.divider()
            st.markdown("### 🎉 Esperienze speciali")
            st.markdown(data["experience_info"])

        with tab4:

            labels = {
                "transport": "Trasporto",
                "accommodation": "Alloggio",
                "meals": "Pasti",
                "attractions": "Attrazioni",
                "local_transport": "Trasporti locali",
                "extras": "Extra"
            }

            st.markdown("### 📊 Analisi delle spese")

            for key, label in labels.items():
                st.write(f"**{label}:** {costs[key]:.2f} €")

            st.divider()

            st.metric("Budget residuo", f"{remaining:.2f} €")

            st.progress(min(total / budget_value, 1.0))

            if remaining >= 0:
                st.success(f"Budget rispettato. Restano {remaining:.2f} €.")
            else:
                st.error(f"Budget superato di {abs(remaining):.2f} €.")

            st.markdown("### 💡 Consigli per risparmiare")
            st.markdown(data["savings_tips"])

            with st.expander("Dati dettagliati delle spese"):
                st.json(costs)

        st.caption(
            "I prezzi sono stime generate dall'AI. "
            "Il controllo verifica la somma, non la disponibilità "
            "reale di voli, hotel o attrazioni."
        )

# =========================================================
# DASHBOARD
# =========================================================

elif page == "📊 Dashboard":

    st.markdown("## 📊 TRAVEL COMMAND CENTER")

    trip = st.session_state.trip

    if trip:

        a, b, c = st.columns(3)

        a.metric("Costo ultimo viaggio", f'{trip["total"]:.2f} €')
        b.metric("Viaggiatori", trip["travelers"])
        c.metric("Durata", f'{trip["days"]} giorni')

        st.markdown("### Distribuzione delle spese")

        labels = {
            "transport": "Trasporto",
            "accommodation": "Alloggio",
            "meals": "Pasti",
            "attractions": "Attrazioni",
            "local_transport": "Trasporti locali",
            "extras": "Extra"
        }

        for key, label in labels.items():
            value = trip["costs"][key]
            st.write(f"**{label}: {value:.2f} €**")
            st.progress(
                min(value / max(trip["total"], 1), 1.0)
            )

    else:
        st.info("Genera un viaggio per attivare la dashboard.")

# =========================================================
# ABOUT
# =========================================================

elif page == "🤖 About JARVIS":

    st.markdown("## 🤖 JARVIS TRAVEL 5.0")

    st.markdown("""
    <div class="glass">
        <div class="glass-title">GALAXY EDITION</div>
        <div class="glass-number">THE FUTURE OF TRAVEL</div>
        <p>Un assistente AI per progettare viaggi personalizzati.</p>
        <br>
        <p>🌍 Globo terrestre interattivo</p>
        <p>✈️ Visualizzazione delle rotte</p>
        <p>🤖 Pianificazione tramite intelligenza artificiale</p>
        <p>💰 Controllo del budget</p>
        <p>📊 Dashboard delle spese</p>
        <br>
        <div class="glass-title">TECHNOLOGY</div>
        <p>Python · Streamlit · Groq · Plotly · OpenStreetMap</p>
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "La mappa mostra una visualizzazione geografica e una rotta "
        "stimata: non rappresenta una navigazione aerea certificata."
    )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    JARVIS TRAVEL 5.0 · GALAXY EDITION<br>
    YOUR WORLD. YOUR JOURNEY. YOUR AI.
</div>
""", unsafe_allow_html=True)
