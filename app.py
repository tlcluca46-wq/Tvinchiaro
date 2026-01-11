import streamlit as st

# Configurazione Pagina per Smart TV
st.set_page_config(
    page_title="Telecomando Italia Web",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS Personalizzato per rendere i loghi cliccabili e belli
st.markdown("""
    <style>
    .channel-card {
        text-align: center;
        padding: 10px;
        border-radius: 10px;
        background-color: #f0f2f6;
        transition: transform 0.2s;
        cursor: pointer;
        margin-bottom: 20px;
    }
    .channel-card:hover {
        transform: scale(1.05);
        background-color: #e0e2e6;
    }
    img {
        max-width: 100%;
        height: auto;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📺 Web TV Italia")
st.write("Seleziona un logo per aprire la diretta ufficiale")

# Database Canali (Esempio dei primi principali, puoi estendere fino a 50)
# Per i loghi, ho usato placeholder generici. 
# Suggerimento: Sostituisci gli URL 'logo' con link diretti a immagini .png
canali = [
    {"n": 1, "nome": "Rai 1", "url": "https://www.raiplay.it/dirette/rai1", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Rai_1_logo_%282016%29.svg/200px-Rai_1_logo_%282016%29.svg.png"},
    {"n": 2, "nome": "Rai 2", "url": "https://www.raiplay.it/dirette/rai2", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/Rai_2_logo_%282016%29.svg/200px-Rai_2_logo_%282016%29.svg.png"},
    {"n": 3, "nome": "Rai 3", "url": "https://www.raiplay.it/dirette/rai3", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/82/Rai_3_logo_%282016%29.svg/200px-Rai_3_logo_%282016%29.svg.png"},
    {"n": 4, "nome": "Rete 4", "url": "https://www.mediaset.it/rete4/", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Rete_4_logo_%282018%29.svg/200px-Rete_4_logo_%282018%29.svg.png"},
    {"n": 5, "nome": "Canale 5", "url": "https://www.mediaset.it/canale5/", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Canale_5_logo_%282018%29.svg/200px-Canale_5_logo_%282018%29.svg.png"},
    {"n": 6, "nome": "Italia 1", "url": "https://www.mediaset.it/italia1/", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Italia_1_logo_%282018%29.svg/200px-Italia_1_logo_%282018%29.svg.png"},
    {"n": 7, "nome": "La7", "url": "https://www.la7.it/dirette-tv", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/La7_logo_%282011%29.svg/200px-La7_logo_%282011%29.svg.png"},
    {"n": 8, "nome": "TV8", "url": "https://tv8.it/streaming", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/TV8_logo_%282016%29.svg/200px-TV8_logo_%282016%29.svg.png"},
    {"n": 9, "nome": "NOVE", "url": "https://www.discoveryplus.com/it/channel/nove", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/Nove_logo_%282022%29.svg/200px-Nove_logo_%282022%29.svg.png"},
    {"n": 20, "nome": "20 Mediaset", "url": "https://www.mediaset.it/venti/", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/20_Mediaset_logo.svg/200px-20_Mediaset_logo.svg.png"},
    {"n": 21, "nome": "Rai 4", "url": "https://www.raiplay.it/dirette/rai4", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Rai_4_logo_%282016%29.svg/200px-Rai_4_logo_%282016%29.svg.png"},
    {"n": 24, "nome": "Rai Movie", "url": "https://www.raiplay.it/dirette/raimovie", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/34/Rai_Movie_logo_%282016%29.svg/200px-Rai_Movie_logo_%282016%29.svg.png"},
    {"n": 26, "nome": "Cielo", "url": "https://www.cielotv.it/streaming.html", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Cielo_logo_%282022%29.svg/200px-Cielo_logo_%282022%29.svg.png"},
    {"n": 48, "nome": "Rai News 24", "url": "https://www.raiplay.it/dirette/rainews24", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a2/Rai_News_24_logo_%282017%29.svg/200px-Rai_News_24_logo_%282017%29.svg.png"},
    {"n": 50, "nome": "Sky TG24", "url": "https://video.sky.it/diretta/skytg24", "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6b/Sky_TG24_logo.svg/200px-Sky_TG24_logo.svg.png"},
]

# Rendering della griglia (5 colonne per riga)
cols = st.columns(5)
for i, canale in enumerate(canali):
    with cols[i % 5]:
        # Contenitore per il logo
        st.markdown(f"**CH {canale['n']}**")
        if st.button(canale['nome'], key=f"btn_{canale['n']}", use_container_width=True):
             js = f"window.open('{canale['url']}')"
             st.components.v1.html(f"<script>{js}</script>", height=0)
        st.image(canale['logo'], use_container_width=True)
        st.write("---")
