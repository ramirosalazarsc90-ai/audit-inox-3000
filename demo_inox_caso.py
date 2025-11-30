import streamlit as st
from datetime import datetime

# ==============================================================================
# 1. CONFIGURACIÓN DEL SISTEMA
# ==============================================================================
st.set_page_config(page_title="NEXUS: AUDITORÍA INOX 3000", page_icon="🛡️", layout="wide")

# --- CSS: ESTÉTICA INDUSTRIAL Y GESTIÓN VISUAL ---
st.markdown("""
<style>
    /* Fondo Oscuro Industrial */
    .stApp { background-color: #0e1117; color: #c9d1d9; }
    
    /* TARJETAS DEL MANUAL INTELIGENTE */
    .manual-card {
        padding: 10px;
        border-radius: 6px;
        background-color: #161b22;
        margin-bottom: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        border: 1px solid #30363d;
    }
    .crit-high { border-left: 6px solid #ff4b4b; } /* ROJO */
    .crit-med { border-left: 6px solid #ffa726; }  /* NARANJA */
    .crit-low { border-left: 6px solid #2196f3; }  /* AZUL */
    
    .manual-title { font-size: 0.8em; color: #8b949e; text-transform: uppercase; display: block; font-weight: bold;}
    .manual-val { font-size: 1.1em; font-weight: bold; color: #fff; }

    /* CAJAS DE ESTADO */
    .status-box { padding: 15px; border-radius: 8px; margin-bottom: 10px; border: 1px solid #30363d; background-color: #1f242d; }
    
    /* BOTONES */
    div.stButton > button { width: 100%; border-radius: 6px; font-weight: bold; height: 3em; }
</style>
""", unsafe_allow_html=True)

# --- MEMORIA DEL SISTEMA ---
# Inicializamos las variables para que no den error de "pantalla negra"
if 'reporte' not in st.session_state: 
    st.session_state['reporte'] = None
if 'estado_flujo' not in st.session_state: 
    st.session_state['estado_flujo'] = "Pendiente" # Estados: Pendiente -> En Revisión -> Validado -> Cerrado

# ==============================================================================
# 2. BARRA LATERAL (NAVEGACIÓN)
# ==============================================================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/9322/9322127.png", width=80)
    st.title("NEXUS ACCESS")
    st.markdown("---")
    
    rol = st.radio("SELECCIONAR PERFIL", [
        "1. Técnico (Juan Araya)", 
        "2. Supervisor (Ana González)", 
        "3. Jefe Planta (Luis Mancilla)"
    ])
    
    st.markdown("---")
    # Monitor de Estado (Para que sepas qué está pasando)
    estado_actual = st.session_state['estado_flujo']
    color_estado = "red" if estado_actual == "Pendiente" else ("orange" if estado_actual == "En Revisión" else "green")
    st.markdown(f"Estado OT: :{color_estado}[**{estado_actual}**]")
    
    with st.expander("🎨 LEYENDA MANUAL"):
        st.markdown("🔴 **ROJO:** Límite Crítico")
        st.markdown("🟠 **NARANJA:** Procedimiento")
        st.markdown("🔵 **AZUL:** Informativo")

