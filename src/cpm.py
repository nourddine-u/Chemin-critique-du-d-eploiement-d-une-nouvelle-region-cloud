"""Methode du chemin critique (CPM) sur un graphe oriente pondere G = (S, A, P).

S : sommets (N01 a N30), A : arcs (taches), P : duree de chaque arc (jours ouvres).
Python standard uniquement : aucune bibliotheque a installer.
"""
import csv
from collections import defaultdict, deque


def charger_taches(chemin):
    """Lit le fichier CSV et retourne la liste des arcs (source, cible, duree)."""
    with open(chemin, encoding="utf-8", newline="") as f:
        return [(r["source"], r["cible"], int(r["duree"])) for r in csv.DictReader(f)]


def sommets(arcs):
    return sorted({s for s, _, _ in arcs} | {c for _, c, _ in arcs})


def ordre_topologique(arcs):
    """Algorithme de Kahn. Leve ValueError si le graphe contient un circuit."""
    S = sommets(arcs)
    entrants = {n: 0 for n in S}
    succ = defaultdict(list)
    for s, c, _ in arcs:
        entrants[c] += 1
        succ[s].append(c)
    file = deque(sorted(n for n in S if entrants[n] == 0))
    ordre = []
    while file:
        n = file.popleft()
        ordre.append(n)
        for c in sorted(succ[n]):
            entrants[c] -= 1
            if entrants[c] == 0:
                file.append(c)
    if len(ordre) != len(S):
        raise ValueError("Le graphe contient un circuit")
    return ordre


def dates(arcs):
    """Dates au plus tot E et au plus tard L de chaque sommet."""
    ordre = ordre_topologique(arcs)
    debut, fin = ordre[0], ordre[-1]
    E = {n: 0 for n in ordre}
    for n in ordre:
        for s, c, d in arcs:
            if s == n:
                E[c] = max(E[c], E[n] + d)
    L = {n: E[fin] for n in ordre}
    for n in reversed(ordre):
        for s, c, d in arcs:
            if c == n:
                L[s] = min(L[s], L[n] - d)
    return E, L, ordre


def marges(arcs):
    """Pour chaque arc : debut au plus tot, debut au plus tard, marge totale, marge libre."""
    E, L, _ = dates(arcs)
    res = []
    for s, c, d in arcs:
        res.append({
            "tache": f"{s}->{c}", "source": s, "cible": c, "duree": d,
            "debut_tot": E[s], "debut_tard": L[c] - d,
            "marge_totale": L[c] - E[s] - d, "marge_libre": E[c] - E[s] - d,
        })
    return res


def duree_projet(arcs):
    E, _, ordre = dates(arcs)
    return E[ordre[-1]]


def arcs_critiques(arcs):
    return [m for m in marges(arcs) if m["marge_totale"] == 0]


def chemins_critiques(arcs):
    """Tous les chemins critiques de N01 a N30 (suites d'arcs de marge nulle)."""
    ordre = ordre_topologique(arcs)
    debut, fin = ordre[0], ordre[-1]
    succ = defaultdict(list)
    for m in arcs_critiques(arcs):
        succ[m["source"]].append(m["cible"])
    chemins = []

    def parcourir(n, chemin):
        if n == fin:
            chemins.append(chemin)
            return
        for c in sorted(succ[n]):
            parcourir(c, chemin + [c])

    parcourir(debut, [debut])
    return chemins


def plus_longs_chemins(arcs, noeuds):
    """Matrice des plus longs chemins entre les noeuds donnes (None si aucun chemin)."""
    ordre = [n for n in ordre_topologique(arcs)]
    adj = defaultdict(list)
    for s, c, d in arcs:
        adj[s].append((c, d))
    matrice = {}
    for origine in noeuds:
        dist = {n: None for n in ordre}
        dist[origine] = 0
        for n in ordre:
            if dist[n] is None:
                continue
            for c, d in adj[n]:
                if dist[c] is None or dist[n] + d > dist[c]:
                    dist[c] = dist[n] + d
        matrice[origine] = {n: dist[n] for n in noeuds}
    return matrice
