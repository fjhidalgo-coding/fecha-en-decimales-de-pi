import time
from mpmath import mp

def buscar_fecha_en_pi(fecha_str):
    """
    Busca una fecha en los decimales de Pi.
    Convierte DD/MM/YYYY a DDMMYY para evitar freír la CPU.
    """
    # 1. Parseamos la fecha para quedarnos con DDMMYY (140326)
    partes = fecha_str.split('/')
    if len(partes) != 3:
        return "⚠️ Error: Usa el formato DD/MM/YYYY"
    
    dd, mm, yyyy = partes
    yy = yyyy[-2:] # Nos quedamos con los dos últimos dígitos del año
    cadena_buscar = f"{dd}{mm}{yy}"
    
    print(f"🐍 Iniciando búsqueda de '{cadena_buscar}' en π...")
    print("Calculando 1.000.000 de decimales. Agárrate fuerte... 🚀")
    
    inicio = time.time()
    
    # 2. Configuramos mpmath para 1 millón de decimales
    mp.dps = 1000000 
    
    # 3. Calculamos Pi, lo pasamos a string y quitamos el "3." inicial
    pi_str = str(mp.pi)[2:] 
    
    # 4. Buscamos la posición
    posicion = pi_str.find(cadena_buscar)
    fin = time.time()
    
    if posicion != -1:
        # Extraemos un poco de contexto alrededor de la fecha
        contexto_izq = pi_str[max(0, posicion - 5) : posicion]
        contexto_der = pi_str[posicion + 6 : posicion + 11]
        
        print("\n¡BINGO! 🎉")
        # Sumamos 1 porque los índices en Python empiezan en 0, 
        # pero para los humanos el primer decimal es la posición 1.
        print(f"La fecha {fecha_str} empieza en el decimal número: {posicion + 1}")
        print(f"Contexto: ...{contexto_izq} > {cadena_buscar} < {contexto_der}...")
        print(f"⏱️ Tiempo total de cálculo y búsqueda: {fin - inicio:.2f} segundos")
    else:
        print("\nNo encontrado en el primer millón de decimales. ¡Necesitamos un supercomputador! 💥")

# ¡Feliz Día de Pi!
if __name__ == "__main__":
    # Fecha fijada para el Día de Pi
    fecha_piday = "14/03/2026"
    buscar_fecha_en_pi(fecha_piday)