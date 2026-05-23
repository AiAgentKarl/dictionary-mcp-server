"""Tools fuer Wort-Definitionen, Phonetik, Beispiele, Etymologie."""
from src.clients import dictionary_client


async def tool_get_definition(word: str) -> dict:
    """Holt vollstaendige Definition(en) eines Wortes.

    Args:
        word: Englisches Wort, z.B. "happy" oder "computer".

    Returns:
        Dict mit allen Bedeutungen (parts of speech, definitions, beispiele).
    """
    data = await dictionary_client.fetch_word(word)
    if data.get("error"):
        return data

    meanings = []
    for m in data.get("meanings", []):
        defs = []
        for d in m.get("definitions", []):
            defs.append({
                "definition": d.get("definition"),
                "example": d.get("example"),
                "synonyms": d.get("synonyms", []),
                "antonyms": d.get("antonyms", []),
            })
        meanings.append({
            "part_of_speech": m.get("partOfSpeech"),
            "definitions": defs,
        })

    return {
        "word": data.get("word"),
        "meanings": meanings,
        "source": "Free Dictionary API (dictionaryapi.dev)",
    }


async def tool_get_phonetic(word: str) -> dict:
    """Holt Phonetik (IPA) und Audio-Aussprache eines Wortes.

    Args:
        word: Englisches Wort.

    Returns:
        Dict mit IPA-Transkription und Audio-URLs.
    """
    data = await dictionary_client.fetch_word(word)
    if data.get("error"):
        return data

    phonetics = []
    for p in data.get("phonetics", []):
        if p.get("text") or p.get("audio"):
            phonetics.append({
                "ipa": p.get("text"),
                "audio_url": p.get("audio") or None,
            })

    return {
        "word": data.get("word"),
        "phonetics": phonetics,
        "source": "Free Dictionary API",
    }


async def tool_get_examples(word: str) -> dict:
    """Holt Beispielsaetze fuer ein Wort aus allen Definitionen.

    Args:
        word: Englisches Wort.

    Returns:
        Dict mit Liste von Beispielsaetzen, gruppiert nach Wortart.
    """
    data = await dictionary_client.fetch_word(word)
    if data.get("error"):
        return data

    examples = []
    for m in data.get("meanings", []):
        for d in m.get("definitions", []):
            if d.get("example"):
                examples.append({
                    "part_of_speech": m.get("partOfSpeech"),
                    "example": d["example"],
                    "context_definition": d.get("definition"),
                })

    return {
        "word": data.get("word"),
        "example_count": len(examples),
        "examples": examples,
        "source": "Free Dictionary API",
    }


async def tool_get_word_origin(word: str) -> dict:
    """Holt etymologische / Ursprungs-Informationen wenn verfuegbar.

    Args:
        word: Englisches Wort.

    Returns:
        Dict mit origin/etymology-Info wenn vorhanden.
    """
    data = await dictionary_client.fetch_word(word)
    if data.get("error"):
        return data

    return {
        "word": data.get("word"),
        "origin": data.get("origin", "Keine Etymologie-Information verfuegbar."),
        "source_urls": data.get("sourceUrls", []),
        "license": data.get("license", {}),
        "source": "Free Dictionary API",
    }
