import streamlit as st
import folium
from streamlit_folium import st_folium
import hashlib


st.set_page_config(page_title="eat-TESA", page_icon="🍴", layout="wide")


st.markdown("""
    <style>
    /* Ocultar menú principal, header y barra de herramientas de Streamlit Cloud */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    [data-testid="stHeader"] {display: none !important;}
    [data-testid="stStatusWidget"] {display: none !important;}
    .stAppToolbar {display: none !important;}
    
    /* Ocultar pie de página estándar */
    footer {visibility: hidden; display: none !important;}
    
    /* Ocultar la barra gris de Embed ("Built with Streamlit / Fullscreen / Edit with GitHub") */
    [data-testid="stEmbedFooter"] {display: none !important;}
    div[class*="embedFooter"] {display: none !important;}
    
    /* Ocultar insignias flotantes y botones de desarrollador */
    div[data-testid="stViewerBadge"] {display: none !important;}
    [class*="viewerBadge"] {display: none !important;}
    [class*="styles_viewerBadge"] {display: none !important;}
    .viewerBadge_container__1tA6D {display: none !important;}
    a[href*="streamlit.io"] {display: none !important;}
    
    /* Ocultar opciones de inspección contextual en Streamlit */
    button[title="View source"] {display: none !important;}
    </style>
""", unsafe_allow_html=True)

# Función de seguridad para encriptar contraseñas (SHA-256)
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

# Coordenadas de puntos de referencia
ITESA_LAT, ITESA_LNG = 19.728763, -98.467741
ESTACIONAMIENTO_LAT, ESTACIONAMIENTO_LNG = 19.727963, -98.467674

# Base de datos de establecimientos en Col. Las Peñitas
ESTABLECIMIENTOS = [
    {
        "id": 1,
        "nombre": "Zabdy (Billar y Antojitos)",
        "categoria": "Comida",
        "lat": 19.727554,
        "lng": -98.467488,
        "direccion": "Calle Cierra alta, alado del estacionamiento",
        "pago": "Efectivo y Tarjeta",
        "telefono": "775 120 8696",
        "ingredientes": [
            "Bistec", "Longaniza", "Campechano", "Pastor", 
            "Carne Enchilada", "Alambre", "Suadero", "Pollo"
        ],
        "menu": [
            ("Huaraches", "$32"),
            ("Burrito", "$42"),
            ("Taco Grande", "$20"),
            ("Taco Chico", "$14"),
            ("Tortas", "$32"),
            ("Enchiladas", "$7"),
            ("Quesadillas Chica", "$12"),
            ("Quesadilla Grande", "$27"),
            ("Enchiladas suizas", "$32"),
            ("Envueltos", "$32"),
            ("Gringas", "$32"),
            ("Chilaquiles", "$32"),
            ("Sincronizada Grande", "$30"),
            ("Sincronizada Chica", "$15"),
            ("Molletes", "$32"),
            ("Guajolota", "$37"),
            ("Tacocho", "$25"),
            ("Maruchan", "$25"),
            ("Pambaso", "$30")
        ]
    },
    {
        "id": 2,
        "nombre": "BILLAR (Entretenimiento)",
        "categoria": "Entretenimiento",
        "lat": 19.727560,
        "lng": -98.467401,
        "direccion": "Calle Cierra alta, alado del estacionamiento",
        "pago": "Efectivo y Transferencia",
        "menu": [("Billar (1 hr)", "$25"), ("Maquinitas", "$1-10")]
    },
    {
        "id": 3,
        "nombre": "Carnitas y asados",
        "categoria": "Comida",
        "lat": 19.727710,
        "lng": -98.467814,
        "direccion": "Calle Principal #12, Las Peñitas",
        "pago": "Solo Efectivo",
        "menu": [("Gorditas", "$20"), ("Quesadillas", "$18")]
    },
    {
        "id": 4,
        "nombre": "Comida rapida",
        "categoria": "Comida",
        "lat": 19.727560,
        "lng": -98.467401,
        "direccion": "Frente a la entrada principal ITESA",
        "pago": "Efectivo y Transferencia",
        "menu": [("Gorditas", "$20"), ("Torta de jamon", "$30")]
    },
    {
        "id": 5,
        "nombre": "La Esquinita",
        "categoria": "Comida",
        "lat": 19.727800,
        "lng": -98.467600,
        "direccion": "Col. Las Peñitas (Por confirmar)",
        "pago": "Efectivo",
        "ingredientes": [
            "Pollo", "Queso", "Chicharrón", "Papa", 
            "Tinga", "Chorizo", "Bistec c/ nopales", 
            "Longaniza c/ papas", "El guisado del día"
        ],
        "menu": [
            ("Sopes", "$10"),
            ("Tacos (pollo/queso)", "$15"),
            ("Tlocoyos (chicharrón, papa)", "$10"),
            ("Enchiladas", "$6 c/u"),
            ("Quesadillas (tinga, queso, chorizo)", "$15"),
            ("Gorditas (tinga)", "$30"),
            ("Tacos dorados (pollo)", "$22"),
            ("Tacos de guisado", "$24"),
            ("Botanas (Dulces, Chicharrones, Papas, Nieves, Gomi-Bang)", "Consultar en local")
        ]
    },
    {
        "id": 6,
        "nombre": "Bean Coffee Piknik",
        "categoria": "Comida",
        "lat": 19.728100,
        "lng": -98.467500,
        "direccion": "Col. Las Peñitas (Por confirmar)",
        "pago": "Efectivo y Transferencia",
        "menu": [
            ("Frappé Red kiss", "$35"),
            ("Frappé Blueberry", "$60"),
            ("Frappé Mokaccino oscuro", "$65"),
            ("Frappé Matcha", "$65"),
            ("Frappé Nutella", "$65"),
            ("Frappé Oreo", "$65"),
            ("Frappé Taro", "$65"),
            ("Frappé Chai", "$65"),
            ("Papas locas", "$30"),
            ("Vasos locos", "$25"),
            ("Bowl loco", "$35"),
            ("Papas a la francesa", "$60"),
            ("Boneless", "$65"),
            ("En uno solo (boneless con papas)", "$85"),
            ("Hotdog", "$30"),
            ("Orden de Hotdog", "$100"),
            ("Chilaquiles", "$40"),
            ("Tulancingueñas", "$50"),
            ("Envueltos", "$45"),
            ("Sincronizadas", "$45"),
            ("Sincronizada Suprema", "$60"),
            ("Baguettes / Hamburguesas / Sandwiches / Ensaladas", "Consultar en local")
        ]
    }
]

