"""Tools fuer Synonyme, Antonyme, semantisch verwandte Woerter."""
from src.clients import datamuse_client


async def tool_get_synonyms(word: str, max_results: int = 20) -> dict:
    """Holt Synonyme fuer ein Wort (Woerter mit aehnlicher Bedeutung).

    Args:
        word: Englisches Wort, z.B. "happy".
        max_results: Maximale Anzahl Ergebnisse (Standard 20).

    Returns:
        Dict mit sortierter Liste von Synonymen + Relevanz-Score.
    """
    results = await datamuse_client.synonyms(word, max_results)
    return {
        "word": word,
        "synonyms": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API",
    }


async def tool_get_antonyms(word: str, max_results: int = 20) -> dict:
    """Holt Antonyme fuer ein Wort (Woerter mit entgegengesetzter Bedeutung).

    Args:
        word: Englisches Wort, z.B. "happy".
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit sortierter Liste von Antonymen.
    """
    results = await datamuse_client.antonyms(word, max_results)
    return {
        "word": word,
        "antonyms": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API",
    }


async def tool_get_word_associations(word: str, max_results: int = 20) -> dict:
    """Holt semantisch verwandte Woerter ('means like' -- aehnliche Bedeutung).

    Geeignet zum Brainstorming oder fuer Vokabular-Erweiterung.

    Args:
        word: Englisches Wort.
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit Liste verwandter Woerter.
    """
    results = await datamuse_client.means_like(word, max_results)
    return {
        "word": word,
        "associations": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (ml=)",
    }


async def tool_get_triggers(word: str, max_results: int = 20) -> dict:
    """Holt Trigger-Woerter (statistisch oft im Kontext von 'word').

    Beispiel: 'cow' -> milk, farm, moo, bovine, etc.

    Args:
        word: Englisches Wort.
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit Trigger-Woertern.
    """
    results = await datamuse_client.triggers(word, max_results)
    return {
        "word": word,
        "triggers": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (rel_trg=)",
    }


async def tool_get_hypernyms(word: str, max_results: int = 20) -> dict:
    """Holt Oberbegriffe (allgemeinere Kategorien).

    Beispiel: 'oak' -> tree, plant.

    Args:
        word: Englisches Wort.
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit Oberbegriffen.
    """
    results = await datamuse_client.hypernyms(word, max_results)
    return {
        "word": word,
        "hypernyms": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (rel_spc=)",
    }


async def tool_get_hyponyms(word: str, max_results: int = 20) -> dict:
    """Holt Unterbegriffe (spezifischere Beispiele).

    Beispiel: 'tree' -> oak, maple, pine.

    Args:
        word: Englisches Wort.
        max_results: Maximale Anzahl Ergebnisse.

    Returns:
        Dict mit Unterbegriffen.
    """
    results = await datamuse_client.hyponyms(word, max_results)
    return {
        "word": word,
        "hyponyms": [{"word": r["word"], "score": r.get("score", 0)} for r in results],
        "count": len(results),
        "source": "Datamuse API (rel_gen=)",
    }
