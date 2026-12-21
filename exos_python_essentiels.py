"""
Exercices Python essentiels — Roadmap LLM, projet 0.2
=====================================================

Règles du jeu :
  1. Complète chaque fonction (remplace la ligne `raise NotImplementedError`).
  2. Lance le fichier :  python exos_python_essentiels.py
  3. Chaque exercice affiche OK, ÉCHEC (avec l'erreur) ou "pas encore fait".
  4. Cherche seul d'abord. Si tu bloques, demande quelle notion Python utiliser.

Interdit : importer des bibliothèques (sauf `math`, déjà importé).
Objectif bonus : écrire chaque fonction en 1 à 3 lignes quand c'est possible.

Les exercices 9 à 13 sont exactement les briques de makemore et de ton futur GPT.
"""

import math


# ---------------------------------------------------------------------------
# Partie 1 — Listes et chaînes
# ---------------------------------------------------------------------------

def somme_pairs(nombres):
    """Ex 1. Renvoie la somme des nombres pairs de la liste.
    somme_pairs([1, 2, 3, 4, 10]) -> 16
    """
    u=0
    for i in range(len(nombres)):
        if nombres[i]%2==0:
            u+=nombres[i]
    return u



def inverser_mots(phrase):
    """Ex 2. Inverse l'ordre des mots d'une phrase (séparés par des espaces).
    inverser_mots("le chat dort") -> "dort chat le"
    """
    L=phrase.split()
    ma_liste=[]
    for i in range(len(L)-1,-1,-1):
        ma_liste.append(L[i])
    LISTE=" ".join(ma_liste)
    return LISTE
    


def compter_mots(texte):
    """Ex 3. Renvoie un dictionnaire {mot: nombre d'apparitions}.
    Les mots sont séparés par des espaces, on ignore la casse (tout en minuscules).
    compter_mots("Le chat et le chien") -> {"le": 2, "chat": 1, "et": 1, "chien": 1}
    """
    texte_mini=texte.lower()
    L=texte_mini.split()
    compteur={}
    for mot in L:
        if mot in compteur:
            compteur[mot]+=1
        else:
            compteur[mot]=1
    return compteur


def top_k(frequences, k):
    """Ex 4. À partir d'un dictionnaire {mot: fréquence}, renvoie la liste des k mots
    les plus fréquents, du plus fréquent au moins fréquent.
    En cas d'égalité, ordre alphabétique.
    top_k({"a": 1, "b": 5, "c": 5, "d": 2}, 3) -> ["b", "c", "d"]
    """
    L=sorted(frequences, key=lambda mot: (-frequences[mot],mot))
    return L[:k]


# ---------------------------------------------------------------------------
# Partie 2 — Fonctions et idiomes Python
# ---------------------------------------------------------------------------

def produit_scalaire(u, v):
    """Ex 5. Produit scalaire de deux vecteurs (listes de même longueur).
    produit_scalaire([1, 2, 3], [4, 5, 6]) -> 32
    """
    ps=0
    i=0
    while i<len(u):
        ps+=u[i]*v[i]
        i+=1
    return ps
    


def indices_du_max(valeurs):
    """Ex 6. Renvoie la liste des indices où se trouve la valeur maximale.
    indices_du_max([3, 7, 2, 7, 1]) -> [1, 3]
    """
    L=[]
    i_max=0
    for i in range(1,len(valeurs)):
        if valeurs[i_max]<valeurs[i]:
            i_max=i
    for i in range(len(valeurs)):
        if valeurs[i_max]==valeurs[i]:
            L.append(i)
    return L


def transposer(matrice):
    """Ex 7. Transpose une matrice donnée comme liste de lignes.
    transposer([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    """
    resultat=[]
    for j in range(len(matrice[0])):
        ligne=[]
        for i in range(len(matrice)):
            ligne.append(matrice[i][j])
        resultat.append(ligne)
    return resultat
    


