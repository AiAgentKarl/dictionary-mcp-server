"""Tools fuer Reime, Aussprache-Aehnlichkeit, Spell-Checking."""
from src.clients import datamuse_client


async def tool_get_rhymes(word: str, max_results: int = 20, perfect_only: bool = True) -> dict:
    """Holt sich reimende Woerter.

    Args:
        word: Englisches Wort, z.B. "love".
        max_results: Maximale Anzahl Ergebnisse.
        perfect_only: Wenn True, nur perfekte Reime. Sonst auch near-rhymes.

    Returns:
        Dict mit Liste der Reime + Silbenanzahl.
    """
    if perfect_only:
        results = await datamuse_client.rhymes(word, max_results)
        rhyme_type = "perfect"
    else:
        results = await datamuse_client.near_rhymes(word, max_results)
        rhyme_type = "near"

    return {
        "word": word,
        "rhyme_type": rhyme_type,
        "rhymes": [
            {
                "word": r["word"],
                "score": r.get("score", 0),
                "syllables": r.get("numSyllables"),
            }
            for r in results
        ],
        "count": len(results),
        "source": "Datamuse API",
    }


async def tool_get_sounds_like(word: str, max_results: int = 20) -> dict:
    """Holt Woerter, die phonetisch aehnlich klingen.

    Args:
        word: Englisches Wort oder Lautmalerei, z.B. "jirraf".
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit phonetisch aehnlichen Woertern (gut fuer Spell-Correction).
    """
    results = await datamuse_client.sounds_like(word, max_results)
    return {
        "input": word,
        "sounds_like": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (sl=)",
    }


async def tool_spell_check(pattern: str, max_results: int = 20) -> dict:
    """Spell-Check via Pattern-Matching. Wildcards: ? = 1 Buchstabe, * = beliebig.

    Beispiele:
        - "hel?o" findet "hello", "helio".
        - "comp*" findet "computer", "compete", etc.

    Args:
        pattern: Wort-Pattern mit ? und * Wildcards.
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit passenden Woertern.
    """
    results = await datamuse_client.spelled_like(pattern, max_results)
    return {
        "pattern": pattern,
        "matches": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (sp=)",
    }
