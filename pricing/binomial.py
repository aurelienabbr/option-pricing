import numpy as np
import matplotlib.pyplot as plt

def arbre_prix(b = -0.02, h = 0.03, S_0 = 1, T = 10):
    """Renvoie la liste des prix de l'action à chaque date du modèle binomial"""
    A=[]
    for n in range(T+1):
        S_ni = []
        for i in range(n+1):
            S_ni.append(S_0*(1+h)**i*(1+b)**(n-i))
        A.append(S_ni)
    return A

import matplotlib.pyplot as plt

def tracer_arbre(A, etiquettes=True, decimales=3):
    """Trace l'arbre binomial des prix.

    A : liste de listes, A[n][j] = prix au nœud j de la date n.
    etiquettes : affiche le prix à côté de chaque nœud.
    decimales : nombre de décimales des étiquettes.
    """
    plt.figure(figsize=(10, 6))
    for n, prix_date in enumerate(A):
        plt.scatter([n] * (n + 1), prix_date, color="black", zorder=3)
        for j in range(n + 1):
            if etiquettes:
                plt.text(n + 0.08, A[n][j], f"{A[n][j]:.{decimales}f}",
                         fontsize=8, va="center")
            if n < len(A) - 1:
                plt.plot([n, n + 1], [A[n][j], A[n + 1][j]], color="gray")      # baisse
                plt.plot([n, n + 1], [A[n][j], A[n + 1][j + 1]], color="gray")  # hausse
    plt.xlabel("date")
    plt.ylabel("prix de l'action")
    plt.title("Arbre binomial des prix")
    plt.xticks(range(len(A)))
    plt.grid(alpha=0.3)
    plt.show()






