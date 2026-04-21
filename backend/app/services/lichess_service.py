import httpx
import os

LICHESS_API_URL = "https://explorer.lichess.ovh/lichess"
LICHESS_TOKEN = os.getenv("LICHESS_TOKEN", "")

async def get_theoretical_moves(fen: str) -> dict:
    try:
        headers = {"Accept": "application/json"}
        if LICHESS_TOKEN:
            headers["Authorization"] = f"Bearer {LICHESS_TOKEN}"

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                LICHESS_API_URL,
                params={
                    "fen": fen,
                    "ratings": "2200,2500",
                    "speeds": "classical,rapid"
                },
                headers=headers
            )
            response.raise_for_status()

            if not response.content:
                return {
                    "fen": fen,
                    "source": "lichess",
                    "theoretical": False,
                    "moves": [],
                    "error": "Réponse vide"
                }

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

            if "moves" not in data:
                return {
                    "fen": fen,
                    "source": "lichess",
                    "theoretical": False,
                    "moves": [],
                    "error": "Clé 'moves' absente"
                }

            moves = []
            for move in data["moves"]:
                try:
                    moves.append({
                        "move": move["san"],
                        "games_played": move["white"] + move["draws"] + move["black"],
                        "white_wins": move["white"],
                        "draws": move["draws"],
                        "black_wins": move["black"],
                    })
                except KeyError:
                    continue

            return {
                "fen": fen,
                "source": "lichess",
                "theoretical": len(moves) > 0,
                "moves": moves
            }

    except httpx.TimeoutException:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": "Timeout"
        }

    except httpx.HTTPStatusError as e:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": f"Erreur HTTP {e.response.status_code}"
        }

    except httpx.HTTPError as e:
        return {
            "fen": fen,
            "source": "lichess",
            "theoretical": False,
            "moves": [],
            "error": f"Erreur réseau : {str(e)}"
        }