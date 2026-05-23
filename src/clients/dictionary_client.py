"""Client fuer Free Dictionary API (api.dictionaryapi.dev)."""
import httpx

BASE_URL = "https://api.dictionaryapi.dev/api/v2/entries"


async def fetch_word(word: str, lang: str = "en") -> dict:
    """Holt rohen Eintrag von der Free Dictionary API."""
    url = f"{BASE_URL}/{lang}/{word}"
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(url)
        if response.status_code == 404:
            return {"error": "not_found", "word": word, "message": f"Wort '{word}' nicht gefunden."}
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and data:
            return data[0]
        return {"error": "invalid_response", "word": word}
