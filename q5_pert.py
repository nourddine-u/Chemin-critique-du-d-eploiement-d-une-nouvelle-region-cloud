# Question 5 : sensibilité, hausse de 20 % des tâches de 20 jours ou plus (formule 9)
from math import sqrt
from donnees import DUREES, titre, nom
from cpm import cpm, chemins_critiques

perturbe = {a: round(d * 1.2, 1) if d >= 20 else d for a, d in DUREES.items()}
avant, apres = cpm(DUREES), cpm(perturbe)

titre("Q5 - Sensibilité +20 %")
for arc, d in DUREES.items():
    if d >= 20:
        print(f"{nom(arc)} : {d} -> {perturbe[arc]} jours")
print(f"\nDurée : {avant['duree']} -> {apres['duree']:.1f} jours (+{apres['duree'] - avant['duree']:.1f})")
for chemin in chemins_critiques(apres):
    print(f"Nouveau chemin critique ({len(chemin) - 1} tâches) :")
    for m in range(0, len(chemin), 8):
        print("  " + " -> ".join(chemin[m:m + 8]))

# Question 5 : estimation PERT, a = 0.8m, b = 1.4m (formules 10 et 11)
te = {a: (0.8 * m + 4 * m + 1.4 * m) / 6 for a, m in DUREES.items()}
variance = {a: ((1.4 * m - 0.8 * m) / 6) ** 2 for a, m in DUREES.items()}

# Question 5 : durée moyenne, écart-type et intervalles de confiance (formule 12)
chemin = next(c for c in chemins_critiques(avant) if "N04" not in c)
arcs = list(zip(chemin, chemin[1:]))
ET = sum(te[a] for a in arcs)
VT = sum(variance[a] for a in arcs)
sigma = sqrt(VT)

titre("Q5 - Estimation PERT (chemin critique par N03->N06)")
print(f"Tâches sur le chemin   : {len(arcs)}")
print(f"Durée moyenne E(T)     : {ET:.2f} jours")
print(f"CPM sur les durées te  : {cpm(te)['duree']:.2f} jours")
print(f"Variance V(T)          : {VT:.2f}")
print(f"Ecart-type             : {sigma:.2f} jours")
print(f"Intervalle à ~68 %     : [{ET - sigma:.1f} ; {ET + sigma:.1f}]")
print(f"Intervalle à ~95 %     : [{ET - 2 * sigma:.1f} ; {ET + 2 * sigma:.1f}]")
