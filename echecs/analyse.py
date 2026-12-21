import chess.pgn

PSEUDO = "lukar_ici"   #

nb_parties = 0
premiers_coups = {}
toutes_les_parties = []

# ===== Étape 1 : lire les parties =====
with open("parties.pgn", encoding="utf-8") as f:
    while True:
        partie = chess.pgn.read_game(f)
        if partie is None:
            break

        nb_parties += 1

        blanc = partie.headers["White"]
        noir = partie.headers["Black"]
        resultat = partie.headers["Result"]

        plateau = partie.board()
        coups = []
        for coup in partie.mainline_moves():
            coups.append(plateau.san(coup))
            plateau.push(coup)

        # Afficher la première partie
        if nb_parties == 1:
            print(f"{blanc} contre {noir} : {resultat}")
            print(" ".join(coups))

        # Compter mes premiers coups avec les blancs
        if blanc.lower() == PSEUDO.lower() and len(coups) > 0:
            premiers_coups[coups[0]] = premiers_coups.get(coups[0], 0) + 1

        toutes_les_parties.append(coups)

print(f"\nNombre de parties : {nb_parties}")
print("Mes premiers coups avec les blancs :")
for c, n in sorted(premiers_coups.items(), key=lambda x: x[1], reverse=True):
    print(f"  {c} : {n}")

# ===== Étape 2 : vocabulaire =====
tous_les_coups = set()
for coups in toutes_les_parties:
    tous_les_coups.update(coups)

vocab = ["."] + sorted(tous_les_coups)   # "." = début ou fin de partie
print(f"\nTaille du vocabulaire : {len(vocab)}")

stoi = {coup: i for i, coup in enumerate(vocab)}   # coup -> numéro
itos = {i: coup for i, coup in enumerate(vocab)}   # numéro -> coup

premiere = toutes_les_parties[0]
encodee = [stoi[c] for c in premiere]
decodee = [itos[n] for n in encodee]
print("Début de la première partie encodée :", encodee[:10])
print("Décodage correct :", decodee == premiere)

# ===== Étape 3 : compter quel coup suit quel coup =====
import numpy as np

V = len(vocab)
N = np.zeros((V, V), dtype=np.int32)   # tableau V x V rempli de 0

for coups in toutes_les_parties:
    if len(coups) == 0:                # on ignore les parties sans coup
        continue
    sequence = ["."] + coups + ["."]   # "." marque le début et la fin
    for c1, c2 in zip(sequence, sequence[1:]):
        N[stoi[c1], stoi[c2]] += 1     # c1 a été suivi de c2 : +1 dans la case

print(f"\nTransitions comptées : {N.sum()}")
print(f"Cases non vides : {np.count_nonzero(N)} sur {N.size}"
      f" ({100 * np.count_nonzero(N) / N.size:.2f} %)")

# Les coups qui suivent le plus souvent e4
ligne = N[stoi["e4"]]
print("Après e4, on a joué :")
for i in np.argsort(ligne)[::-1][:5]:   # les 5 plus grandes valeurs
    if ligne[i] > 0:
        print(f"  {itos[i]} : {ligne[i]} fois")

# ===== Étape 4 : transformer les comptes en probabilités =====
alpha = 0.01                            # lissage, voir l'explication
P = (N + alpha) / (N + alpha).sum(axis=1, keepdims=True)

print("\nChaque ligne somme à 1 :", np.allclose(P.sum(axis=1), 1))
print(f"Probabilité de e5 après e4 : {P[stoi['e4'], stoi['e5']]:.2f}")

# ===== Étape 5 : générer des ouvertures =====
import chess

rng = np.random.default_rng(42)   # générateur aléatoire (42 = résultats reproductibles)

def generer(nb_coups_max=20):
    """Le modèle invente une ouverture, coup par coup."""
    coups = []
    i = stoi["."]                          # on part du début de partie
    for _ in range(nb_coups_max):
        i = rng.choice(V, p=P[i])          # tire le coup suivant selon les probabilités de la ligne i
        if i == stoi["."]:                 # le modèle a choisi "fin de partie"
            break
        coups.append(itos[i])
    return coups

def nb_coups_legaux(coups):
    """Joue les coups sur un vrai échiquier, et s'arrête au premier coup illégal."""
    plateau = chess.Board()
    for n, c in enumerate(coups):
        try:
            plateau.push_san(c)            # essaie de jouer le coup
        except ValueError:                 # coup illégal : python-chess lève une erreur
            return n
    return len(coups)

print("\nOuvertures inventées par le modèle :")
for _ in range(5):
    ouverture = generer()
    n = nb_coups_legaux(ouverture)
    print(f"  {' '.join(ouverture)}")
    print(f"    -> {n} coups légaux avant le premier coup illégal")

# ===== Étape 6 : la perte =====
somme_log = 0.0
nb = 0
for coups in toutes_les_parties:
    if len(coups) == 0:
        continue
    sequence = ["."] + coups + ["."]
    for c1, c2 in zip(sequence, sequence[1:]):
        p = P[stoi[c1], stoi[c2]]      # probabilité que le modèle donnait au vrai coup
        somme_log += np.log(p)
        nb += 1

perte = -somme_log / nb
print(f"\nPerte moyenne du modèle : {perte:.3f}")
print(f"Perplexité : {np.exp(perte):.1f}")
print(f"Perte d'un modèle qui joue au hasard : {np.log(V):.3f}")

# ===== Étape 6 bis : entraînement / test =====
def construire_P(parties, alpha):
    """Construit la matrice de probabilités à partir d'une liste de parties."""
    N = np.zeros((V, V))
    for coups in parties:
        if len(coups) == 0:
            continue
        sequence = ["."] + coups + ["."]
        for c1, c2 in zip(sequence, sequence[1:]):
            N[stoi[c1], stoi[c2]] += 1
    return (N + alpha) / (N + alpha).sum(axis=1, keepdims=True)

def calculer_perte(parties, P):
    """Perte moyenne du modèle P sur une liste de parties."""
    somme_log = 0.0
    nb = 0
    for coups in parties:
        if len(coups) == 0:
            continue
        sequence = ["."] + coups + ["."]
        for c1, c2 in zip(sequence, sequence[1:]):
            somme_log += np.log(P[stoi[c1], stoi[c2]])
            nb += 1
    return -somme_log / nb

entrainement = toutes_les_parties[:-10]   # toutes sauf les 10 dernières
test = toutes_les_parties[-10:]           # les 10 dernières, jamais vues par le modèle

print("\n alpha  | perte entraînement | perte test")
for alpha in [1, 0.1, 0.01, 0.001, 0.0001]:
    P_ent = construire_P(entrainement, alpha)
    print(f" {alpha:<6} | {calculer_perte(entrainement, P_ent):^18.3f} | {calculer_perte(test, P_ent):^10.3f}")