def produit_matriciel(A, B):
    """Ex 8. Produit de deux matrices (listes de lignes), sans bibliothèque.
    A est de taille n x m, B de taille m x p, le résultat est n x p.
    produit_matriciel([[1, 2], [3, 4]], [[5, 6], [7, 8]]) -> [[19, 22], [43, 50]]
    Indice de réflexion : l'exercice 5 et l'exercice 7 peuvent t'aider.
    """
    C=[]
    m=len(B)
    for i in range(len(A)):
        ligne=[]
        for j in range(len(B[0])):
            cij=0
            k=0
            while k<m:
                cij+=A[i][k]*B[k][j]
                k+=1
            ligne.append(cij)
        C.append(ligne)
    return C
    


# ---------------------------------------------------------------------------
# Partie 3 — Du texte aux nombres (ce que fait un modèle de langage)
# ---------------------------------------------------------------------------

def construire_vocab(texte):
    """Ex 9. Construit le vocabulaire des caractères d'un texte.
    Renvoie deux dictionnaires (stoi, itos) :
      - stoi : caractère -> entier ("string to integer")
      - itos : entier -> caractère ("integer to string")
    Les caractères distincts sont triés, puis numérotés à partir de 0.
    construire_vocab("abba c") -> ({" ": 0, "a": 1, "b": 2, "c": 3},
                                   {0: " ", 1: "a", 2: "b", 3: "c"})
    """
    raise NotImplementedError


def encoder(texte, stoi):
    """Ex 10a. Transforme un texte en liste d'entiers avec le dictionnaire stoi.
    encoder("bac", {"a": 0, "b": 1, "c": 2}) -> [1, 0, 2]
    """
    raise NotImplementedError


def decoder(indices, itos):
    """Ex 10b. Transforme une liste d'entiers en texte avec le dictionnaire itos.
    decoder([1, 0, 2], {0: "a", 1: "b", 2: "c"}) -> "bac"
    """
    raise NotImplementedError


def compter_bigrammes(mots):
    """Ex 11. Pour une liste de mots, compte toutes les paires de caractères
    consécutifs (bigrammes), en ajoutant "." au début et à la fin de chaque mot.
    Renvoie un dictionnaire {(c1, c2): nombre}.
    compter_bigrammes(["ab"]) -> {(".", "a"): 1, ("a", "b"): 1, ("b", "."): 1}
    compter_bigrammes(["aa", "a"]) -> {(".", "a"): 2, ("a", "a"): 1, ("a", "."): 2}
    """
    raise NotImplementedError


