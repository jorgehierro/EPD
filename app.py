import streamlit as st
import base64
from PIL import Image
import os

st.set_page_config(
    page_title="Colegio Nova - Educación de Excelencia",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for aesthetics
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #1E3A8A, #3B82F6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0px;
        padding-bottom: 10px;
    }
    .sub-title {
        font-size: 1.5rem;
        color: #4B5563;
        text-align: center;
        margin-top: 0px;
        margin-bottom: 40px;
    }
    .hero-container {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        margin-bottom: 40px;
    }
    .card {
        background-color: #f9fafb;
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        margin-bottom: 20px;
        border-top: 4px solid #3B82F6;
        height: 100%;
    }
    .card h3 {
        color: #1E3A8A;
        margin-top: 0;
    }
    .highlight-text {
        font-size: 1.1rem;
        line-height: 1.6;
        color: #374151;
    }
    .metric-box {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #EFF6FF, #DBEAFE);
        border-radius: 12px;
        border: 1px solid #BFDBFE;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        transition: transform 0.2s;
    }
    .metric-box:hover {
        transform: scale(1.02);
    }
    .metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1D4ED8;
    }
    .metric-label {
        font-size: 0.95rem;
        font-weight: 600;
        color: #3B82F6;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    /* Streamlit Tabs Styling Upgrade */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: #f1f5f9;
        padding: 10px;
        border-radius: 50px;
        display: flex;
        justify-content: space-evenly;
        border: none;
        box-shadow: inset 0 2px 4px 0 rgba(0,0,0,0.05);
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 1.1rem;
        font-weight: 600;
        padding: 12px 24px;
        border-radius: 40px;
        color: #475569;
        background-color: transparent;
        transition: all 0.3s ease;
        margin: 0;
        border: none;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #e2e8f0;
        color: #0f172a;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #2563eb !important;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -2px rgba(0,0,0,0.1) !important;
    }
    .stTabs [data-baseweb="tab-border"] {
        display: none;
    }
    .stTabs [data-baseweb="tab-highlight"] {
        display: none;
    }
    
    /* Make images look premium */
    div[data-testid="stImage"] > img {
        border-radius: 16px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    /* Custom Expander (Accordion) Styling */
    [data-testid="stExpander"] {
        background-color: #ffffff;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        border-left: 5px solid #3B82F6;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
        margin-bottom: 20px !important;
        transition: all 0.3s ease;
    }
    [data-testid="stExpander"]:hover {
        box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1);
        transform: translateY(-2px);
    }
    [data-testid="stExpander"] summary {
        padding: 5px 10px;
    }
    [data-testid="stExpander"] summary p, [data-testid="stExpander"] summary span {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1E3A8A !important;
        margin: 0;
    }
    [data-testid="stExpanderDetails"] * {
        color: #4B5563 !important;
        font-size: 1.05rem;
        line-height: 1.6;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">Colegio Nova International</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Forjando los líderes del mañana a través de la excelencia hoy.</p>', unsafe_allow_html=True)

# Tabs
tab_inicio, tab_pilares, tab_resultados, tab_instalaciones, tab_comunidad = st.tabs([
    "🏛️ Inicio", 
    "💡 Pilares Educativos", 
    "🌍 Acreditaciones y Resultados", 
    "🏊 Instalaciones",
    "🤝 Comunidad y Bienestar"
])

# Paths for images
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img_hero = os.path.join(BASE_DIR, "fotos", "school_hero.png")
img_students = os.path.join(BASE_DIR, "fotos", "students.png")
img_academic = os.path.join(BASE_DIR, "fotos", "academic.png")
img_pool = os.path.join(BASE_DIR, "fotos", "pool.png")
img_sports = os.path.join(BASE_DIR, "fotos", "sports.png")
img_labs = os.path.join(BASE_DIR, "fotos", "labs.png")

with tab_inicio:
    # PRIORITY 1: Excelencia en el Aprendizaje y la Enseñanza
    try:
        if os.path.exists(img_hero):
            _, col_hero, _ = st.columns([1, 4, 1])
            with col_hero:
                st.image(img_hero, use_container_width=True)
    except Exception as e:
        pass

    st.markdown("""
        <div style="text-align: center; max-width: 1000px; margin: 0 auto 50px auto;">
            <p style="color: #3B82F6; font-weight: 800; font-size: 1.2rem; margin-bottom: 5px; text-transform: uppercase;">Compromiso de Calidad #1</p>
            <h2 style="color: #1E3A8A; font-weight: 800; font-size: 2.2rem; margin-top: 0;">Excelencia en el Aprendizaje y la Enseñanza</h2>
            <p class="highlight-text" style="font-size: 1.25rem;">
                Nuestra prioridad absoluta es proporcionar una educación de alta calidad a través de experiencias educativas diversas y excelentes. 
                Nuestro enfoque pedagógico está diseñado para extraer el máximo potencial de cada alumno, preparándolos no solo para 
                la universidad, sino para una vida de éxito y propósito.
            </p>
        </div>
    """, unsafe_allow_html=True)

    kpi1, kpi2, kpi3 = st.columns(3)
    with kpi1:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">100%</div>
                <div class="metric-label">Aprobados EvAU e IB</div>
            </div>
        """, unsafe_allow_html=True)
    with kpi2:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">Top 1%</div>
                <div class="metric-label">Colegios del País</div>
            </div>
        """, unsafe_allow_html=True)
    with kpi3:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">50+</div>
                <div class="metric-label">Nacionalidades</div>
            </div>
        """, unsafe_allow_html=True)
        
    kpi4, kpi5, kpi6 = st.columns(3)
    with kpi4:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">15:1</div>
                <div class="metric-label">Ratio Alumnos / Profesor</div>
            </div>
        """, unsafe_allow_html=True)
    with kpi5:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">100%</div>
                <div class="metric-label">Profesores Certificados</div>
            </div>
        """, unsafe_allow_html=True)
    with kpi6:
        st.markdown("""
            <div class="metric-box">
                <div class="metric-value">4</div>
                <div class="metric-label">Idiomas Oficiales</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

