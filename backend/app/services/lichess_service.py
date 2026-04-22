import httpx
import os

# URL de l'API Lichess explorer
LICHESS_API_URL = "https://explorer.lichess.ovh/lichess"

# récupère le token depuis le fichier .env si présent
LICHESS_TOKEN = os.getenv("LICHESS_TOKEN", "")


# fonction principale : récupère les coups théoriques d'une position
async def get_theoretical_moves(fen: str) -> dict:

    try:
        # headers envoyés à l'API
        headers = {
            "Accept": "application/json"
        }

        # ajoute le token seulement si existant
        if LICHESS_TOKEN:
            headers["Authorization"] = f"Bearer {LICHESS_TOKEN}"

        # client HTTP async avec timeout 10 sec
        async with httpx.AsyncClient(timeout=10.0) as client:

            # appel GET vers Lichess
            response = await client.get(
                LICHESS_API_URL,
                params={
                    # position échiquier
                    "fen": fen,

                    # parties joueurs forts
                    "ratings": "2200,2500",

                    # cadence filtrée
                    "speeds": "classical,rapid"
                },
                headers=headers
            )

            # erreur si code HTTP 404/500/etc
            response.raise_for_status()

            # si réponse vide
            if not response.content:
                return {
                    "fen": fen,
                    "source": "lichess",
                    "theoretical": False,
                    "moves": [],
                    "error": "Réponse vide"
                }

            # transforme JSON en dict python
            try:
                data = response.json()

            except ValueError:
                return {
                    "fen": fen,
                    "source": "lichess",
                    "theoretical": False,
                    "moves": [],
                    "error": "JSON invalide"
                }

            # sécurité si moves absent
            if "moves" not in data:
                return {
                    "fen": fen,
                    "source": "lichess",
                    "theoretical": False,
                    "moves": [],
                    "error": "Clé moves absente"
                }

            # liste finale des coups
            moves = []

            # boucle sur chaque coup retourné
            for move in data["moves"]:

                try:
                    moves.append({

                        # coup en notation standard
                        "move": move["san"],

                        # nb total parties
                        "games_played":
                            move["white"] +
                            move["draws"] +
                            move["black"],

                        # statistiques
                        "white_wins": move["white"],
                        "draws": move["draws"],
                        "black_wins": move["black"],
                    })

                # si donnée cassée on ignore
                except KeyError:
                    continue

            # retour final
            return {
                "fen": fen,
                "source": "lichess",
                "theoretical": len(moves) > 0,
                "moves": moves
            }

    # si Lichess répond trop lentement
    except httpx.TimeoutException:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": "Timeout"
        }

    # si erreur HTTP
    except httpx.HTTPStatusError as e:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": f"Erreur HTTP {e.response.status_code}"
        }

    # autre erreur réseau
    except httpx.HTTPError as e:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": f"Erreur réseau : {str(e)}"
        }