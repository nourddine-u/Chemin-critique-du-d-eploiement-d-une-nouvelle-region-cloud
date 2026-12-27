# Question 3 : scénario d'échec des tests (durées doublées) et réduction au coût minimal
import networkx as nx
from donnees import DUREES, COUT_PAR_JOUR, DEBUT, FIN, construire_graphe, titre, nom
from cpm import cpm

BUDGET_PLAFOND = 15000
TESTS = [("N22", "N24"), ("N23", "N24"), ("N24", "N25")]

scenario = dict(DUREES)
for arc in TESTS:
    scenario[arc] *= 2

avant, apres = cpm(DUREES), cpm(scenario)

titre("Q3 - Echec des tests de conformité")
for arc in TESTS:
    print(f"{nom(arc)} : {DUREES[arc]} -> {scenario[arc]} jours")
print(f"Nouvelle durée : {apres['duree']} jours (retard : {apres['duree'] - avant['duree']} jours)")
print(f"Chemin critique modifié : {set(avant['critiques']) != set(apres['critiques'])}")


# Question 3 : algorithme de crashing (coupe minimale du graphe critique, 1 jour à la fois)
def crashing(durees, cible, budget=None):
    d = dict(durees)
    reductions, cout = {}, 0
    while cpm(d)["duree"] > cible:
        G = construire_graphe({a: d[a] for a in cpm(d)["critiques"]})
        for i, j in G.edges:
            G[i][j]["capacite"] = 1 if d[i, j] > 1 else float("inf")
        k, (S, T) = nx.minimum_cut(G, DEBUT, FIN, capacity="capacite")
        coupe = [(i, j) for i, j in G.edges if i in S and j in T]
        if budget is not None and cout + k * COUT_PAR_JOUR > budget:
            break
        for arc in coupe:
            d[arc] -= 1
            reductions[arc] = reductions.get(arc, 0) + 1
        cout += k * COUT_PAR_JOUR
    return cpm(d)["duree"], cout, reductions


def afficher(libelle, duree, cout, reductions):
    print(f"\n{libelle}")
    for arc, j in reductions.items():
        print(f"  {nom(arc)} : -{j} jours ({j * COUT_PAR_JOUR} EUR)")
    print(f"  Durée obtenue : {duree} jours | Coût total : {cout} EUR")


titre("Q3 - Crashing optimal (algorithme)")
afficher("Retour à la durée initiale :", *crashing(scenario, avant["duree"]))
afficher(f"Budget plafonné à {BUDGET_PLAFOND} EUR :", *crashing(scenario, avant["duree"], BUDGET_PLAFOND))


# Question 3 : vérification des plans proposés dans le compte rendu (formule 7)
def evaluer(reductions):
    d = dict(scenario)
    for arc, j in reductions.items():
        d[arc] -= j
    return cpm(d)["duree"], COUT_PAR_JOUR * sum(reductions.values()), reductions


titre("Q3 - Vérification des plans du compte rendu")
afficher("Option A (tronc commun) :", *evaluer({("N11", "N13"): 5, ("N28", "N30"): 10, ("N22", "N24"): 4}))
afficher("Option B (tâches de tests) :", *evaluer({("N22", "N24"): 15, ("N24", "N25"): 4}))
afficher("Plan budget 15000 EUR :", *evaluer({("N28", "N30"): 10}))
