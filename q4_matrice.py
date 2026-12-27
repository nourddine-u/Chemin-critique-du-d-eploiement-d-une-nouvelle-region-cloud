# Question 4 : matrice des plus longs chemins du sous-réseau N10 à N16 (formule 8, Floyd-Warshall max)
from donnees import DUREES, titre, nom
from cpm import cpm

S = [f"N{k}" for k in range(10, 17)]
D = {(u, v): 0 if u == v else DUREES.get((u, v), float("-inf")) for u in S for v in S}

for k in S:
    for u in S:
        for v in S:
            D[u, v] = max(D[u, v], D[u, k] + D[k, v])

titre("Q4 - Plus longs chemins du sous-réseau N10 -> N16")
print(f"{'':<6}" + "".join(f"{v:>6}" for v in S))
for u in S:
    ligne = "".join(f"{'-' if D[u, v] == float('-inf') else D[u, v]:>6}" for v in S)
    print(f"{u:<6}{ligne}")

# Question 4 : marges libres utilisables pour réaffecter les équipes
taches = cpm(DUREES)["taches"]

titre("Q4 - 10 plus grandes marges libres")
print(f"{'Tâche':<11}{'ML':>5}{'MT':>5}")
for arc, t in sorted(taches.items(), key=lambda x: -x[1]["ML"])[:10]:
    print(f"{nom(arc):<11}{t['ML']:>5}{t['MT']:>5}")

pieges = [nom(a) for a, t in taches.items() if t["ML"] < t["MT"]]
print(f"\nTâches avec ML < MT : {len(pieges)}")
for k in range(0, len(pieges), 4):
    print("  " + "   ".join(pieges[k:k + 4]))
