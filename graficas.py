import matplotlib.pyplot as plt
import networkx as nx


def graficar_convergencia(historial):

    plt.figure(figsize=(10,6))

    plt.plot(
        historial,
        linewidth=2
    )

    plt.title("Convergencia del Algoritmo Genético")

    plt.xlabel("Generaciones")

    plt.ylabel("Distancia (km)")

    plt.grid(True)

    plt.savefig("resultados/convergencia.png")

    plt.show()



def graficar_ruta(mejor, nombres):

    G = nx.Graph()

    for ciudad in nombres:
        G.add_node(ciudad)

    for i in range(len(mejor)-1):

        origen = nombres[mejor[i]]
        destino = nombres[mejor[i+1]]

        G.add_edge(origen,destino)

    G.add_edge(
        nombres[mejor[-1]],
        nombres[mejor[0]]
    )

    pos = nx.circular_layout(G)

    plt.figure(figsize=(8,8))

    nx.draw_networkx(
        G,
        pos,
        with_labels=True,
        node_size=700,
        font_size=9
    )

    plt.title("Ruta Óptima Encontrada")

    plt.savefig("resultados/ruta.png")

    plt.show()