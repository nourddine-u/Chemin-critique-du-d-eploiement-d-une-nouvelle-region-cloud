"""Projet 16 : chemin critique du deploiement d'une nouvelle region cloud.

Questions 1 et 2 : verification du graphe, ordre topologique, chemin critique, marges.
Usage : python3 main.py
"""
import csv
import os

from src import cpm

ICI = os.path.dirname(os.path.abspath(__file__))
arcs = cpm.charger_taches(os.path.join(ICI, "data", "taches.csv"))

print(f"Nombre de sommets : {len(cpm.sommets(arcs))}")
print(f"Nombre d'arcs     : {len(arcs)}")

ordre = cpm.ordre_topologique(arcs)  # leve une erreur s'il existe un circuit
print("Graphe sans circuit : oui")
print("Ordre topologique   :", " ".join(ordre))

E, L, _ = cpm.dates(arcs)
print(f"\nDuree minimale du projet : {E[ordre[-1]]} jours ouvres")

critiques = cpm.arcs_critiques(arcs)
print(f"Taches critiques : {len(critiques)} sur {len(arcs)}")
for i, ch in enumerate(cpm.chemins_critiques(arcs), 1):
    print(f"Chemin critique {i} : " + " -> ".join(ch))

print("\nTache        duree  debut_tot  debut_tard  marge_totale  marge_libre")
tab = cpm.marges(arcs)
for m in tab:
    print(f"{m['tache']:<12} {m['duree']:>5}  {m['debut_tot']:>9}  {m['debut_tard']:>10}  "
          f"{m['marge_totale']:>12}  {m['marge_libre']:>11}")

os.makedirs(os.path.join(ICI, "results"), exist_ok=True)
with open(os.path.join(ICI, "results", "marges.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(tab[0].keys()))
    w.writeheader()
    w.writerows(tab)
print("\nResultats ecrits dans results/marges.csv")