# ==============================================================================
# VISTA 1: TÉCNICO (JUAN ARAYA)
# ==============================================================================
if rol == "1. Técnico (Juan Araya)":
    st.title("🔧 EJECUCIÓN: BOMBA INOX 3000")
    st.markdown("**OT-9092** | Mantenimiento Preventivo | *Turno Tarde*")

    # --- A. MANUAL INTELIGENTE (DATOS DEL DOCENTE) ---
    with st.expander("📖 FICHA TÉCNICA VISUAL (Manual TECHFLOW v4.6)", expanded=True):
        c1, c2, c3, c4 = st.columns(4)
        c1.markdown('<div class="manual-card crit-high"><span class="manual-title">🌡️ TEMP MÁX</span><span class="manual-val">< 70 °C</span></div>', unsafe_allow_html=True)
        c2.markdown('<div class="manual-card crit-high"><span class="manual-title">📏 TOL. ALINEACIÓN</span><span class="manual-val">0.05 mm</span></div>', unsafe_allow_html=True)
        c3.markdown('<div class="manual-card crit-high"><span class="manual-title">〰️ VIBRACIÓN</span><span class="manual-val">< 5 mm/s</span></div>', unsafe_allow_html=True)
        c4.markdown('<div class="manual-card crit-high"><span class="manual-title">💧 PRESIÓN</span><span class="manual-val">4.5 ± 0.3 Bar</span></div>', unsafe_allow_html=True)
        
        c5, c6, c7 = st.columns(3)
        c5.markdown('<div class="manual-card crit-med"><span class="manual-title">🛢️ LUBRICANTE</span><span class="manual-val">EP2 Sanitaria (Aluminio)</span></div>', unsafe_allow_html=True)
        c6.markdown('<div class="manual-card crit-med"><span class="manual-title">⏱️ TIEMPO PRUEBA</span><span class="manual-val">15 Minutos</span></div>', unsafe_allow_html=True)
        c7.markdown('<div class="manual-card crit-med"><span class="manual-title">🔘 SELLOS</span><span class="manual-val">Sin Fugas Visibles</span></div>', unsafe_allow_html=True)

    st.markdown("---")

    # Si ya envió, le avisamos
    if st.session_state['estado_flujo'] != "Pendiente":
        st.success("✅ REPORTE ENVIADO EXITOSAMENTE. Ahora es turno del Supervisor.")
        if st.button("🔄 Crear Nuevo Reporte (Reiniciar Demo)"):
            st.session_state['estado_flujo'] = "Pendiente"
            st.session_state['reporte'] = None
            st.rerun()
    else:
        # --- B. FORMULARIO DE CAMPO ---
        col_izq, col_der = st.columns(2)

        with col_izq:
            st.subheader("1. Mecánica y Lubricación")
            
            # 1. GRASA
            st.markdown("**Lubricación (Ref: Tarjeta Naranja)**")
            insumo = st.selectbox("Escanear Insumo:", ["-- Seleccionar --", "Grasa Litio (Ámbar)", "KIT: EP2-SANITARIA (Aluminio)"])
            check_insumo = (insumo == "KIT: EP2-SANITARIA (Aluminio)")
            
            if insumo == "Grasa Litio (Ámbar)":
                st.error("⛔ ERROR QUÍMICO: Base Incompatible")
            elif check_insumo:
                st.success("✅ Compatible")

            # 2. ALINEACIÓN
            st.markdown("**Alineación (Ref: Tarjeta Roja)**")
            foto_ali = st.file_uploader("Foto Comparador (0.05mm)", key="ali")
            
            # 3. SELLOS
            st.markdown("**Estado Sellos (Ref: Tarjeta Naranja)**")
            sellos = st.radio("Condición:", ["Intactos", "Sudoración Leve", "Fuga"], horizontal=True)

        with col_der:
            st.subheader("2. Telemetría y Pruebas")
            
            # 4. TEMPERATURA
            temp = st.number_input("Temperatura (°C)", value=60)
            check_temp = (temp <= 70)
            if not check_temp: st.error("⛔ ALERTA: Sobrecalentamiento")

            # 5. VIBRACIÓN
            vib = st.number_input("Vibración (mm/s)", value=2.0)
            check_vib = (vib <= 5.0)
            if not check_vib: st.error("⛔ ALERTA: Vibración Excesiva")

            # 6. PRESIÓN
            st.markdown("**Prueba Hidráulica (Ref: 4.5 Bar / 15 min)**")
            corte_agua = st.checkbox("⚠️ No realizada por Corte de Suministro de Agua")
            presion = 0.0
            if not corte_agua:
                presion = st.number_input("Presión (Bar)", value=4.5)
                st.success("✅ Tiempo de prueba (15 min): CUMPLIDO")
            else:
                st.warning("⚠️ ALERTA: Se notificará riesgo al Supervisor.")

        # --- C. ENVÍO ---
        st.markdown("---")
        nota = st.text_area("Bitácora Técnica:", placeholder="Escriba observaciones...")
        
        if st.button("🚀 ENVIAR A SUPERVISIÓN", type="primary"):
            # Validaciones
            errores = []
            if not check_insumo: errores.append("Insumo Incorrecto")
            if not check_temp: errores.append("Temp Alta")
            if not check_vib: errores.append("Vibración Alta")
            if not foto_ali: errores.append("Falta Foto Alineación")

            if errores:
                st.error(f"🔒 BLOQUEO ACTIVADO: {', '.join(errores)}")
            else:
                # Guardar datos
                st.session_state['reporte'] = {
                    "fecha": datetime.now().strftime("%H:%M"),
                    "tecnico": "Juan Araya",
                    "insumo": insumo,
                    "temp": temp,
                    "vib": vib,
                    "sellos": sellos,
                    "corte": corte_agua,
                    "presion": presion,
                    "nota": nota
                }
                st.session_state['estado_flujo'] = "En Revisión"
                st.balloons()
                st.rerun()