def softmax(scores):
    """Ex 12. Transforme une liste de scores en probabilités (positives, somme = 1) :
    softmax(x)_i = exp(x_i) / somme_j exp(x_j)
    Contrainte : ta fonction doit marcher même avec de très grands scores,
    par exemple softmax([1000, 1000]) -> [0.5, 0.5] (sans erreur "overflow").
    softmax([0, 0]) -> [0.5, 0.5]
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Partie 4 — Classes (avec les opérateurs, très différent de Java)
# ---------------------------------------------------------------------------

class Vecteur:
    """Ex 13. Un vecteur mathématique. Il doit permettre :
        v = Vecteur([1, 2])
        w = Vecteur([3, 4])
        v + w          -> Vecteur([4, 6])
        v * 3          -> Vecteur([3, 6])   (multiplication par un nombre)
        v.norme()      -> racine de (1² + 2²)
        v == w         -> False ; Vecteur([1, 2]) == Vecteur([1, 2]) -> True
        repr(v)        -> "Vecteur([1, 2])"
        len(v)         -> 2
    Tu devras découvrir quelles méthodes spéciales Python appelle pour +, *, ==,
    repr() et len(). C'est exactement ce mécanisme qu'utilise micrograd (phase 1).
    """

    def __init__(self, coords):
        raise NotImplementedError


# ===========================================================================
# Ne modifie pas ce qui suit : ce sont les tests.
# ===========================================================================

def _proche(a, b, tol=1e-9):
    return all(abs(x - y) < tol for x, y in zip(a, b)) and len(a) == len(b)


def _tests():
    return [
        ("Ex 1  somme_pairs", lambda: (
            somme_pairs([1, 2, 3, 4, 10]) == 16
            and somme_pairs([]) == 0
            and somme_pairs([1, 3, 5]) == 0
            and somme_pairs([-2, -3]) == -2)),
        ("Ex 2  inverser_mots", lambda: (
            inverser_mots("le chat dort") == "dort chat le"
            and inverser_mots("seul") == "seul")),
        ("Ex 3  compter_mots", lambda: (
            compter_mots("Le chat et le chien") == {"le": 2, "chat": 1, "et": 1, "chien": 1}
            and compter_mots("a A a") == {"a": 3})),
        ("Ex 4  top_k", lambda: (
            top_k({"a": 1, "b": 5, "c": 5, "d": 2}, 3) == ["b", "c", "d"]
            and top_k({"x": 1}, 1) == ["x"])),
        ("Ex 5  produit_scalaire", lambda: (
            produit_scalaire([1, 2, 3], [4, 5, 6]) == 32
            and produit_scalaire([], []) == 0)),
        ("Ex 6  indices_du_max", lambda: (
            indices_du_max([3, 7, 2, 7, 1]) == [1, 3]
            and indices_du_max([5]) == [0])),
        ("Ex 7  transposer", lambda: (
            transposer([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
            and transposer([[1]]) == [[1]])),
        ("Ex 8  produit_matriciel", lambda: (
            produit_matriciel([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
            and produit_matriciel([[1, 2, 3]], [[1], [2], [3]]) == [[14]]
            and produit_matriciel([[1], [2]], [[3, 4]]) == [[3, 4], [6, 8]])),
        ("Ex 9  construire_vocab", lambda: (
            construire_vocab("abba c") == ({" ": 0, "a": 1, "b": 2, "c": 3},
                                           {0: " ", 1: "a", 2: "b", 3: "c"}))),
        ("Ex 10 encoder / decoder", lambda: (
            encoder("bac", {"a": 0, "b": 1, "c": 2}) == [1, 0, 2]
            and decoder([1, 0, 2], {0: "a", 1: "b", 2: "c"}) == "bac"
            and decoder(encoder("hello world", construire_vocab("hello world")[0]),
                        construire_vocab("hello world")[1]) == "hello world")),
        ("Ex 11 compter_bigrammes", lambda: (
            compter_bigrammes(["ab"]) == {(".", "a"): 1, ("a", "b"): 1, ("b", "."): 1}
            and compter_bigrammes(["aa", "a"]) == {(".", "a"): 2, ("a", "a"): 1, ("a", "."): 2})),
        ("Ex 12 softmax", lambda: (
            _proche(softmax([0, 0]), [0.5, 0.5])
            and _proche(softmax([1000, 1000]), [0.5, 0.5])
            and _proche(softmax([1, 2, 3]),
                        [0.09003057317038046, 0.24472847105479764, 0.6652409557748219])
            and abs(sum(softmax([5, -3, 2.5, 0])) - 1) < 1e-9)),
        ("Ex 13 Vecteur", lambda: (
            Vecteur([1, 2]) + Vecteur([3, 4]) == Vecteur([4, 6])
            and Vecteur([1, 2]) * 3 == Vecteur([3, 6])
            and abs(Vecteur([3, 4]).norme() - 5) < 1e-9
            and not (Vecteur([1, 2]) == Vecteur([3, 4]))
            and repr(Vecteur([1, 2])) == "Vecteur([1, 2])"
            and len(Vecteur([1, 2, 3])) == 3)),
    ]


if __name__ == "__main__":
    reussis = 0
    tests = _tests()
    for nom, test in tests:
        try:
            if test():
                print(f"OK        {nom}")
                reussis += 1
            else:
                print(f"ÉCHEC     {nom} : résultat incorrect")
        except NotImplementedError:
            print(f"--        {nom} : pas encore fait")
        except Exception as e:
            print(f"ÉCHEC     {nom} : {type(e).__name__}: {e}")
    print(f"\n{reussis}/{len(tests)} exercices réussis")
