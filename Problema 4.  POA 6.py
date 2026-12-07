print("="*40)
print("JAVIER LIBARDO JARA RIVEROS")
print("GRUPO 213022_1072")
print("INGENIERIA ELECTRÓNICA")
print("EVALUACIÓIN FINAL POA ---EJERCICIO 4----")
print("="*40)
# 1. ARREGLO (Matriz de 8 filas x 4 columnas)
# Formato de columnas:: Título, [1]: Año, [2]: Calificación, [3]: Género
videoteca = [
    ["Origen", 2009, 8.8, "Ciencia Ficción"],
    ["The Lady-Errant", 2009, 8.5, "Acción"],
    ["The Dangerous Ocean", 2017, 8.9, "Ciencia Ficción"],
    ["Sludge Worm", 2014, 8.5, "Drama"],
    ["Spirited Away", 2001, 8.6, "Animación"],
    ["The final act of daring", 2024, 8.7, "Ciencia Ficción"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"],
    ["Everything Everywhere All at Once", 2022, 8.8, "Aventura"]
]

# 2. MÓDULO (Función con parámetros)
def contar_titulos_criterio(matriz, umbral_calificacion, año_limite):
    contador_cumplen = 0
    
    # Cantidad total de filas en el arreglo (8 títulos)
    total_filas = len(matriz) 
    
    # ESTRUCTURA REPETITIVA (Ciclo desde la fila 0 hasta la última fila)
    for i in range(0, total_filas):
        
        # Acceso al arreglo mediante índices numéricos explícitos [fila][columna]
        año = matriz[i][1]          # Columna 1: Año
        calificacion = matriz[i][2]  # Columna 2: Calificación
        
        # LÓGICA DE NEGOCIO (Ambas condiciones simultáneas con 'and')
        if calificacion >= umbral_calificacion and año >= año_limite:
            contador_cumplen = contador_cumplen + 1
            
    return contador_cumplen

# --- PROGRAMA PRINCIPAL ---

# Definición de los valores límite para la búsqueda
umbral_calif = 8.5
año_minimo = 2010

# Llamada al módulo pasando el arreglo y los criterios
resultado_final = contar_titulos_criterio(videoteca, umbral_calif, año_minimo)

print("="*40)
# 4. SALIDA
print("--- RESULTADO DEL FILTRADO ---")
print(f"Criterios: Calificación >= {umbral_calif} y Año >= {año_minimo}")
print(f"Total de títulos que cumplen: {resultado_final}")
print("="*40)
print("FELICES FIESTAS Y UN PRÓSPERO AÑO NUEVO 2027")