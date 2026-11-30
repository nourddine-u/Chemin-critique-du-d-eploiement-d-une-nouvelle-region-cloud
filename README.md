# Projet 16 : chemin critique du déploiement d'une nouvelle région cloud

Module Recherche Opérationnelle, ENSAM Casablanca, filière CSCC (2026-2027).
Groupe : NOUREDDINE ZAI, SALAHEDDINE BELKHAYAT, OTHMANE BENAAOUINATE.
Encadrant : Pr. Abdessamad KAMOUSS.

Le projet est modélisé par un graphe orienté pondéré G = (S, A, P) :
30 sommets (N01 à N30), 56 arcs (les tâches), durées en jours ouvrés.

## Organisation

| Fichier | Rôle |
| --- | --- |
| `data/taches.csv` | Les 56 tâches de l'énoncé (source, cible, durée) |
| `src/cpm.py` | Ordre topologique, dates au plus tôt et au plus tard, marges, chemins critiques |
| `src/scenarios.py` | Retard sur une tâche, réduction de durée sous budget (coupe minimale) |
| `src/pert.py` | Estimation PERT (espérance, variance, probabilité) |
| `main.py` | Questions 1 et 2 : vérification du graphe, chemin critique, marges |
| `q3_tests_conformite.py` | Question 3 : échec des tests (cas A, B, C, D) et réduction sous budget |
| `q4_sous_reseau.py` | Question 4 : plus longs chemins du sous-réseau N03 à N08, marges libres |
| `q5_analyse_critique.py` | Question 5 : hausse de 20 % des durées les plus longues, PERT |
| `results/` | Résultats générés par les scripts (fichiers CSV) |

## Utilisation

```
python3 main.py
python3 q3_tests_conformite.py
python3 q4_sous_reseau.py
python3 q5_analyse_critique.py
```

Python 3 suffit : aucune bibliothèque externe n'est nécessaire.

## Résultats (questions 1 et 2)

- Graphe sans circuit, un seul sommet de début (N01) et un seul de fin (N30).
- Durée minimale du projet : **202 jours ouvrés**.
- 24 tâches critiques sur 56.

## Hypothèses (questions 3 à 5)

- Tests de conformité : retard sur N28→N30 (cas A), sur N27→N30 (cas B et C), ou sur N28→N29 et N29→N30 (cas D).
- Réduction de durée : 1 500 € par jour gagné, budget total de 15 000 €, réduction maximale de 20 % de la durée de l'énoncé pour chaque tâche.
- Hausse de 20 % : appliquée aux 11 tâches de 17 jours ou plus.
- PERT : m = durée de l'énoncé, a = 0,8 m, b = 1,3 m.
