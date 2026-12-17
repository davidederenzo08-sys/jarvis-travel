
import streamlit as st
import streamlit.components.v1 as components
from streamlit_folium import st_folium
from groq import Groq
from geopy.geocoders import Nominatim
import plotly.graph_objects as go
import folium
import requests
import json
import math
import html
import time

# ============================================================
# JARVIS TRAVEL 5.1 - GALAXY PREMIUM
# ============================================================

st.set_page_config(
    page_title="JARVIS Travel 5.1",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# STILE GRAFICO
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --azzurro: #39dfff;
    --blu: #168bff;
    --viola: #9c83ff;
    --testo: #f3f8ff;
    --secondario: #a9bfdc;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, rgba(35,90,190,.25), transparent 55%),
        radial-gradient(ellipse at 10% 70%, rgba(30,130,220,.12), transparent 40%),
        linear-gradient(145deg,#020817,#07152d 55%,#020817);
    color: var(--testo);
    font-family: Inter, sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] {
    background: #eaf2fa !important;
}

[data-testid="stSidebar"] * {
    color: #172b43 !important;
}

h1,h2,h3,h4,p,label {
    color: var(--testo);
}

.hero {
    position: relative;
    overflow: hidden;
    min-height: 390px;
    border-radius: 25px;
    border: 1px solid rgba(100,190,255,.32);
    background:
        radial-gradient(circle at 12% 20%,white 1px,transparent 2px),
        radial-gradient(circle at 78% 17%,#7ceaff 1px,transparent 2px),
        radial-gradient(circle at 87% 68%,white 1px,transparent 2px),
        radial-gradient(circle at 32% 75%,white 1px,transparent 2px),
        radial-gradient(ellipse at 50% 110%,rgba(22,120,255,.5),transparent 65%),
        linear-gradient(130deg,#06112c,#0a2450 55%,#031329);
    background-size: 180px 180px,230px 230px,190px 190px,250px 250px,auto,auto;
    box-shadow: 0 15px 65px rgba(0,0,0,.4);
    animation: bagliore 7s ease-in-out infinite alternate;
}

@keyframes bagliore {
    from { box-shadow: 0 10px 35px rgba(0,100,255,.12); }
    to { box-shadow: 0 10px 65px rgba(0,190,255,.28); }
}

.hero:after {
    content: "";
    position: absolute;
    left: 10%;
    right: 10%;
    bottom: -180px;
    height: 300px;
    border-radius: 50%;
    background: radial-gradient(ellipse,rgba(30,140,255,.3),transparent 70%);
}

.hero-content {
    position: relative;
    z-index: 2;
    text-align: center;
    padding: 75px 15px 50px;
}

.hero-kicker {
    color: var(--azzurro);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 5px;
}

.hero-title {
    color: white;
    font-size: clamp(38px,5vw,68px);
    line-height: 1.08;
    font-weight: 800;
    letter-spacing: -2px;
    margin-top: 18px;
    text-shadow: 0 0 35px rgba(50,170,255,.4);
}

.hero-subtitle {
    color: #b6cbe5;
    margin-top: 17px;
    font-size: 15px;
}

.hero-chip {
    display: inline-block;
    margin-top: 22px;
    padding: 10px 18px;
    border-radius: 30px;
    color: #8beaff;
    background: rgba(20,140,220,.12);
    border: 1px solid rgba(60,200,255,.45);
    font-size: 10px;
    letter-spacing: 2px;
}

.brand {
    display: flex;
    justify-content: space-between;
    padding: 5px 5px 18px;
    color: #d7eaff;
    font-size: 13px;
    letter-spacing: 2px;
}

.online {
    color: #43ffc5;
    font-size: 11px;
}

.panel {
    background: linear-gradient(145deg,rgba(19,43,75,.94),rgba(8,24,47,.94));
    border: 1px solid rgba(104,176,255,.27);
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 10px 35px rgba(0,0,0,.2);
}

.panel-label {
    color: #80e6ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.panel-number {
    font-size: 30px;
    color: white;
    font-weight: 800;
    margin-top: 8px;
}

.panel-description {
    color: #a9bfdc;
    font-size: 12px;
}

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

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(100deg,#0879c9,#14c9dd) !important;
    color: white !important;
    border: 1px solid #61eaff !important;
    border-radius: 10px !important;
    min-height: 45px;
    font-weight: 800 !important;
    transition: all .2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    box-shadow: 0 0 25px rgba(38,195,255,.45);
    transform: translateY(-2px);
}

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

.footer {
    border-top: 1px solid rgba(95,160,225,.2);
    text-align: center;
    padding: 30px;
    margin-top: 35px;
    color: #819ab9;
    font-size: 10px;
    letter-spacing: 2px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# CONFIGURAZIONE
# ============================================================

if "GROQ_API_KEY" not in st.secrets:
    st.error("Chiave Groq non trovata. Controlla i Secrets di Streamlit.")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

HEADERS = {
    "User-Agent": "JARVIS-Travel/5.1"
}

# ============================================================
# GEOCODIFICA
# ============================================================

@st.cache_data(ttl=86400)
def cerca_citta(nome):

    geolocator = Nominatim(
        user_agent="jarvis_travel_51"
    )

    risultato = geolocator.geocode(
        nome,
        timeout=15
    )

    if not risultato:
        return None

    return {
        "nome": risultato.address,
        "lat": risultato.latitude,
        "lon": risultato.longitude
    }


# ============================================================
# PERCORSO STRADALE OSRM
# ============================================================

@st.cache_data(ttl=3600)
def cerca_percorso(lon1, lat1, lon2, lat2):

    url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{lon1},{lat1};{lon2},{lat2}"
        "?overview=full&geometries=geojson"
    )

    risposta = requests.get(
        url,
        headers=HEADERS,
        timeout=25
    )

    risposta.raise_for_status()
    dati = risposta.json()

    if not dati.get("routes"):
        return None

    percorso = dati["routes"][0]

    return {
        "coordinate": percorso["geometry"]["coordinates"],
        "distanza_km": percorso["distance"] / 1000,
        "durata_minuti": percorso["duration"] / 60
    }


# ============================================================
# PUNTI DI INTERESSE OPENSTREETMAP
# ============================================================

@st.cache_data(ttl=86400)
def cerca_attrazioni(lat, lon):

    query = f"""
    [out:json][timeout:20];
    (
      node["tourism"~"attraction|museum|artwork|viewpoint"](around:5000,{lat},{lon});
      way["tourism"~"attraction|museum|artwork|viewpoint"](around:5000,{lat},{lon});
      node["historic"](around:5000,{lat},{lon});
      way["historic"](around:5000,{lat},{lon});
      node["amenity"="place_of_worship"](around:5000,{lat},{lon});
    );
    out center tags 35;
    """

    url = "https://overpass-api.de/api/interpreter"

    risposta = requests.post(
        url,
        data={"data": query},
        headers=HEADERS,
        timeout=30
    )

    risposta.raise_for_status()

    elementi = risposta.json().get("elements", [])
    risultati = []

    for elemento in elementi:

        tags = elemento.get("tags", {})
        nome = tags.get("name")

        if not nome:
            continue

        lat_p = elemento.get("lat")
        lon_p = elemento.get("lon")

        if not lat_p and "center" in elemento:
            lat_p = elemento["center"].get("lat")
            lon_p = elemento["center"].get("lon")

        if lat_p is None or lon_p is None:
            continue

        risultati.append({
            "nome": nome,
            "lat": lat_p,
            "lon": lon_p,
            "tipo": tags.get("tourism")
                    or tags.get("historic")
                    or tags.get("amenity")
                    or "Luogo d'interesse"
        })

    return risultati


# ============================================================
# METEO OPEN-METEO
# ============================================================

@st.cache_data(ttl=1800)
def cerca_meteo(lat, lon):

    url = "https://api.open-meteo.com/v1/forecast"

    parametri = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "forecast_days": 5,
        "timezone": "auto"
    }

    risposta = requests.get(
        url,
        params=parametri,
        timeout=20
    )

    risposta.raise_for_status()
    return risposta.json()


def descrivi_meteo(codice):

    codici = {
        0: "Sereno",
        1: "Prevalentemente sereno",
        2: "Parzialmente nuvoloso",
        3: "Nuvoloso",
        45: "Nebbia",
        48: "Nebbia",
        51: "Pioviggine leggera",
        53: "Pioviggine",
        55: "Pioviggine intensa",
        61: "Pioggia leggera",
        63: "Pioggia",
        65: "Pioggia intensa",
        71: "Neve leggera",
        73: "Neve",
        75: "Neve intensa",
        80: "Rovesci leggeri",
        81: "Rovesci",
        82: "Rovesci intensi",
        95: "Temporale",
        96: "Temporale con grandine",
        99: "Temporale intenso"
    }

    return codici.get(codice, "Condizioni variabili")


# ============================================================
# GLOBO 3D
# ============================================================

def crea_globo(lat, lon, destinazione):

    fig = go.Figure()

    fig.add_trace(go.Scattergeo(
        lat=[lat],
        lon=[lon],
        mode="markers+text",
        text=[destinazione],
        textposition="top center",
        textfont=dict(color="white", size=13),
        marker=dict(
            size=15,
            color="#38eaff",
            line=dict(color="white", width=2)
        ),
        name="Destinazione"
    ))

    fig.update_layout(
        height=570,
        margin=dict(l=0, r=0, t=10, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        geo=dict(
            projection=dict(
                type="orthographic",
                rotation=dict(lon=lon, lat=lat),
                scale=1.15
            ),
            showland=True,
            landcolor="#234b70",
            showocean=True,
            oceancolor="#06152e",
            showlakes=True,
            lakecolor="#0b2949",
            showcountries=True,
            countrycolor="#5488b6",
            showcoastlines=True,
            coastlinecolor="#68c7f5",
            bgcolor="rgba(0,0,0,0)",
            showframe=False
        )
    )

    return fig


# ============================================================
# MAPPA INTERATTIVA
# ============================================================

def crea_mappa(citta, percorso=None, attrazioni=None):

    mappa = folium.Map(
        location=[citta["lat"], citta["lon"]],
        zoom_start=12,
        tiles="CartoDB dark_matter"
    )

    folium.Marker(
        [citta["lat"], citta["lon"]],
        tooltip="Destinazione",
        popup=citta["nome"],
        icon=folium.Icon(
            color="blue",
            icon="globe"
        )
    ).add_to(mappa)

    if percorso:
        punti = [
            [coord[1], coord[0]]
            for coord in percorso["coordinate"]
        ]

        folium.PolyLine(
            punti,
            color="#26dfff",
            weight=5,
            opacity=0.9,
            tooltip="Percorso stradale"
        ).add_to(mappa)

    if attrazioni:

        for luogo in attrazioni:

            folium.CircleMarker(
                location=[luogo["lat"], luogo["lon"]],
                radius=6,
                color="#47eaff",
                fill=True,
                fill_color="#168bff",
                fill_opacity=0.9,
                tooltip=luogo["nome"],
                popup=(
                    f"<b>{html.escape(luogo['nome'])}</b><br>"
                    f"{html.escape(luogo['tipo'])}"
                )
            ).add_to(mappa)

    return mappa


# ============================================================
# INTERFACCIA PRINCIPALE
# ============================================================

st.markdown("""
<div class="brand">
    <div><b>JARVIS</b> ✦ VIAGGI</div>
    <div class="online">● SISTEMA ONLINE</div>
</div>

<div class="hero">
    <div class="hero-content">
        <div class="hero-kicker">GALAXY PREMIUM · VERSIONE 5.1</div>
        <div class="hero-title">ESPLORA IL MONDO<br>CON L'INTELLIGENZA ARTIFICIALE</div>
        <div class="hero-subtitle">
            Il tuo assistente intelligente per progettare viaggi straordinari.
        </div>
        <div class="hero-chip">✦ IL TUO PROSSIMO VIAGGIO INIZIA QUI ✦</div>
    </div>
</div>
""", unsafe_allow_html=True)

pagina = st.radio(
    "Navigazione",
    [
        "🌍 Pianifica viaggio",
        "🗺️ Esplora mappa",
        "📊 Centro di controllo",
        "🤖 Informazioni"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

if "viaggio" not in st.session_state:
    st.session_state.viaggio = None

if "dati_mappa" not in st.session_state:
    st.session_state.dati_mappa = None


# ============================================================
# PIANIFICAZIONE
# ============================================================

if pagina == "🌍 Pianifica viaggio":

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="panel">
        <div class="panel-label">INTELLIGENZA ARTIFICIALE</div>
        <div class="panel-number">ATTIVA</div>
        <div class="panel-description">Motore Groq collegato</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="panel">
        <div class="panel-label">MAPPE INTERATTIVE</div>
        <div class="panel-number">ATTIVE</div>
        <div class="panel-description">OpenStreetMap e percorsi</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="panel">
        <div class="panel-label">SISTEMA JARVIS</div>
        <div class="panel-number">5.1</div>
        <div class="panel-description">Galaxy Premium</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## ✦ CREA IL TUO VIAGGIO")
    st.caption("Configura la tua destinazione e lascia che JARVIS prepari il viaggio.")

    tipi_tour = [
        "Culturale",
        "Religioso",
        "Divertimento",
        "Natura",
        "Gastronomico",
        "Avventura",
        "Relax e mare",
        "Shopping",
        "Sportivo",
        "Viaggio misto"
    ]

    with st.form("modulo_viaggio"):

        st.markdown("### 📍 DESTINAZIONE")

        x, y = st.columns(2)

        with x:
            partenza = st.text_input("Città di partenza", "Bari")

        with y:
            destinazione = st.text_input("Destinazione", "Roma")

        st.divider()
        st.markdown("### 🗓️ DETTAGLI DEL VIAGGIO")

        x, y, z = st.columns(3)

        with x:
            giorni = st.number_input("Giorni", 1, 30, 3)

        with y:
            notti = st.number_input("Notti", 0, 30, 2)

        with z:
            persone = st.number_input("Viaggiatori", 1, 20, 1)

        budget = st.number_input(
            "Budget totale del gruppo (€)",
            min_value=1,
            max_value=100000,
            value=500,
            step=50
        )

        st.divider()
        st.markdown("### ✦ PERSONALIZZA IL VIAGGIO")

        tipo = st.selectbox("Tipo di tour", tipi_tour)

        interessi = st.multiselect(
            "Cosa ti interessa?",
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

        ritmo = st.selectbox(
            "Ritmo del viaggio",
            ["Tranquillo", "Equilibrato", "Intenso"],
            index=1
        )

        richieste = st.text_area(
            "Richieste particolari",
            placeholder="Descrivi le tue preferenze..."
        )

        avvia = st.form_submit_button(
            "🚀 GENERA IL MIO VIAGGIO",
            use_container_width=True
        )

    if avvia:

        if not partenza.strip() or not destinazione.strip():
            st.error("Inserisci entrambe le città.")
            st.stop()

        with st.spinner("JARVIS sta preparando il tuo viaggio..."):

            try:

                prompt_sistema = """
Sei JARVIS Travel, un assistente esperto nella pianificazione di viaggi.

Rispondi esclusivamente con JSON valido.

Tutti i testi devono essere in italiano.

Il budget indicato è il budget totale del gruppo.
I costi devono essere stime realistiche e numeriche.
Non inventare prenotazioni, prezzi verificati o disponibilità in tempo reale.
Rispetta il numero di giorni e notti.

Usa questa struttura:

{
 "titolo": "Titolo del viaggio",
 "panoramica": "Descrizione",
 "punti_forti": "Punti di interesse",
 "trasporto": "Informazioni",
 "alloggio": "Informazioni",
 "itinerario": "Programma dettagliato per ogni giorno",
 "attrazioni": "Luoghi da visitare",
 "ristoranti": "Consigli gastronomici",
 "esperienze": "Esperienze particolari",
 "risparmio": "Consigli per risparmiare",
 "spese": {
   "trasporto": 0,
   "alloggio": 0,
   "pasti": 0,
   "attrazioni": 0,
   "trasporti_locali": 0,
   "extra": 0
 }
}
"""

                prompt_utente = f"""
Partenza: {partenza}
Destinazione: {destinazione}
Giorni: {giorni}
Notti: {notti}
Viaggiatori: {persone}
Budget totale del gruppo: {budget} euro
Tipo di tour: {tipo}
Interessi: {", ".join(interessi)}
Ritmo: {ritmo}
Richieste: {richieste}

Crea un itinerario dettagliato, pratico e realistico.
"""

                risposta = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {"role": "system", "content": prompt_sistema},
                        {"role": "user", "content": prompt_utente}
                    ],
                    temperature=0.4,
                    max_tokens=6000
                )

                testo = risposta.choices[0].message.content or ""
                inizio = testo.find("{")

                if inizio == -1:
                    raise ValueError("La risposta AI non contiene JSON.")

                dati, _ = json.JSONDecoder().raw_decode(testo[inizio:])

                campi = [
                    "titolo", "panoramica", "punti_forti",
                    "trasporto", "alloggio", "itinerario",
                    "attrazioni", "ristoranti", "esperienze",
                    "risparmio", "spese"
                ]

                for campo in campi:
                    if campo not in dati:
                        raise ValueError(f"Campo mancante: {campo}")

                categorie = [
                    "trasporto", "alloggio", "pasti",
                    "attrazioni", "trasporti_locali", "extra"
                ]

                spese = {}

                for categoria in categorie:

                    valore = dati["spese"][categoria]

                    if isinstance(valore, bool) or not isinstance(valore, (int, float)):
                        raise ValueError(f"Spesa non valida: {categoria}")

                    if not math.isfinite(valore) or valore < 0:
                        raise ValueError(f"Spesa non valida: {categoria}")

                    spese[categoria] = float(valore)

                totale = math.fsum(spese.values())

                st.session_state.viaggio = {
                    "dati": dati,
                    "spese": spese,
                    "totale": totale,
                    "budget": float(budget),
                    "persone": int(persone),
                    "giorni": int(giorni),
                    "notti": int(notti),
                    "partenza": partenza,
                    "destinazione": destinazione
                }

                st.session_state.dati_mappa = None

            except Exception as errore:
                st.error(f"Non è stato possibile generare il viaggio: {errore}")

    # RISULTATI
    viaggio = st.session_state.viaggio

    if viaggio:

        dati = viaggio["dati"]
        spese = viaggio["spese"]
        totale = viaggio["totale"]
        budget = viaggio["budget"]
        residuo = budget - totale

        st.divider()
        st.markdown("## 🌌 IL TUO VIAGGIO È PRONTO")

        st.markdown(f"""
        <div class="panel">
            <div class="panel-label">DESTINAZIONE SELEZIONATA</div>
            <div class="panel-number">{html.escape(str(dati["titolo"]))}</div>
            <div class="panel-description">
                {html.escape(viaggio["partenza"])} → {html.escape(viaggio["destinazione"])}
            </div>
        </div>
        """, unsafe_allow_html=True)

        x, y, z = st.columns(3)

        x.metric("Budget totale", f"{budget:.2f} €")
        y.metric("Costo stimato", f"{totale:.2f} €")
        z.metric("Costo per persona", f"{totale / viaggio['persone']:.2f} €")

        tab1, tab2, tab3, tab4 = st.tabs([
            "🌍 Panoramica",
            "🗓️ Itinerario",
            "✨ Esperienze",
            "💰 Budget"
        ])

        with tab1:

            st.markdown("### La tua esperienza")
            st.write(dati["panoramica"])

            st.markdown("### ⭐ Punti forti")
            st.info(dati["punti_forti"])

            x, y = st.columns(2)

            with x:
                st.markdown("#### 🚌 Trasporto")
                st.write(dati["trasporto"])

            with y:
                st.markdown("#### 🏨 Alloggio")
                st.write(dati["alloggio"])

        with tab2:
            st.markdown("### 📅 Programma giorno per giorno")
            st.markdown(dati["itinerario"])

        with tab3:

            st.markdown("### 🏛️ Attrazioni")
            st.markdown(dati["attrazioni"])

            st.markdown("### 🍽️ Ristoranti e gastronomia")
            st.markdown(dati["ristoranti"])

            st.markdown("### 🎉 Esperienze")
            st.markdown(dati["esperienze"])

        with tab4:

            nomi = {
                "trasporto": "Trasporto",
                "alloggio": "Alloggio",
                "pasti": "Pasti",
                "attrazioni": "Attrazioni",
                "trasporti_locali": "Trasporti locali",
                "extra": "Extra"
            }

            st.markdown("### 📊 Analisi delle spese")

            for categoria, nome in nomi.items():
                st.write(f"**{nome}: {spese[categoria]:.2f} €**")

            st.progress(min(totale / budget, 1.0))
            st.metric("Budget residuo", f"{residuo:.2f} €")

            if residuo >= 0:
                st.success(f"Budget rispettato. Restano {residuo:.2f} €.")
            else:
                st.error(f"Budget superato di {abs(residuo):.2f} €.")

            st.markdown("### 💡 Consigli per risparmiare")
            st.markdown(dati["risparmio"])

        st.caption(
            "I prezzi sono stime generate dall'intelligenza artificiale, "
            "non preventivi verificati."
        )


# ============================================================
# ESPLORA MAPPA
# ============================================================

elif pagina == "🗺️ Esplora mappa":

    st.markdown("## 🗺️ ESPLORA LA DESTINAZIONE")
    st.caption("Scopri luoghi, percorsi e condizioni meteo.")

    viaggio = st.session_state.viaggio

    if viaggio:
        citta_predefinita = viaggio["destinazione"]
    else:
        citta_predefinita = "Roma"

    citta = st.text_input(
        "Quale città vuoi esplorare?",
        citta_predefinita
    )

    if st.button("🔎 CERCA DESTINAZIONE", use_container_width=True):

        with st.spinner("Ricerca della città e dei luoghi..."):

            try:

                luogo = cerca_citta(citta)

                if not luogo:
                    st.error("Città non trovata. Prova a specificare anche lo Stato.")
                    st.session_state.dati_mappa = None

                else:

                    attrazioni = cerca_attrazioni(
                        luogo["lat"],
                        luogo["lon"]
                    )

                    meteo = cerca_meteo(
                        luogo["lat"],
                        luogo["lon"]
                    )

                    st.session_state.dati_mappa = {
                        "citta": luogo,
                        "attrazioni": attrazioni,
                        "meteo": meteo
                    }

            except Exception as errore:
                st.error(f"Errore durante la ricerca: {errore}")

    dati_mappa = st.session_state.dati_mappa

    if dati_mappa:

        luogo = dati_mappa["citta"]
        attrazioni = dati_mappa["attrazioni"]
        meteo = dati_mappa["meteo"]

        st.markdown(f"### 📍 {luogo['nome']}")

        corrente = meteo["current"]

        a, b, c, d = st.columns(4)

        a.metric("Temperatura", f"{corrente['temperature_2m']} °C")
        b.metric("Percepita", f"{corrente['apparent_temperature']} °C")
        c.metric("Umidità", f"{corrente['relative_humidity_2m']}%")
        d.metric("Vento", f"{corrente['wind_speed_10m']} km/h")

        st.info(
            "Condizioni attuali: " +
            descrivi_meteo(corrente["weather_code"])
        )

        st.markdown("### 🌍 Globo terrestre 3D")

        figura = crea_globo(
            luogo["lat"],
            luogo["lon"],
            citta
        )

        st.plotly_chart(
            figura,
            use_container_width=True,
            config={"displaylogo": False}
        )

        st.markdown("### 🗺️ Mappa interattiva")

        mappa = crea_mappa(
            luogo,
            attrazioni=attrazioni
        )

        st_folium(
            mappa,
            width=None,
            height=570,
            key="mappa_destinazione"
        )

        st.markdown("### 📍 Luoghi da visitare")

        if attrazioni:

            for i in range(0, len(attrazioni), 2):

                x, y = st.columns(2)

                with x:
                    elemento = attrazioni[i]
                    st.markdown(f"""
                    <div class="panel">
                    <div class="panel-label">LUOGO DI INTERESSE</div>
                    <b>{html.escape(elemento["nome"])}</b><br>
                    <span class="panel-description">
                    {html.escape(elemento["tipo"])}
                    </span>
                    </div>
                    """, unsafe_allow_html=True)

                if i + 1 < len(attrazioni):
                    with y:
                        elemento = attrazioni[i + 1]
                        st.markdown(f"""
                        <div class="panel">
                        <div class="panel-label">LUOGO DI INTERESSE</div>
                        <b>{html.escape(elemento["nome"])}</b><br>
                        <span class="panel-description">
                        {html.escape(elemento["tipo"])}
                        </span>
                        </div>
                        """, unsafe_allow_html=True)

        else:
            st.warning("Non sono stati trovati punti di interesse.")

        st.markdown("### ☀️ Previsioni meteo")

        giornaliero = meteo["daily"]

        for i, giorno in enumerate(giornaliero["time"]):

            st.write(
                f"**{giorno}:** "
                f"{descrivi_meteo(giornaliero['weather_code'][i])} · "
                f"Min {giornaliero['temperature_2m_min'][i]} °C · "
                f"Max {giornaliero['temperature_2m_max'][i]} °C · "
                f"Probabilità precipitazioni "
                f"{giornaliero['precipitation_probability_max'][i]}%"
            )


# ============================================================
# CENTRO DI CONTROLLO
# ============================================================

elif pagina == "📊 Centro di controllo":

    st.markdown("## 📊 CENTRO DI CONTROLLO")

    viaggio = st.session_state.viaggio

    if viaggio:

        x, y, z = st.columns(3)

        x.metric("Costo viaggio", f'{viaggio["totale"]:.2f} €')
        y.metric("Viaggiatori", viaggio["persone"])
        z.metric("Durata", f'{viaggio["giorni"]} giorni')

        categorie = {
            "Trasporto": viaggio["spese"]["trasporto"],
            "Alloggio": viaggio["spese"]["alloggio"],
            "Pasti": viaggio["spese"]["pasti"],
            "Attrazioni": viaggio["spese"]["attrazioni"],
            "Trasporti locali": viaggio["spese"]["trasporti_locali"],
            "Extra": viaggio["spese"]["extra"]
        }

        grafico = go.Figure(
            data=[
                go.Pie(
                    labels=list(categorie.keys()),
                    values=list(categorie.values()),
                    hole=.65,
                    textinfo="label+percent"
                )
            ]
        )

        grafico.update_layout(
            height=450,
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            legend=dict(font=dict(color="white"))
        )

        st.plotly_chart(grafico, use_container_width=True)

    else:
        st.info("Genera prima un viaggio per visualizzare la dashboard.")


# ============================================================
# INFORMAZIONI
# ============================================================

elif pagina == "🤖 Informazioni":

    st.markdown("## 🤖 JARVIS TRAVEL 5.1")

    st.markdown("""
    <div class="panel">
        <div class="panel-label">GALAXY PREMIUM</div>
        <div class="panel-number">IL FUTURO DEI VIAGGI</div>
        <p>Un assistente intelligente per progettare viaggi personalizzati.</p>
        <br>
        <b>Funzionalità disponibili</b>
        <p>🌍 Globo terrestre interattivo</p>
        <p>🗺️ Mappe e punti di interesse</p>
        <p>🚗 Percorsi stradali tramite OSRM</p>
        <p>☀️ Meteo tramite Open-Meteo</p>
        <p>🤖 Itinerari generati da Groq</p>
        <p>💰 Controllo del budget</p>
        <br>
        <b>Tecnologie</b>
        <p>Python · Streamlit · Groq · Plotly · OpenStreetMap</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "I dati cartografici e meteo dipendono dalla disponibilità "
        "dei servizi esterni. Le mappe non sono uno strumento "
        "di navigazione certificato."
    )


# ============================================================
# PIEDE PAGINA
# ============================================================

st.markdown("""
<div class="footer">
    JARVIS TRAVEL 5.1 · GALAXY PREMIUM<br>
    IL TUO MONDO. IL TUO VIAGGIO. LA TUA INTELLIGENZA ARTIFICIALE.
</div>
""", unsafe_allow_html=True)
