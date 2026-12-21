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