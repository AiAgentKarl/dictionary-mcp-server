"""Client fuer Datamuse API (api.datamuse.com) -- kostenlos, kein API-Key."""
import httpx

BASE_URL = "https://api.datamuse.com/words"


async def query(params: dict, max_results: int = 20) -> list:
    """Generische Datamuse-Abfrage. Params siehe https://www.datamuse.com/api/"""
    params = {**params, "max": max_results}
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()


async def synonyms(word: str, max_results: int = 20) -> list:
    return await query({"rel_syn": word}, max_results)


async def antonyms(word: str, max_results: int = 20) -> list:
    return await query({"rel_ant": word}, max_results)


async def rhymes(word: str, max_results: int = 20) -> list:
    return await query({"rel_rhy": word}, max_results)


async def near_rhymes(word: str, max_results: int = 20) -> list:
    return await query({"rel_nry": word}, max_results)


async def means_like(word: str, max_results: int = 20) -> list:
    return await query({"ml": word}, max_results)


async def sounds_like(word: str, max_results: int = 20) -> list:
    return await query({"sl": word}, max_results)


async def spelled_like(pattern: str, max_results: int = 20) -> list:
    return await query({"sp": pattern}, max_results)


async def triggers(word: str, max_results: int = 20) -> list:
    """Woerter, die statistisch im Kontext von 'word' assoziiert sind."""
    return await query({"rel_trg": word}, max_results)


async def hypernyms(word: str, max_results: int = 20) -> list:
    """Oberbegriffe (mehr generisch)."""
    return await query({"rel_spc": word}, max_results)


async def hyponyms(word: str, max_results: int = 20) -> list:
    """Unterbegriffe (mehr spezifisch)."""
    return await query({"rel_gen": word}, max_results)
