"""Question 4 : plus longs chemins dans un sous-reseau (N03 a N08) et marges libres."""
import os

from src import cpm

ICI = os.path.dirname(os.path.abspath(__file__))
arcs = cpm.charger_taches(os.path.join(ICI, "data", "taches.csv"))
SOUS_RESEAU = ["N03", "N04", "N05", "N06", "N07", "N08"]

internes = [(s, c, d) for s, c, d in arcs if s in SOUS_RESEAU and c in SOUS_RESEAU]
print("Taches du sous-reseau :", ", ".join(f"{s}->{c} ({d})" for s, c, d in internes))

mat = cpm.plus_longs_chemins(internes, SOUS_RESEAU)
print("\nMatrice des plus longs chemins (jours ; - = aucun chemin)")
print("      " + "".join(f"{n:>6}" for n in SOUS_RESEAU))
lignes = ["de;" + ";".join(SOUS_RESEAU)]
for o in SOUS_RESEAU:
    vals = ["-" if mat[o][n] is None or (o != n and mat[o][n] == 0) else str(mat[o][n])
            for n in SOUS_RESEAU]
    print(f"{o:<6}" + "".join(f"{v:>6}" for v in vals))
    lignes.append(o + ";" + ";".join(vals))

print("\nMarges des taches du sous-reseau (calculees sur le projet complet)")
marges = {(m["source"], m["cible"]): m for m in cpm.marges(arcs)}
lignes += ["", "tache;duree;marge_totale;marge_libre"]
for s, c, d in internes:
    m = marges[(s, c)]
    print(f"  {s}->{c:<4} duree {d:>2}  marge totale {m['marge_totale']:>2}  "
          f"marge libre {m['marge_libre']:>2}")
    lignes.append(f"{s}->{c};{d};{m['marge_totale']};{m['marge_libre']}")

os.makedirs(os.path.join(ICI, "results"), exist_ok=True)
with open(os.path.join(ICI, "results", "sous_reseau.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(lignes) + "\n")
