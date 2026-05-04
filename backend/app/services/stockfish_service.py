from stockfish import Stockfish

# chemin vers le moteur Stockfish installé sur la machine
STOCKFISH_PATH = "/usr/games/stockfish"


# fonction principale : analyse une position FEN
def evaluate_position(fen: str) -> dict:


    try:
        # lancement du moteur Stockfish
        # depth = profondeur de calcul (plus haut = plus précis mais plus lent)
        sf = Stockfish(
            path=STOCKFISH_PATH,
            depth=15
        )

        # vérifie que le FEN est correct
        if not sf.is_fen_valid(fen):
            return {
                "fen": fen,
                "valid": False,
                "error": "Position FEN invalide"
            }

        # charge la position sur l’échiquier virtuel
        sf.set_fen_position(fen)

        # récupère l’évaluation moteur
        # ex : +130 = avantage blanc
        # ex : -200 = avantage noir
        # ex : mate = mat trouvé
        evaluation = sf.get_evaluation()

        # récupère le meilleur coup calculé
        best_move = sf.get_best_move()

        # réponse finale
        return {
            "fen": fen,
            "valid": True,
            "evaluation": evaluation,
            "best_move": best_move,

            # transforme le langage technique en français simple
            "explanation": _explain_evaluation(evaluation)
        }

    # si erreur globale
    except Exception as e:
        return {
            "fen": fen,
            "valid": False,
            "error": str(e)
        }


# fonction secondaire :
# traduit le résultat Stockfish en phrase compréhensible
def _explain_evaluation(evaluation: dict) -> str:

    # si Stockfish annonce un mat forcé
    if evaluation["type"] == "mate":

        moves = evaluation["value"]

        # positif = blancs matent
        if moves > 0:
            return f"Les blancs donnent mat en {moves} coups"

        # négatif = noirs matent
        else:
            return f"Les noirs donnent mat en {abs(moves)} coups"

    # sinon ce sont des centipawns
    else:
        cp = evaluation["value"]

        # positif = avantage blanc
        if cp > 100:
            return f"Avantage blanc ({cp} centipawns)"

        # négatif = avantage noir
        elif cp < -100:
            return f"Avantage noir ({abs(cp)} centipawns)"

        # proche de 0 = équilibré
        else:
            return "Position équilibrée"