# Question 1 : acyclicité, ordre topologique, durée minimale et chemins critiques
import networkx as nx
from donnees import DUREES, construire_graphe, titre
from cpm import cpm, chemins_critiques

G = construire_graphe(DUREES)
r = cpm(DUREES)

titre("Q1 - Tri topologique (Kahn)")
print(f"Sommets : {G.number_of_nodes()}   Arcs : {G.number_of_edges()}")
print(f"Graphe sans circuit : {nx.is_directed_acyclic_graph(G)}")
print("Ordre topologique :")
for k in range(0, len(r["ordre"]), 10):
    print("  " + " ".join(r["ordre"][k:k + 10]))

titre("Q1 - Plus long chemin N01 -> N30")
print(f"Durée minimale du projet : {r['duree']} jours ouvrés")
print(f"Vérification NetworkX    : {nx.dag_longest_path_length(G, weight='duree')} jours")
for k, chemin in enumerate(chemins_critiques(r), 1):
    print(f"\nChemin critique {k} ({len(chemin) - 1} tâches) :")
    for m in range(0, len(chemin), 8):
        print("  " + " -> ".join(chemin[m:m + 8]))
