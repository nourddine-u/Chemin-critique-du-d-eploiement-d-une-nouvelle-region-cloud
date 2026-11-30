"""Question 3 : echec des tests de conformite et reduction de duree sous budget."""
import os

from src import cpm, scenarios

ICI = os.path.dirname(os.path.abspath(__file__))
arcs = cpm.charger_taches(os.path.join(ICI, "data", "taches.csv"))
BUDGET, COUT_JOUR, TAUX_MAX = 15000, 1500, 0.20     # hypotheses du rapport

base = scenarios.resume(arcs)
print(f"Reference : {base['duree']} jours, {len(base['taches_critiques'])} taches critiques")

CAS = {
    "A (tache critique N28->N30, +5 j)":            {("N28", "N30"): 5},
    "B (non critique N27->N30, +6 j)":              {("N27", "N30"): 6},
    "C (non critique N27->N30, +15 j)":             {("N27", "N30"): 15},
    "D1 (N28->N29 +7 j et N29->N30 +4 j)":          {("N28", "N29"): 7, ("N29", "N30"): 4},
    "D2 (N28->N29 +12 j et N29->N30 +8 j)":         {("N28", "N29"): 12, ("N29", "N30"): 8},
}
sortie = ["cas;duree;chemin_critique_change;taches_critiques_en_plus;taches_critiques_en_moins"]
resultats = {}
for nom, chg in CAS.items():
    nouv = scenarios.modifier(arcs, chg)
    r = scenarios.resume(nouv)
    resultats[nom] = nouv
    plus = sorted(set(r["taches_critiques"]) - set(base["taches_critiques"]))
    moins = sorted(set(base["taches_critiques"]) - set(r["taches_critiques"]))
    change = "oui" if (plus or moins) else "non"
    print(f"\nCas {nom}\n  duree : {r['duree']} jours ({r['duree'] - base['duree']:+d})"
          f"\n  chemin critique modifie : {change}")
    if plus:
        print("  devient critique :", ", ".join(f"{u}->{v}" for u, v in plus))
    if moins:
        print("  n'est plus critique :", ", ".join(f"{u}->{v}" for u, v in moins))
    sortie.append(f"{nom};{r['duree']};{change};"
                  f"{' '.join(f'{u}->{v}' for u, v in plus)};"
                  f"{' '.join(f'{u}->{v}' for u, v in moins)}")

print("\n--- Reduction de duree sous budget "
      f"({COUT_JOUR} euros par jour gagne, budget {BUDGET} euros, "
      f"reduction max {int(TAUX_MAX * 100)} % par tache) ---")
for nom in ("A (tache critique N28->N30, +5 j)", "C (non critique N27->N30, +15 j)"):
    nouv, depense, hist = scenarios.reduction_sous_budget(
        resultats[nom], BUDGET, COUT_JOUR, TAUX_MAX, reference=arcs)
    print(f"\nCas {nom} : {hist[0]['duree_avant']} -> {hist[-1]['duree_apres']} jours, "
          f"{depense} euros depenses")
    cumul = {}
    for h in hist:
        for k in h["taches"]:
            cumul[k] = cumul.get(k, 0) + 1
    for (u, v), j in sorted(cumul.items()):
        print(f"  {u}->{v} : -{j} jour(s)")
    print("  verification par recalcul complet :", cpm.duree_projet(nouv), "jours")
    sortie.append(f"reduction {nom};{hist[-1]['duree_apres']};depense {depense};"
                  + " ".join(f"{u}->{v}:-{j}" for (u, v), j in sorted(cumul.items())) + ";")

print("\n--- Retrouver la date de reference (202 jours) avec le moins d'argent ---")
nouv, depense, hist = scenarios.reduction_sous_budget(
    resultats["A (tache critique N28->N30, +5 j)"], 7500, COUT_JOUR, TAUX_MAX, reference=arcs)
print(f"Cas A : 207 -> {cpm.duree_projet(nouv)} jours pour {depense} euros")
sortie.append(f"retour a la reference cas A;{cpm.duree_projet(nouv)};depense {depense};;")

os.makedirs(os.path.join(ICI, "results"), exist_ok=True)
with open(os.path.join(ICI, "results", "scenarios.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(sortie) + "\n")