# ==============================================================================
# VISTA 2: SUPERVISOR (ANA GONZÁLEZ)
# ==============================================================================
elif rol == "2. Supervisor (Ana González)":
    st.title("👩‍💼 BANDEJA DE VALIDACIÓN")
    
    # Lógica para evitar pantalla negra
    if st.session_state['estado_flujo'] == "Pendiente":
        st.info("📭 BANDEJA VACÍA.")
        st.markdown("El técnico Juan Araya aún no ha enviado el reporte. Vaya a la pestaña 'Técnico' y envíe el formulario.")
    
    elif st.session_state['estado_flujo'] == "Validado" or st.session_state['estado_flujo'] == "Cerrado":
        st.success("✅ Esta orden ya fue validada por usted.")
        st.info("Ahora está en manos del Jefe de Planta.")

    elif st.session_state['estado_flujo'] == "En Revisión":
        # MOSTRAR DATOS
        d = st.session_state['reporte']
        
        st.markdown(f"""
        <div class="status-box" style="border-left: 5px solid #00e676;">
            <h3>📑 REPORTE RECIBIDO: OT-9092</h3>
            <p><b>Técnico:</b> {d['tecnico']} | <b>Hora:</b> {d['fecha']}</p>
        </div>
        """, unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Insumo", "OK", "Aluminio")
        c2.metric("Temp", f"{d['temp']}°C", "Normal")
        c3.metric("Vibración", f"{d['vib']} mm/s", "Normal")
        
        with c4:
            if d['corte']:
                st.metric("Prueba Hidráulica", "N/A", "Corte Agua", delta_color="inverse")
            else:
                st.metric("Prueba Hidráulica", "OK", f"{d['presion']} Bar")

        st.markdown("---")
        c_izq, c_der = st.columns(2)
        with c_izq:
            st.markdown("#### 👁️ Hallazgos Visuales")
            st.write(f"- **Sellos:** {d['sellos']}")
            if d['sellos'] != "Intactos": st.warning("⚠️ Alerta de Sellos")
            st.write("- **Alineación:** Evidencia Fotográfica Cargada ✅")
        
        with c_der:
            st.markdown("#### 💬 Nota del Técnico")
            st.info(f'"{d["nota"]}"')

        if d['corte']:
            st.error("🛑 ALERTA DE GESTIÓN: Falta prueba hidráulica. ¿Autoriza bajo riesgo?")

        st.markdown("---")
        pin = st.text_input("Ingresar PIN de Firma (Ana):", type="password", help="Use 1234")
        
        if st.button("✅ VALIDAR Y ENVIAR A JEFATURA"):
            if pin == "1234":
                st.session_state['estado_flujo'] = "Validado"
                st.success("Firmado digitalmente. Enviado a Luis Mancilla.")
                time.sleep(1)
                st.rerun()
            else:
                st.error("PIN Incorrecto")

# ==============================================================================
# VISTA 3: JEFE DE PLANTA (LUIS MANCILLA)
# ==============================================================================
elif rol == "3. Jefe Planta (Luis Mancilla)":
    st.title("🏭 GERENCIA DE MANTENIMIENTO")
    st.markdown("### 📊 Tablero de Control de Riesgos")

    if st.session_state['estado_flujo'] == "Pendiente":
        st.warning("⏳ Esperando ejecución del Técnico...")
    
    elif st.session_state['estado_flujo'] == "En Revisión":
        st.warning("⏳ Esperando validación de Supervisión (Ana González)...")
        
    elif st.session_state['estado_flujo'] == "Cerrado":
        st.success("✅ ORDEN CERRADA Y ARCHIVADA EN HISTORIAL.")
        
    elif st.session_state['estado_flujo'] == "Validado":
        d = st.session_state['reporte']
        
        st.markdown(f"""
        <div class="status-box" style="border-left: 5px solid #2196f3;">
            <h3>✅ VALIDACIÓN TÉCNICA COMPLETADA</h3>
            <p><b>Equipo:</b> Bomba INOX 3000 | <b>Sup:</b> Ana González (Firma Digital OK)</p>
        </div>
        """, unsafe_allow_html=True)

        # CÁLCULO DE RIESGO
        riesgo = "BAJO"
        color_riesgo = "green"
        
        if d['corte'] or d['sellos'] != "Intactos":
            riesgo = "MEDIO - OPERACIÓN CONDICIONAL"
            color_riesgo = "orange"
        
        st.subheader(f"Nivel de Riesgo Calculado: :{color_riesgo}[{riesgo}]")
        
        with st.expander("Ver Auditoría Completa de Datos"):
            st.json(d)

        st.markdown("---")
        st.write("**Decisión Final de Gerencia:**")
        
        col_a, col_b = st.columns(2)
        if col_a.button("✅ CERRAR OT Y ARCHIVAR", type="primary"):
            st.session_state['estado_flujo'] = "Cerrado"
            st.balloons()
            st.success("Ciclo Cerrado.")
            time.sleep(1)
            st.rerun()
        
        if col_b.button("❌ RECHAZAR"):
            st.error("Orden devuelta.")
