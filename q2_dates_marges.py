# Question 2 : début au plus tôt, début au plus tard, marges et tâches critiques
from donnees import DUREES, titre, nom
from cpm import cpm

r = cpm(DUREES)

titre("Q2 - Dates et marges des 56 tâches  (* = critique)")
print(f"{'Tâche':<11}{'Durée':>6}{'ES':>6}{'LS':>6}{'MT':>6}{'ML':>6}")
for arc, t in r["taches"].items():
    etoile = " *" if t["MT"] == 0 else ""
    print(f"{nom(arc):<11}{t['duree']:>6}{t['ES']:>6}{t['LS']:>6}{t['MT']:>6}{t['ML']:>6}{etoile}")

titre("Q2 - Tâches critiques")
print(f"Nombre : {len(r['critiques'])}")
for k in range(0, len(r["critiques"]), 4):
    print("  " + "   ".join(nom(a) for a in r["critiques"][k:k + 4]))
