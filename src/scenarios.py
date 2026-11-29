"""Scenarios (question 3) : retard sur une tache et reduction de duree sous budget."""
from collections import defaultdict, deque

from . import cpm

INF = 10 ** 9


def indexer(arcs):
    return {(s, c): d for s, c, d in arcs}


def modifier(arcs, changements):
    """Retourne une copie des arcs avec des durees modifiees.

    changements : dict {(source, cible): jours ajoutes (ou retires si negatif)}.
    """
    return [(s, c, d + changements.get((s, c), 0)) for s, c, d in arcs]


def resume(arcs):
    """Duree du projet, taches critiques et chemins critiques."""
    crit = sorted((m["source"], m["cible"]) for m in cpm.arcs_critiques(arcs))
    return {
        "duree": cpm.duree_projet(arcs),
        "taches_critiques": crit,
        "chemins": cpm.chemins_critiques(arcs),
    }


def _coupe_minimale(noeuds, capa, source, puits):
    """Flot maximal (Edmonds-Karp) et cote source de la coupe minimale."""
    flot = defaultdict(int)
    adj = defaultdict(set)
    for (u, v) in capa:
        adj[u].add(v)
        adj[v].add(u)
    total = 0
    while True:
        pere = {source: None}
        file = deque([source])
        while file and puits not in pere:
            u = file.popleft()
            for v in adj[u]:
                if v not in pere and capa.get((u, v), 0) - flot[(u, v)] > 0:
                    pere[v] = u
                    file.append(v)
        if puits not in pere:
            return total, set(pere)
        v, delta = puits, INF
        while pere[v] is not None:
            u = pere[v]
            delta = min(delta, capa.get((u, v), 0) - flot[(u, v)])
            v = u
        v = puits
        while pere[v] is not None:
            u = pere[v]
            flot[(u, v)] += delta
            flot[(v, u)] -= delta
            v = u
        total += delta


def reduction_sous_budget(arcs, budget, cout_jour, taux_max, reference=None):
    """Reduit la duree du projet, un jour a la fois, sans depasser le budget.

    A chaque etape on cherche l'ensemble de taches critiques le moins cher dont la
    reduction d'un jour raccourcit tous les chemins critiques (coupe minimale dans le
    reseau des taches critiques), puis on recalcule les dates.
    La reduction maximale d'une tache est taux_max * (duree de reference), arrondie
    a l'entier inferieur. reference : durees de l'enonce (par defaut, celles de arcs).
    """
    ref = indexer(reference if reference is not None else arcs)
    reste = {k: int(taux_max * d) for k, d in ref.items()}   # jours encore reductibles
    courant = list(arcs)
    depense = 0
    historique = []
    duree = cpm.duree_projet(courant)
    while True:
        crit = cpm.arcs_critiques(courant)
        ordre = cpm.ordre_topologique(courant)
        capa = {}
        for m in crit:
            k = (m["source"], m["cible"])
            # a cout egal, on prefere les taches qui ont le plus de jours reductibles
            capa[k] = (1000 - reste[k]) if reste[k] > 0 and m["duree"] > 0 else INF
        valeur, cote_source = _coupe_minimale(ordre, capa, ordre[0], ordre[-1])
        if valeur >= INF:
            break                                       # plus aucune reduction possible
        coupe = [(u, v) for (u, v) in capa if u in cote_source and v not in cote_source]
        cout = len(coupe) * cout_jour
        if depense + cout > budget:
            break
        nouveau = modifier(courant, {k: -1 for k in coupe})
        nouvelle_duree = cpm.duree_projet(nouveau)
        if nouvelle_duree >= duree:
            break                                       # securite : pas de gain reel
        for k in coupe:
            reste[k] -= 1
        depense += cout
        historique.append({"taches": coupe, "cout": cout, "duree_avant": duree,
                           "duree_apres": nouvelle_duree})
        courant, duree = nouveau, nouvelle_duree
    return courant, depense, historique