with tab_pilares:
    st.header("Nuestro Modelo Educativo")
    st.markdown("<p class='highlight-text'>Descubre los compromisos de calidad que sostienen nuestra institución.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("3. Desarrollo Profesional Docente", expanded=False):
            st.markdown("""
                **Invertimos significativamente en la formación continua de nuestros profesores para asegurar que dominen las metodologías más vanguardistas.**
                
                *   Capacitaciones docentes mensuales certificadas.
                *   Evaluación y feedback 360 corporativo.
            """)
        
        with st.expander("6. Innovación y Transformación Constante", expanded=False):
            st.markdown("""
                **Utilizamos marcos educativos innovadores (como Microsoft Showcase Schools) y revisamos anualmente nuestros procesos para estar a la vanguardia educativa.**
                
                *   Aulas interactivas e Inteligencia Artificial.
                *   Auditorías curriculares anuales de calidad.
            """)

    with col2:
        with st.expander("4. Autonomía del Alumno (Student Agency)", expanded=False):
            st.markdown("""
                **Fomentamos la autodirección y la autonomía, permitiendo que el estudiante sea el verdadero protagonista de su aprendizaje.**
                
                *   Diseño libre del plan de estudios optativo.
                *   Liderazgo real en el consejo estudiantil.
            """)
        
        with st.expander("7. Ética y Práctica Profesional", expanded=False):
            st.markdown("""
                **La integridad y la práctica ética son pilares fundamentales que rigen el funcionamiento de toda nuestra comunidad escolar.**
                
                *   Código de Honor estudiantil insobornable.
                *   Servicio comunitario como materia clave.
            """)
        
    st.markdown("<br>", unsafe_allow_html=True)
    try:
        if os.path.exists(img_students):
            _, col_stud, _ = st.columns([1, 4, 1])
            with col_stud:
                st.image(img_students, use_container_width=True, caption="Estudiantes colaborando en nuestras aulas de última generación.")
    except:
        pass

with tab_resultados:
    st.header("Acreditaciones y Resultados de Talla Mundial")
    
    try:
        if os.path.exists(img_academic):
            _, col_acad, _ = st.columns([1, 4, 1])
            with col_acad:
                st.image(img_academic, use_container_width=True)
    except:
        pass
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        with st.expander("2. Acreditación Internacional Global", expanded=False):
            st.markdown("""
                **Contamos con el respaldo de organizaciones líderes como el Bachillerato Internacional (IB) y la acreditación CIE-NEASC, permitiendo obtener titulaciones como el US High School Diploma.**
                
                *   Intercambios directos a universidades Ivy League.
            """)
        
    with col2:
        with st.expander("5. Resultados Académicos Sobresalientes", expanded=False):
            st.markdown("""
                **Mantenemos un historial sólido de éxito en pruebas nacionales (EvAU, ESO) e internacionales (Programa del Diploma IB), abriendo las puertas a las mejores universidades del mundo.**
                
                *   Alumnos becados recurrentemente por excelencia universitaria.
            """)
        
    with col3:
        with st.expander("8. Liderazgo y Gobernanza Sólida", expanded=False):
            st.markdown("""
                **Aseguramos bases estructurales y organizativas firmes para que todos los procesos educativos funcionen de manera efectiva.**
                
                *   Garantía de Auditorías Externas y transparencia.
            """)


with tab_instalaciones:
    st.header("Instalaciones de Vanguardia")
    st.markdown("<p class='highlight-text'>Un campus diseñado al milímetro para potenciar el talento deportivo, científico y artístico de nuestros alumnos.</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    with c1:
        try:
            if os.path.exists(img_pool):
                st.image(img_pool, use_container_width=True)
        except:
            pass
        st.markdown("""
<div style="background: white; padding: 20px; border-radius: 10px; border-top: 4px solid #06b6d4; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); margin-top: -10px;">
<h3 style="color: #0891b2; margin-top: 0; font-size: 1.4rem;">Piscina Climatizada</h3>
<p style="color: #475569; font-size: 0.95rem;">Nuestra piscina olímpica interior permite a los alumnos disfrutar de deportes acuáticos durante todo el año bajo la supervisión de técnicos y monitores de élite.</p>
</div>
        """, unsafe_allow_html=True)

    with c2:
        try:
            if os.path.exists(img_sports):
                st.image(img_sports, use_container_width=True)
        except:
            pass
        st.markdown("""
<div style="background: white; padding: 20px; border-radius: 10px; border-top: 4px solid #f59e0b; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); margin-top: -10px;">
<h3 style="color: #d97706; margin-top: 0; font-size: 1.4rem;">Pistas Deportivas</h3>
<p style="color: #475569; font-size: 0.95rem;">Múltiples canchas de baloncesto, pistas de tenis y campos de fútbol rodeados de naturaleza verde para fomentar el trabajo en equipo y la superación diaria.</p>
</div>
        """, unsafe_allow_html=True)

    with c3:
        try:
            if os.path.exists(img_labs):
                st.image(img_labs, use_container_width=True)
        except:
            pass
        st.markdown("""
<div style="background: white; padding: 20px; border-radius: 10px; border-top: 4px solid #8b5cf6; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); margin-top: -10px;">
<h3 style="color: #7c3aed; margin-top: 0; font-size: 1.4rem;">Laboratorios I+D+i</h3>
<p style="color: #475569; font-size: 0.95rem;">Ciencia en estado puro. Espacios dotados de herramientas y máquinas de nivel universitario para despertar la curiosidad investigadora desde edades tempranas.</p>
</div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)


with tab_comunidad:
    st.header("Un Entorno Pensado Para Crecer")
    st.markdown("<p class='highlight-text'>Nuestra institución es más que un colegio; es un ecosistema integrador y seguro.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("9. Entorno de Bienestar y Seguridad", expanded=False):
            st.markdown("""
                **Garantizamos los máximos estándares en salud, seguridad y protección, junto con instalaciones y recursos de primera clase.**
                
                *   Laboratorios y tecnología de última generación.
                *   Instalaciones deportivas de nivel pre-olímpico y seguridad física 24/7.
                *   Departamento de orientación psicológica activo y cercano.
            """)
        
    with col2:
        with st.expander("10. Participación de la Comunidad Educativa", expanded=False):
            st.markdown("""
                **Integramos activamente a las familias y organizaciones externas para enriquecer el ecosistema de aprendizaje.**
                
                *   Escuela de Padres y Masterclasses familiares.
                *   Alianzas empresariales para prácticas y mentorías.
            """)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.success("✨ Únete a la familia Nova y dale a tus hijos el futuro que merecen.")

# --- SECCIÓN "TE ESCUCHAMOS" ---
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<div style="text-align: center; margin-bottom: 20px;">
<span style="font-size: 3rem;">👂</span>
<h2 style="font-size: 2.2rem; color: #1E3A8A; font-weight: 800; margin-top: 10px;">Y tú, ¿qué valoras en un centro? ¡Te escuchamos!</h2>
<p style="font-size: 1.15rem; color: #4B5563; max-width: 700px; margin: 0 auto;">La educación es un proyecto compartido. Nos encantaría saber de primera mano qué es lo más importante para ti a la hora de elegir el colegio para tus hijos.</p>
</div>
""", unsafe_allow_html=True)

_, col_feedback, _ = st.columns([1, 4, 1])
with col_feedback:
    with st.form("feedback_form", clear_on_submit=True):
        st.text_area("Cuéntanos tus prioridades, inquietudes o sugerencias aquí...", height=120)
        submit_feedback = st.form_submit_button("Enviar mi opinión 💬", use_container_width=True)
        if submit_feedback:
            st.success("¡Muchas gracias por compartirlo con nosotros! Valoramos enormemente tu opinión y la tendremos muy en cuenta.")


# --- FOOTER / CONTACT SECTION (OUTSIDE TABS) ---
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<div style="text-align: center; margin-bottom: 40px;">
<h2 style="font-size: 2.5rem; color: #1E3A8A; font-weight: 800;">¿Listo para dar el siguiente paso?</h2>
<p style="font-size: 1.2rem; color: #4B5563;">Descubre en persona por qué somos el referente en educación internacional.</p>
</div>
""", unsafe_allow_html=True)

col_contact, col_form = st.columns([1.1, 1], gap="large")

with col_contact:
    st.markdown("""
<div style="background-color: #f8fafc; padding: 40px; border-radius: 15px; border-left: 6px solid #3B82F6; box-shadow: 0 10px 25px rgba(0,0,0,0.05); height: 100%;">
<h3 style="color: #1E3A8A; margin-top: 0; font-size: 1.8rem;">Atención a Familias</h3>
<p style="font-size: 1.1rem; color: #475569; margin-bottom: 30px;">Estamos aquí para resolver todas tus dudas sobre nuestro modelo educativo, proceso de admisiones y becas.</p>
<div style="font-size: 1.2rem; margin-bottom: 20px;">
<span style="font-size: 1.5rem;">📞</span> <b style="color:#1E3A8A;">Teléfono:</b> <br>
<a href="tel:666666666" style="color: #3b82f6; text-decoration: none; margin-left: 35px; font-weight: 600;">+34 666 666 666</a>
</div>
<div style="font-size: 1.2rem; margin-bottom: 20px;">
<span style="font-size: 1.5rem;">✉️</span> <b style="color:#1E3A8A;">Email:</b> <br>
<a href="mailto:admisiones@colegionova.edu" style="color: #3b82f6; text-decoration: none; margin-left: 35px; font-weight: 600;">admisiones@colegionova.edu</a>
</div>
<div style="font-size: 1.2rem; margin-bottom: 30px;">
<span style="font-size: 1.5rem;">📍</span> <b style="color:#1E3A8A;">Dirección:</b> <br>
<span style="color: #475569; margin-left: 35px;">Avenida de la Excelencia, 1, Madrid.</span>
</div>
</div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.button("🗓️ Reservar Visita Guiada", type="primary", use_container_width=True)

with col_form:
    st.markdown("""
<div style="margin-bottom: 15px;">
<h3 style="color: #1E3A8A; margin-top: 0; font-size: 1.8rem;">¿Prefieres que te llamemos?</h3>
<p style="color: #64748b; font-size: 1.1rem;">Déjanos tus datos y un asesor se pondrá en contacto contigo en las próximas 24 horas.</p>
</div>
    """, unsafe_allow_html=True)
    
    with st.form("contact_form", clear_on_submit=True):
        st.text_input("Nombre completo del padre o madre *")
        st.text_input("Teléfono de contacto *")
        st.text_input("Correo electrónico")
        st.selectbox("Nivel escolar de interés", ["Infantil", "Primaria", "ESO", "Bachillerato Internacional (IB)"])
        submitted = st.form_submit_button("Solicitar Llamada 📞", use_container_width=True)
        if submitted:
            st.success("¡Gracias! Hemos recibido tus datos correctamente. Acabamos de registrar tu solicitud y te llamaremos muy pronto.")

# --- CHATBOT MOCK (PURE CSS) ---
st.markdown("""
<style>
/* Hide the checkbox */
#chat-toggle {
    display: none;
}
/* The chat window */
.chat-window {
    position: fixed;
    bottom: 95px;
    right: 30px;
    width: 320px;
    height: 400px;
    background: white;
    border-radius: 15px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.2);
    display: flex;
    flex-direction: column;
    z-index: 9999;
    opacity: 0;
    pointer-events: none;
    transform: translateY(20px) scale(0.95);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    border: 1px solid #e5e7eb;
}
/* When checked, show the chat window */
#chat-toggle:checked ~ .chat-window {
    opacity: 1;
    pointer-events: auto;
    transform: translateY(0) scale(1);
}
/* Hide FAB when open, or just keep it */
#chat-toggle:checked ~ .chat-fab {
    transform: scale(0);
}
/* The FAB */
.chat-fab {
    position: fixed;
    bottom: 30px;
    right: 30px;
    width: 65px;
    height: 65px;
    border-radius: 50%;
    background: linear-gradient(135deg, #1E3A8A, #3B82F6);
    color: white;
    box-shadow: 0 5px 20px rgba(37, 99, 235, 0.4);
    cursor: pointer;
    z-index: 10000;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    transition: transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.chat-fab:hover {
    transform: scale(1.1);
}
.chat-header {
    background: linear-gradient(135deg, #1E3A8A, #3B82F6);
    color: white;
    padding: 15px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-radius: 15px 15px 0 0;
}
.chat-close {
    cursor: pointer;
    font-size: 1.2rem;
    font-weight: bold;
    color: white;
    transition: opacity 0.2s;
}
.chat-close:hover {
    opacity: 0.8;
}
</style>

<input type="checkbox" id="chat-toggle">

<div class="chat-window">
<div class="chat-header">
<div style="display:flex; align-items:center; gap:10px;">
<div style="width:12px; height:12px; background:#10B981; border-radius:50%; box-shadow: 0 0 5px #10B981;"></div>
<h4 style="margin:0; font-family:'Inter', sans-serif; font-size:1.1rem; letter-spacing:0.5px;">NovaBot</h4>
</div>
<label for="chat-toggle" class="chat-close">✖</label>
</div>

<div style="flex:1; padding:20px; background:#f8fafc; overflow-y:auto; display:flex; flex-direction:column; gap:15px; font-family:'Inter', sans-serif;">
<div style="align-self: flex-start; background: #e0f2fe; padding: 12px 16px; border-radius: 15px 15px 15px 0; color: #0f172a; font-size: 0.95rem; line-height: 1.5; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
¡Hola! 👋 Soy <b>NovaBot</b>, tu asistente virtual. Bienvenid@ al Colegio Nova. ¿En qué te ayudo?
</div>

<div style="align-self: flex-end; background: #3B82F6; padding: 12px 16px; border-radius: 15px 15px 0 15px; color: white; font-size: 0.95rem; max-width: 85%; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
¿Tenéis plazas para Primaria?
</div>

<div style="align-self: flex-start; background: #e0f2fe; padding: 12px 16px; border-radius: 15px 15px 15px 0; color: #0f172a; font-size: 0.95rem; line-height: 1.5; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
🎓 Actualmente tenemos el periodo de matriculación abierto. Como soy una versión de prueba, te recomiendo utilizar el botón <b>Reservar Visita Guiada</b> o dejarnos tus datos. ¡Te contactaremos enseguida!
</div>
</div>

<div style="padding:15px; background:white; border-top:1px solid #e5e7eb; border-radius: 0 0 15px 15px; display:flex; gap:10px;">
<input type="text" placeholder="Escribe un mensaje..." style="flex:1; padding:10px 15px; border:1px solid #cbd5e1; border-radius:20px; outline:none; font-family:'Inter', sans-serif; background:white;">
<button type="button" style="background:#3B82F6; color:white; border:none; border-radius:50%; width:40px; height:40px; cursor:pointer; display:flex; align-items:center; justify-content:center; font-size:1.1rem; box-shadow: 0 2px 5px rgba(59, 130, 246, 0.4);">
➤
</button>
</div>
</div>

<label for="chat-toggle" class="chat-fab" title="Habla con nosotros">
💬
</label>
""", unsafe_allow_html=True)
