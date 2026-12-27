# Données du projet : 56 tâches (arcs) entre les jalons N01 et N30, durées en jours ouvrés
import networkx as nx

TEXTE = """
1-2:8 2-3:7 3-4:4 3-6:21 3-7:16 3-8:19 4-5:7 4-6:17 5-6:3 5-7:16 5-8:13 6-7:9 6-11:18 7-8:6
7-12:12 8-9:9 9-10:6 10-11:3 10-12:13 10-13:8 10-14:16 11-12:5 11-13:23 12-13:8 12-15:14 13-14:2
13-16:11 14-15:6 14-16:17 15-16:7 15-20:20 16-17:7 16-18:18 17-18:7 18-19:8 18-23:11 19-20:3
19-23:9 20-21:2 20-25:10 21-22:2 22-23:5 22-24:15 22-25:14 23-24:4 23-27:20 24-25:4 24-28:11
24-29:8 25-26:5 26-27:3 27-28:8 27-30:21 28-29:6 28-30:23 29-30:5
"""


def noeud(n):
    return f"N{int(n):02d}"


DUREES = {}
for element in TEXTE.split():
    arc, duree = element.split(":")
    i, j = arc.split("-")
    DUREES[(noeud(i), noeud(j))] = int(duree)

DEBUT, FIN = "N01", "N30"
COUT_PAR_JOUR = 1500


def construire_graphe(durees):
    G = nx.DiGraph()
    for (i, j), d in durees.items():
        G.add_edge(i, j, duree=d)
    return G


def titre(texte):
    print("\n" + "=" * 70 + f"\n{texte}\n" + "=" * 70)


def nom(arc):
    return f"{arc[0]}->{arc[1]}"
