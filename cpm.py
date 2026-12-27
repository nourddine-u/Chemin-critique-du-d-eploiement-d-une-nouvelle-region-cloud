# Question 1 : tri topologique de Kahn (détecte les circuits et ordonne les sommets)
from collections import deque
from donnees import construire_graphe, DEBUT, FIN


def kahn(G):
    degre = {v: G.in_degree(v) for v in G.nodes}
    file = deque(sorted(v for v in G.nodes if degre[v] == 0))
    ordre = []
    while file:
        u = file.popleft()
        ordre.append(u)
        for v in sorted(G.successors(u)):
            degre[v] -= 1
            if degre[v] == 0:
                file.append(v)
    if len(ordre) != G.number_of_nodes():
        raise ValueError("Le graphe contient un circuit")
    return ordre


# Questions 1 et 2 : méthode CPM (formules 2 à 6 : E, L, ES, LS, marge totale, marge libre)
def cpm(durees):
    G = construire_graphe(durees)
    ordre = kahn(G)

    E = {v: 0 for v in ordre}
    for j in ordre:
        for i in G.predecessors(j):
            E[j] = max(E[j], E[i] + durees[i, j])

    L = {v: E[FIN] for v in ordre}
    for i in reversed(ordre):
        for j in G.successors(i):
            L[i] = min(L[i], L[j] - durees[i, j])

    taches = {}
    for (i, j), d in durees.items():
        ES = E[i]
        LS = L[j] - d
        MT = round(LS - ES, 6)
        ML = round(E[j] - E[i] - d, 6)
        taches[i, j] = {"duree": d, "ES": ES, "LS": LS, "MT": MT, "ML": ML}

    critiques = [a for a, t in taches.items() if t["MT"] == 0]
    return {"ordre": ordre, "E": E, "L": L, "duree": E[FIN], "taches": taches, "critiques": critiques}


# Question 1 : liste de tous les chemins critiques de N01 à N30
def chemins_critiques(resultat):
    G = construire_graphe({a: resultat["taches"][a]["duree"] for a in resultat["critiques"]})
    import networkx as nx
    return list(nx.all_simple_paths(G, DEBUT, FIN))
