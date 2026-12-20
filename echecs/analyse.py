import chess.pgn

PSEUDO = "lukar_ici"     # remplace par ton pseudo chess.com

nb_parties = 0
premiers_coups = {}       # rempli au fur et à mesure, ex. {"e4": 57, "d4": 12}

with open("parties.pgn", encoding="utf-8") as f:
    while True:
        partie = chess.pgn.read_game(f)
        if partie is None:      # plus de parties : on sort de la boucle
            break
        nb_parties+=1

        # --- A. Compter les parties ---
        # À TOI : ajoute 1 à nb_parties

        # Les infos de la partie (déjà fait pour toi)
        blanc = partie.headers["White"]
        noir = partie.headers["Black"]
        resultat = partie.headers["Result"]

        plateau = partie.board()
        coups = []
        for coup in partie.mainline_moves():
            coups.append(plateau.san(coup))
            plateau.push(coup)

        if nb_parties==1:
            print(f"{blanc} contre {noir}",resultat,"".join(coups))
        # --- B. Afficher la première partie ---
        # À TOI : si c'est la première partie, affiche les joueurs, le résultat et les coups
        if blanc.lower()==PSEUDO.lower() and len(coups)!=0:
            premiers_coups[coups[0]]=premiers_coups.get(coups[0],0) + 1        # --- C. Compter tes premiers coups avec les blancs ---
        # À TOI : si TU avais les blancs ET que la partie contient au moins un coup,
        #         ajoute 1 au compteur de son premier coup dans premiers_coups

# --- D. Le bilan (déjà fait pour toi) ---
print(f"\nNombre de parties : {nb_parties}")
print("Tes premiers coups avec les blancs :")
for c, n in sorted(premiers_coups.items(), key=lambda x: x[1], reverse=True):
    print(f"  {c} : {n}")