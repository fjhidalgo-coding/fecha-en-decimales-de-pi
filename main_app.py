import datetime  as dt
import time
import streamlit as st
from mpmath import mp

# ----------------------------------------------------------------------------------------------------------------------
# Definir la configuración de la página y estilos personalizados
# ----------------------------------------------------------------------------------------------------------------------
st.set_page_config(
   page_title="Simulador de préstamos amortizables",
   page_icon= ":material/calculate:",
   layout="wide",
   initial_sidebar_state="expanded",
)
st.markdown(
    """
    <style>
        section[data-testid="stSidebar"] {
            width: 425px !important; # Set the width to your desired value
        }
        .table-right td, .table-right th {
            text-align: right !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)
# ----------------------------------------------------------------------------------------------------------------------
# Título de la aplicación 
# ----------------------------------------------------------------------------------------------------------------------
st.title('Localiza una fecha en los decimales de Pi',
         width ="content")
# ----------------------------------------------------------------------------------------------------------------------
# Selector de fecha para buscar en Pi 
# ----------------------------------------------------------------------------------------------------------------------
col_1, col_2 = st.columns([0.20, 0.80])
fecha_a_localizar = col_1.date_input("Selecciona la fecha que quieres buscar en Pi:",
                                     value=dt.date.today(),
                                     min_value="1900-01-01",  # Ajusta al mínimo deseado
                                     max_value="2099-12-31")  # Ajusta al máximo deseado
# ----------------------------------------------------------------------------------------------------------------------
# Función para buscar la fecha en los decimales de Pi (copiada de piday_pycon_es.py)
# ----------------------------------------------------------------------------------------------------------------------
def buscar_fecha_en_pi(fecha_str):
    """
    Busca una fecha en los decimales de Pi.
    Convierte DD/MM/YYYY a DDMMYY para evitar freír la CPU.
    """
    # 1. Parseamos la fecha para quedarnos con DDMMYY (140326)
    fecha_str = fecha_str.strftime("%d/%m/%Y")  # Convertimos la fecha a string en formato DD/MM/YYYY
    partes = fecha_str.split('/')
    if len(partes) != 3:
        resultado_busqueda = None
        mensaje = "⚠️ Error: Usa el formato DD/MM/YYYY"
        return resultado_busqueda, mensaje
    
    dd, mm, yyyy = partes
    yy = yyyy[-2:] # Nos quedamos con los dos últimos dígitos del año
    cadena_buscar = f"{dd}{mm}{yy}"
    
    inicio = time.time()
    
    # 2. Configuramos mpmath para 1 millón de decimales
    mp.dps = 2000000 
    
    # 3. Calculamos Pi, lo pasamos a string y quitamos el "3." inicial
    pi_str = str(mp.pi)[2:] 
    
    # 4. Buscamos la posición
    posicion = pi_str.find(cadena_buscar)
    fin = time.time()
    
    if posicion != -1:
        # Extraemos un poco de contexto alrededor de la fecha
        contexto_izq = pi_str[max(0, posicion - 5) : posicion]
        contexto_der = pi_str[posicion + 6 : posicion + 11]
        
        resultado_busqueda = "OK"
        
        mensaje = "¡BINGO! 🎉 "
        # Sumamos 1 porque los índices en Python empiezan en 0, 
        # pero para los humanos el primer decimal es la posición 1.
        mensaje += f"\nLa fecha {fecha_str} empieza en el decimal número: {posicion + 1}"
        mensaje += f"\nContexto: ...{contexto_izq} > {cadena_buscar} < {contexto_der}..."
        mensaje += f"\n⏱️ Tiempo total de cálculo y búsqueda: {fin - inicio:.2f} segundos"
    else:
        resultado_busqueda = None
        mensaje = "\nNo encontrado en los primeros 2 millones de decimales. ¡Necesitamos un supercomputador! 💥"

    return resultado_busqueda, mensaje
# ----------------------------------------------------------------------------------------------------------------------
# Botón para iniciar la búsqueda de la fecha en Pi
# ----------------------------------------------------------------------------------------------------------------------
if st.button("Buscar"):
    with st.spinner(f"🐍 Iniciando búsqueda de '{fecha_a_localizar.strftime('%d/%m/%Y')}' en π... Calculando 2.000.000 de decimales. Agárrate fuerte... 🚀"):
        resultado_busqueda, mensaje = buscar_fecha_en_pi(fecha_a_localizar)
        if resultado_busqueda == "OK":
            st.success(mensaje)
        else:
            st.warning(mensaje)
# ----------------------------------------------------------------------------------------------------------------------
# Final de la aplicación
# ---------------------------------------------------------------------------------------------------------------------- 