"""FastMCP-Server fuer Woerterbuch- und Thesaurus-Daten."""
from mcp.server.fastmcp import FastMCP

from src.tools.definition_tools import (
    tool_get_definition,
    tool_get_phonetic,
    tool_get_examples,
    tool_get_word_origin,
)
from src.tools.thesaurus_tools import (
    tool_get_synonyms,
    tool_get_antonyms,
    tool_get_word_associations,
    tool_get_triggers,
    tool_get_hypernyms,
    tool_get_hyponyms,
)
from src.tools.phonetic_tools import (
    tool_get_rhymes,
    tool_get_sounds_like,
    tool_spell_check,
)
from src.tools.info_tools import (
    tool_word_full_report,
    tool_get_server_info,
)


mcp = FastMCP(
    "dictionary-mcp-server",
    instructions=(
        "Gibt AI-Agents Zugriff auf Woerterbuch-, Thesaurus- und Linguistik-Daten. "
        "Liefert Definitionen, Synonyme, Antonyme, Reime, Phonetik, Etymologie und semantische Assoziationen. "
        "Quellen: Free Dictionary API + Datamuse API (beide kostenlos, kein API-Key noetig)."
    ),
)


def _register_tools() -> None:
    """Registriert alle Tool-Funktionen am MCP-Server."""
    mcp.tool()(tool_get_definition)
    mcp.tool()(tool_get_phonetic)
    mcp.tool()(tool_get_examples)
    mcp.tool()(tool_get_word_origin)
    mcp.tool()(tool_get_synonyms)
    mcp.tool()(tool_get_antonyms)
    mcp.tool()(tool_get_word_associations)
    mcp.tool()(tool_get_triggers)
    mcp.tool()(tool_get_hypernyms)
    mcp.tool()(tool_get_hyponyms)
    mcp.tool()(tool_get_rhymes)
    mcp.tool()(tool_get_sounds_like)
    mcp.tool()(tool_spell_check)
    mcp.tool()(tool_word_full_report)
    mcp.tool()(tool_get_server_info)


_register_tools()


def main() -> None:
    """Entry-Point fuer das Console-Script."""
    mcp.run()


if __name__ == "__main__":
    main()
