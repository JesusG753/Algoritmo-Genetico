import random

# ======================================================
# SEMILLA ALEATORIA (Resultados reproducibles)
# ======================================================

random.seed(42)

# ======================================================
# CREAR INDIVIDUO
# ======================================================

def crear_individuo(num_ciudades):
    individuo = list(range(num_ciudades))
    random.shuffle(individuo)
    return individuo


# ======================================================
# CREAR POBLACIÓN
# ======================================================

def crear_poblacion(tamano_poblacion, num_ciudades):
    return [
        crear_individuo(num_ciudades)
        for _ in range(tamano_poblacion)
    ]


# ======================================================
# DISTANCIA TOTAL DE UNA RUTA
# ======================================================

def distancia_total(individuo, matriz):

    distancia = 0

    for i in range(len(individuo) - 1):

        origen = individuo[i]
        destino = individuo[i + 1]

        distancia += matriz[origen][destino]

    # Regreso al origen
    distancia += matriz[individuo[-1]][individuo[0]]

    return distancia


# ======================================================
# FITNESS
# ======================================================

def fitness(individuo, matriz):

    distancia = distancia_total(individuo, matriz)

    if distancia == 0:
        return 0

    return 1 / distancia


# ======================================================
# SELECCIÓN POR TORNEO
# ======================================================

def torneo(poblacion, matriz, k=3):

    participantes = random.sample(poblacion, k)

    mejor = min(
        participantes,
        key=lambda x: distancia_total(x, matriz)
    )

    return mejor.copy()


# ======================================================
# CRUCE ORDERED CROSSOVER (OX)
# ======================================================

def crossover(padre1, padre2):

    n = len(padre1)

    hijo = [-1] * n

    inicio = random.randint(0, n - 2)
    fin = random.randint(inicio + 1, n - 1)

    # Copiar segmento del padre 1

    hijo[inicio:fin] = padre1[inicio:fin]

    pos = fin

    for ciudad in padre2:

        if ciudad not in hijo:

            if pos >= n:
                pos = 0

            while hijo[pos] != -1:

                pos += 1

                if pos >= n:
                    pos = 0

            hijo[pos] = ciudad

    return hijo


# ======================================================
# MUTACIÓN SWAP
# ======================================================

def mutacion(individuo, probabilidad):

    if random.random() < probabilidad:

        i, j = random.sample(
            range(len(individuo)),
            2
        )

        individuo[i], individuo[j] = (
            individuo[j],
            individuo[i]
        )

    return individuo


# ======================================================
# OBTENER MEJOR INDIVIDUO
# ======================================================

def mejor_individuo(poblacion, matriz):

    mejor = min(
        poblacion,
        key=lambda x: distancia_total(x, matriz)
    )

    return (
        mejor.copy(),
        distancia_total(mejor, matriz)
    )


# ======================================================
# ALGORITMO GENÉTICO
# ======================================================

def algoritmo_genetico(
        matriz,
        generaciones=500,
        tamano_poblacion=100,
        prob_mutacion=0.05,
        elitismo=2,
        paciencia=100):

    num_ciudades = len(matriz)

    poblacion = crear_poblacion(
        tamano_poblacion,
        num_ciudades
    )

    historial = []

    mejor_global = None

    mejor_distancia = float("inf")

    generaciones_sin_mejora = 0

    print("\n=======================================")
    print("INICIANDO ALGORITMO GENÉTICO")
    print("=======================================\n")

    for g in range(generaciones):

        # ======================================
        # Ordenar población
        # ======================================

        poblacion.sort(
            key=lambda x: distancia_total(x, matriz)
        )

        nueva_poblacion = []

        # ======================================
        # ELITISMO
        # ======================================

        for i in range(elitismo):
            nueva_poblacion.append(
                poblacion[i].copy()
            )

        # ======================================
        # NUEVOS HIJOS
        # ======================================

        while len(nueva_poblacion) < tamano_poblacion:

            padre1 = torneo(
                poblacion,
                matriz
            )

            padre2 = torneo(
                poblacion,
                matriz
            )

            hijo = crossover(
                padre1,
                padre2
            )

            hijo = mutacion(
                hijo,
                prob_mutacion
            )

            nueva_poblacion.append(hijo)

        poblacion = nueva_poblacion

        mejor, distancia = mejor_individuo(
            poblacion,
            matriz
        )

        historial.append(distancia)

        # Mostrar avance cada 10 generaciones

        if (g + 1) % 10 == 0:

            print(
                f"Generación {g+1:3d}"
                f" | Mejor distancia = {distancia:.2f} km"
            )

        # Actualizar mejor solución

        if distancia < mejor_distancia:

            mejor_distancia = distancia

            mejor_global = mejor.copy()

            generaciones_sin_mejora = 0

        else:

            generaciones_sin_mejora += 1

        # Criterio de parada

        if generaciones_sin_mejora >= paciencia:

            print("\n=======================================")
            print("CRITERIO DE PARADA ACTIVADO")
            print("No hubo mejoras en las últimas",
                  paciencia,
                  "generaciones.")
            print("=======================================\n")
            break

    # ==================================================
    # ESTADÍSTICAS
    # ==================================================

    mejora_absoluta = historial[0] - historial[-1]

    mejora_porcentaje = (
        mejora_absoluta /
        historial[0]
    ) * 100

    print("\n=======================================")
    print("RESUMEN DE EJECUCIÓN")
    print("=======================================")

    print(f"Generaciones ejecutadas : {len(historial)}")
    print(f"Mejor distancia         : {mejor_distancia:.2f} km")
    print(f"Primera distancia       : {historial[0]:.2f} km")
    print(f"Última distancia        : {historial[-1]:.2f} km")
    print(f"Mejora absoluta         : {mejora_absoluta:.2f} km")
    print(f"Mejora porcentual       : {mejora_porcentaje:.2f}%")

    print("=======================================\n")

    return (
        mejor_global,
        mejor_distancia,
        historial
    )