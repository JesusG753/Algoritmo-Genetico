from ciudades import ciudades
from distancias import haversine
from genetico import algoritmo_genetico
from graficas import graficar_convergencia, graficar_ruta

import os
import time

# ==========================================
# CREAR CARPETA DE RESULTADOS
# ==========================================

os.makedirs("resultados", exist_ok=True)

inicio = time.time()

# ==========================================
# MATRIZ DE DISTANCIAS
# ==========================================

nombres = list(ciudades.keys())

matriz = []

for ciudad1 in nombres:

    fila = []

    lat1, lon1 = ciudades[ciudad1]

    for ciudad2 in nombres:

        lat2, lon2 = ciudades[ciudad2]

        distancia = haversine(
            lat1, lon1,
            lat2, lon2
        )

        fila.append(round(distancia, 2))

    matriz.append(fila)

# ==========================================
# ALGORITMO GENÉTICO
# ==========================================

mejor, distancia, historial = algoritmo_genetico(
    matriz=matriz,
    generaciones=500,
    tamano_poblacion=100,
    prob_mutacion=0.05,
    elitismo=2,
    paciencia=100
)

# ==========================================
# RESULTADOS
# ==========================================

print("\n")
print("=" * 50)
print("MEJOR RUTA ENCONTRADA")
print("=" * 50)

ruta_nombres = [nombres[i] for i in mejor]

for ciudad in ruta_nombres:
    print(ciudad)

print(ruta_nombres[0])

print("\nRuta completa:")

print(" -> ".join(ruta_nombres))
print(" -> " + ruta_nombres[0])

print(f"\nDistancia total: {distancia:.2f} km")

# ==========================================
# GRÁFICAS
# ==========================================

graficar_convergencia(historial)

graficar_ruta(
    mejor,
    nombres
)

# ==========================================
# GUARDAR RESULTADOS
# ==========================================

with open(
    "resultados/resultado.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("PROBLEMA DEL AGENTE VIAJERO\n\n")

    f.write("Ruta óptima:\n\n")

    for ciudad in ruta_nombres:
        f.write(ciudad + "\n")

    f.write(ruta_nombres[0] + "\n\n")

    f.write(
        f"Distancia total: {distancia:.2f} km\n"
    )

    f.write(
        f"Generaciones ejecutadas: {len(historial)}\n"
    )

fin = time.time()

print(
    f"\nTiempo de ejecución: "
    f"{fin - inicio:.2f} segundos"
)