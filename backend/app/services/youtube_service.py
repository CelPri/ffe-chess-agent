import httpx
import os

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

async def search_chess_videos(opening_name: str, max_results: int = 3) -> dict:
    if not YOUTUBE_API_KEY:
        return {
            "opening": opening_name,
            "videos": [],
            "error": "Clé API YouTube manquante"
        }

    try:
        query = f"{opening_name} chess opening tutorial"

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                YOUTUBE_SEARCH_URL,
                params={
                    "part": "snippet",
                    "q": query,
                    "type": "video",
                    "maxResults": max_results,
                    "key": YOUTUBE_API_KEY
                }
            )
            response.raise_for_status()

            if not response.content:
                return {"opening": opening_name, "videos": [], "error": "Réponse vide"}

            try:
                data = response.json()
            except ValueError:
                return {"opening": opening_name, "videos": [], "error": "JSON invalide"}

            if "items" not in data:
                return {"opening": opening_name, "videos": [], "error": "Aucun résultat"}

            videos = []
            for item in data["items"]:
                try:
                    video_id = item["id"]["videoId"]
                    snippet = item["snippet"]
                    videos.append({
                        "title": snippet["title"],
                        "channel": snippet["channelTitle"],
                        "description": snippet["description"][:200],
                        "thumbnail": snippet["thumbnails"]["medium"]["url"],
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "embed_url": f"https://www.youtube.com/embed/{video_id}"
                    })
                except KeyError:
                    continue

            return {"opening": opening_name, "videos": videos}

    except httpx.TimeoutException:
        return {"opening": opening_name, "videos": [], "error": "Timeout"}

    except httpx.HTTPStatusError as e:
        return {"opening": opening_name, "videos": [], "error": f"Erreur HTTP {e.response.status_code}"}

    except httpx.HTTPError as e:
        return {"opening": opening_name, "videos": [], "error": f"Erreur réseau : {str(e)}"}