# Roadmap LLM

Mon parcours pour comprendre et construire des modèles de langage, projet par projet.

## Environnement
- Windows 11, Python 3.12, PyTorch 2.15 (CUDA 13.2)
- GPU : NVIDIA RTX 5060 Laptop (8 Go)

## Projets
- [x] Environnement Python + PyTorch avec GPU
- [x] Échecs v1 : modèle de bigrammes sur mes parties chess.com
- [ ] micrograd (rétropropagation codée à la main)
- [ ] Échecs v2 : réseau de neurones avec PyTorch

---

## Projet échecs v1 : un modèle de bigrammes

**Objectif** : traiter une partie d'échecs comme une phrase, dont chaque coup est un mot, et construire un modèle qui prédit le coup suivant à partir du coup précédent.

**Données** : 72 de mes parties chess.com (format PGN), lues avec la bibliothèque `python-chess`.

**Méthode** (code : `echecs/analyse.py`)
1. Extraction des coups de chaque partie, en notation algébrique (`e4`, `Nf3`, `O-O`…).
2. Vocabulaire : 874 coups distincts, plus un token `.` qui marque le début et la fin d'une partie.
3. Matrice de comptage 874 × 874 : combien de fois chaque coup a été suivi de chaque autre.
4. Probabilités : normalisation de chaque ligne, avec un lissage `alpha`.
5. Génération d'ouvertures, avec vérification de la légalité des coups grâce à `python-chess`.
6. Évaluation : perte moyenne (log-vraisemblance négative) sur des parties d'entraînement et de test.

**Résultats**

Seulement 0,53 % des 763 876 cases de la matrice sont remplies.

Exemple d'ouverture générée : `e4 c6 d4 d5 Kb1 g5 …` (4 coups légaux, puis un coup illégal). Le modèle reproduit mon début de partie favori, puis déraille.

Perte selon le lissage (62 parties d'entraînement, 10 parties de test, modèle aléatoire : 6,773) :

| alpha  | Perte entraînement | Perte test |
|--------|--------------------|------------|
| 1      | 5,867              | 6,235      |
| 0,1    | 4,236              | **5,784**  |
| 0,01   | 2,773              | 5,899      |
| 0,001  | 2,168              | 6,835      |
| 0,0001 | 2,048              | 8,155      |

**Conclusions**
- **Surapprentissage** : plus le lissage est faible, plus la perte d'entraînement baisse, mais la perte de test remonte jusqu'à dépasser celle d'un modèle aléatoire. Le meilleur réglage sur le test est `alpha = 0,1`.
- **Données trop rares** : avec 874 coups possibles, 72 parties ne couvrent qu'une infime partie des enchaînements.
- **Pas de lien entre coups proches** : `Nf3` et `Nc3` sont totalement indépendants pour le modèle. Des *embeddings* permettraient de partager l'information.
- **Pas de mémoire** : le modèle ne voit que le coup précédent, pas la position. D'où des coups illégaux dès le 3e à 5e coup. Un transformer, qui voit toute la partie, est la suite logique.

**Prochaine étape** : remplacer la matrice de comptage par un réseau de neurones entraîné avec PyTorch, sur davantage de parties.