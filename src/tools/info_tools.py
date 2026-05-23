"""Server-Informationen und Sammel-Tools."""
from src.clients import dictionary_client, datamuse_client


async def tool_word_full_report(word: str) -> dict:
    """Liefert einen vollstaendigen Report fuer ein Wort: Definition, Phonetik, Synonyme, Antonyme, Reime.

    Bequemes All-in-One Tool fuer Agenten, die alles auf einmal brauchen.

    Args:
        word: Englisches Wort, z.B. "happy".

    Returns:
        Dict mit allen verfuegbaren Informationen.
    """
    dict_data = await dictionary_client.fetch_word(word)
    syn = await datamuse_client.synonyms(word, 10)
    ant = await datamuse_client.antonyms(word, 10)
    rhy = await datamuse_client.rhymes(word, 10)

    if dict_data.get("error"):
        meanings = []
        phonetics = []
    else:
        meanings = [
            {
                "part_of_speech": m.get("partOfSpeech"),
                "definitions": [d.get("definition") for d in m.get("definitions", [])][:3],
            }
            for m in dict_data.get("meanings", [])
        ]
        phonetics = [p.get("text") for p in dict_data.get("phonetics", []) if p.get("text")]

    return {
        "word": word,
        "phonetics": phonetics,
        "meanings": meanings,
        "synonyms": [r["word"] for r in syn],
        "antonyms": [r["word"] for r in ant],
        "rhymes": [r["word"] for r in rhy],
        "dictionary_found": not bool(dict_data.get("error")),
        "sources": ["Free Dictionary API", "Datamuse API"],
    }


async def tool_get_server_info() -> dict:
    """Liefert Informationen ueber den dictionary-mcp-server."""
    return {
        "name": "dictionary-mcp-server",
        "version": "0.1.0",
        "description": "MCP-Server fuer Woerterbuch, Thesaurus, Reime und Phonetik.",
        "tools": [
            "tool_get_definition", "tool_get_phonetic", "tool_get_examples", "tool_get_word_origin",
            "tool_get_synonyms", "tool_get_antonyms", "tool_get_word_associations",
            "tool_get_triggers", "tool_get_hypernyms", "tool_get_hyponyms",
            "tool_get_rhymes", "tool_get_sounds_like", "tool_spell_check",
            "tool_word_full_report",
        ],
        "data_sources": {
            "free_dictionary_api": "https://dictionaryapi.dev (kostenlos, kein API-Key)",
            "datamuse_api": "https://www.datamuse.com/api/ (kostenlos, kein API-Key)",
        },
        "languages": "Englisch (en) -- weitere Sprachen via Free Dictionary API moeglich",
    }
