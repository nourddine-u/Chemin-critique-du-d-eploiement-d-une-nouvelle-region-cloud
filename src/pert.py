"""Estimation PERT : durees optimiste (a), probable (m) et pessimiste (b)."""
import math

from . import cpm


def esperance(a, m, b):
    return (a + 4 * m + b) / 6


def variance(a, b):
    return ((b - a) / 6) ** 2


def estimer(arcs, coef_a=0.8, coef_b=1.3):
    """Pour chaque tache : m = duree de l'enonce, a = coef_a * m, b = coef_b * m.

    Retourne la liste des taches (avec E et variance) et le projet recalcule avec
    les durees esperees.
    """
    taches = []
    arcs_pert = []
    for s, c, m in arcs:
        a, b = coef_a * m, coef_b * m
        e = esperance(a, m, b)
        taches.append({"tache": f"{s}->{c}", "a": a, "m": m, "b": b,
                       "E": e, "var": variance(a, b)})
        arcs_pert.append((s, c, e))
    return taches, arcs_pert


def loi_du_chemin(taches, chemin):
    """Esperance, variance et ecart-type d'un chemin (liste de noeuds)."""
    par_nom = {t["tache"]: t for t in taches}
    esp = var = 0.0
    for u, v in zip(chemin, chemin[1:]):
        t = par_nom[f"{u}->{v}"]
        esp += t["E"]
        var += t["var"]
    return esp, var, math.sqrt(var)


def proba_finir_avant(esp, ecart_type, date):
    """P(duree <= date) avec l'approximation normale."""
    z = (date - esp) / ecart_type
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))
