def arbre_prix(b = -0.02, h = 0.03, r = 0.01, S_0 = 1, K = 1, T = 10):
    """Renvoie la liste des prix de l'action à chaque date du modèle binomial"""
    A=[]
    for n in range(T+1):
        S_ni = []
        for i in range(n+1):
            S_ni.append(S_0*(1+h)**i*(1+b)**(n-i))
        A.append(S_ni)
    return A
print(arbre_prix())


