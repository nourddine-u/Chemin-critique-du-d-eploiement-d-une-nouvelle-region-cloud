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
| `main.py` | Questions 1 et 2 : vérification du graphe, chemin critique, marges |
| `results/marges.csv` | Tableau des marges des 56 tâches (généré par `main.py`) |

## Utilisation

```
python3 main.py
```

Python 3 suffit : aucune bibliothèque externe n'est nécessaire.

## Résultats (questions 1 et 2)

- Graphe sans circuit, un seul sommet de début (N01) et un seul de fin (N30).
- Durée minimale du projet : **202 jours ouvrés**.
- 24 tâches critiques sur 56.