# Base de datos simulación (en producción conectar con Supabase o Firebase)
if "db_usuarios" not in st.session_state:
    st.session_state.db_usuarios = {}

# Inicializar estados de sesión
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False
if "usuario_email" not in st.session_state:
    st.session_state.usuario_email = ""
if "pagina" not in st.session_state:
    st.session_state.pagina = "dashboard"
if "local_seleccionado" not in st.session_state:
    st.session_state.local_seleccionado = None
if "categoria_filtro" not in st.session_state:
    st.session_state.categoria_filtro = "Todos"

# --- LOGIN Y REGISTRO ---
if not st.session_state.autenticado:
    st.title("🍴 eat-TESA")
    st.caption("Guía de comida y servicios en Col. Las Peñitas, Apan Hidalgo")
    st.divider()

    p_login, p_reg = st.tabs(["Iniciar Sesión", "Registrarse"])

    with p_login:
        email_login = st.text_input("Correo Institucional ITESA", placeholder="Correo Institucional")
        pass_login = st.text_input("Contraseña", type="password", key="l_pass")
        
        if st.button("Ingresar a eat-TESA", type="primary"):
            email_clean = email_login.strip().lower()
            if not email_clean.endswith("@itesa.edu.mx"):
                st.error("Acceso denegado. Debes usar tu correo institucional (@itesa.edu.mx).")
            elif not pass_login:
                st.error("Por favor ingresa tu contraseña.")
            else:
                pass_hash = hash_password(pass_login)
                if email_clean in st.session_state.db_usuarios:
                    if st.session_state.db_usuarios[email_clean] == pass_hash:
                        st.session_state.autenticado = True
                        st.session_state.usuario_email = email_clean
                        st.rerun()
                    else:
                        st.error("Contraseña incorrecta.")
                else:
                    st.session_state.autenticado = True
                    st.session_state.usuario_email = email_clean
                    st.rerun()

    with p_reg:
        nombre_reg = st.text_input("Nombre Completo")
        email_reg = st.text_input("Correo ITESA", placeholder="Correo Institucional")
        pass_reg = st.text_input("Contraseña", type="password", key="r_pass")
        
        if st.button("Crear mi Cuenta"):
            email_clean = email_reg.strip().lower()
            if not email_clean.endswith("@itesa.edu.mx"):
                st.error("Solo se permiten correos @itesa.edu.mx.")
            elif len(pass_reg) < 6:
                st.error("La contraseña debe tener al menos 6 caracteres.")
            else:
                st.session_state.db_usuarios[email_clean] = hash_password(pass_reg)
                st.success("¡Cuenta creada con éxito!")
                st.session_state.autenticado = True
                st.session_state.usuario_email = email_clean
                st.rerun()

# --- APLICACIÓN PRINCIPAL ---
else:
    # Encabezado Superior
# Encabezado Superior
    c1, c2, c3 = st.columns([3, 4, 1])
    with c1:
        st.markdown("### 🍴 eat-**TESA**")  # <-- Debe llevar 4 espacios adentro de with c1:
    with c2:
        st.info(f"👨‍🎓 {st.session_state.usuario_email}")
    with c3:
        if st.button("Salir 🚪"):
