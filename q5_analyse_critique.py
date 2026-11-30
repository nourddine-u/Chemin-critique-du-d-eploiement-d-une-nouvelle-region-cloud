"""Question 5 : hausse de 20 % des durees les plus longues et estimation PERT."""
import os

from src import cpm, pert

ICI = os.path.dirname(os.path.abspath(__file__))
arcs = cpm.charger_taches(os.path.join(ICI, "data", "taches.csv"))
SEUIL = 17            # "durees les plus longues" : taches de 17 jours ou plus (11 taches)
lignes = ["indicateur;valeur"]

# --- 1. Hausse de 20 % des durees les plus longues -------------------------------
# Calcul en dixiemes de jour (entiers) pour eviter les erreurs d'arrondi.
longues = [(s, c, d) for s, c, d in arcs if d >= SEUIL]
print(f"Taches de {SEUIL} jours ou plus : {len(longues)}")
dix = [(s, c, d * 12 if d >= SEUIL else d * 10) for s, c, d in arcs]
base_crit = {(m["source"], m["cible"]) for m in cpm.arcs_critiques(arcs)}
crit_dix = {(m["source"], m["cible"]) for m in cpm.arcs_critiques(dix)}
duree_dix = cpm.duree_projet(dix) / 10
print(f"Duree apres +20 % : {duree_dix:.1f} jours (reference {cpm.duree_projet(arcs)})")
print("Devient critique :", sorted(crit_dix - base_crit))
print("N'est plus critique :", sorted(base_crit - crit_dix))
lignes += [f"taches_de_{SEUIL}_jours_ou_plus;{len(longues)}",
           f"duree_apres_hausse_20pc;{duree_dix:.1f}",
           f"taches_critiques_apres;{len(crit_dix)}"]

# --- 2. Estimation PERT -----------------------------------------------------------
taches, arcs_pert = pert.estimer(arcs, coef_a=0.8, coef_b=1.3)
E_pert = cpm.duree_projet(arcs_pert)
print(f"\nPERT : duree esperee du projet (chemin le plus long en E) = {E_pert:.2f} jours")
chemins = cpm.chemins_critiques(arcs)
lignes.append(f"duree_pert_esperee;{E_pert:.2f}")
for i, ch in enumerate(chemins, 1):
    esp, var, sigma = pert.loi_du_chemin(taches, ch)
    print(f"Chemin critique {i} : E = {esp:.2f} j, variance = {var:.2f}, ecart-type = {sigma:.2f} j")
    for date in (202, 210):
        print(f"   P(duree <= {date} j) = {pert.proba_finir_avant(esp, sigma, date):.1%}")
    print(f"   Date tenue avec 95 % de chance : {esp + 1.645 * sigma:.1f} j")
    lignes += [f"chemin{i}_E;{esp:.2f}", f"chemin{i}_variance;{var:.2f}",
               f"chemin{i}_ecart_type;{sigma:.2f}",
               f"chemin{i}_P(<=202);{pert.proba_finir_avant(esp, sigma, 202):.3f}",
               f"chemin{i}_P(<=210);{pert.proba_finir_avant(esp, sigma, 210):.3f}",
               f"chemin{i}_date_95pc;{esp + 1.645 * sigma:.1f}"]

print("\nExemple de taches (a, m, b, E, variance) :")
for t in taches[:3] + [t for t in taches if t["tache"] == "N11->N13"]:
    print(f"  {t['tache']}: a={t['a']:.1f} m={t['m']} b={t['b']:.1f} "
          f"E={t['E']:.2f} var={t['var']:.2f}")

os.makedirs(os.path.join(ICI, "results"), exist_ok=True)
with open(os.path.join(ICI, "results", "analyse_critique.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(lignes) + "\n")
