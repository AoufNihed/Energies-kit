"""Energies-kit MCP server: a small stdio MCP server, standard library only.

Speaks JSON-RPC 2.0 over stdin/stdout (one message per line), which is the MCP
stdio transport. Implements initialize, ping, tools/list and tools/call.

Run:  python -I src/energies_kit_mcp/server.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    # Started as a script (python -I path/server.py): make the package importable.
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from energies_kit_mcp import __version__, checks  # noqa: E402

SERVER_NAME = "energies-kit"
DEFAULT_PROTOCOL = "2025-06-18"

_TEXT_PROPS = {
    "text": {"type": "string", "description": "Manuscript text (plain, Markdown or LaTeX)."},
    "path": {"type": "string", "description": "Path to a .md, .txt or .tex file, instead of text."},
}
_TYPE_PROP = {"article_type": {"type": "string",
                               "enum": ["article", "review", "systematic review", "scoping review"],
                               "default": "article"}}

TOOLS = [
    {
        "name": "check_abstract",
        "description": "Energies abstract: word count against about 200 words maximum, single "
                       "paragraph, no structured headings. Give the whole manuscript, or only the "
                       "abstract with abstract_only=true.",
        "inputSchema": {"type": "object", "properties": {
            **_TEXT_PROPS, "abstract_only": {"type": "boolean", "default": False}}},
    },
    {
        "name": "check_keywords",
        "description": "Energies keywords: 3 to 10, semicolon separated, no duplicates. Give the "
                       "manuscript, or only the keyword line with keywords_only=true.",
        "inputSchema": {"type": "object", "properties": {
            **_TEXT_PROPS, "keywords_only": {"type": "boolean", "default": False}}},
    },
    {
        "name": "check_back_matter",
        "description": "Back matter sections present and in MDPI order (Supplementary Materials, "
                       "Author Contributions, Funding, Data Availability Statement, "
                       "Acknowledgments, Conflicts of Interest, References), CRediT roles, "
                       "funding wording, data statement, GenAI statement.",
        "inputSchema": {"type": "object", "properties": {**_TEXT_PROPS, **_TYPE_PROP}},
    },
    {
        "name": "check_references",
        "description": "Numbered references: order of first appearance, every cited number listed, "
                       "every listed number cited, duplicates, [n] before punctuation, DOI count.",
        "inputSchema": {"type": "object", "properties": {**_TEXT_PROPS}},
    },
    {
        "name": "find_em_dashes_and_bold",
        "description": "House style: list em dashes (and LaTeX ---) and bold emphasis in running "
                       "text, with line numbers.",
        "inputSchema": {"type": "object", "properties": {**_TEXT_PROPS}},
    },
    {
        "name": "find_gaps",
        "description": "List [CITE], [DATA] and [CHECK] markers left in a draft, with line numbers.",
        "inputSchema": {"type": "object", "properties": {**_TEXT_PROPS}},
    },
    {
        "name": "check_all",
        "description": "Run every check above and return a summary table.",
        "inputSchema": {"type": "object", "properties": {**_TEXT_PROPS, **_TYPE_PROP}},
    },
    {
        "name": "energies_checklist",
        "description": "The Energies writing checklist for an article type, as a Markdown table, "
                       "based on the MDPI Energies Instructions for Authors.",
        "inputSchema": {"type": "object", "properties": {**_TYPE_PROP}},
    },
]


def call_tool(name: str, args: dict) -> dict:
    if name == "energies_checklist":
        return checks.energies_checklist(args.get("article_type", "article"))
    text = checks.load_text(args.get("text"), args.get("path"))
    if name == "check_abstract":
        return checks.check_abstract(text, bool(args.get("abstract_only")))
    if name == "check_keywords":
        return checks.check_keywords(text, bool(args.get("keywords_only")))
    if name == "check_back_matter":
        return checks.check_back_matter(text, args.get("article_type", "article"))
    if name == "check_references":
        return checks.check_references(text)
    if name == "find_em_dashes_and_bold":
        return checks.find_em_dashes_and_bold(text)
    if name == "find_gaps":
        return checks.find_gaps(text)
    if name == "check_all":
        return checks.check_all(text, args.get("article_type", "article"))
    raise KeyError(name)


def handle(msg: dict) -> dict | None:
    method = msg.get("method")
    mid = msg.get("id")
    if mid is None:  # notification (e.g. notifications/initialized): no reply
        return None
    try:
        if method == "initialize":
            proto = (msg.get("params") or {}).get("protocolVersion") or DEFAULT_PROTOCOL
            result = {
                "protocolVersion": proto,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": __version__},
                "instructions": "Checks for MDPI Energies manuscripts. Rules from "
                                + checks.SOURCE_URL + ". Use with the energies-* skills.",
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            params = msg.get("params") or {}
            name = params.get("name", "")
            try:
                out = call_tool(name, params.get("arguments") or {})
                result = {"content": [{"type": "text",
                                       "text": json.dumps(out, ensure_ascii=False, indent=2)}],
                          "structuredContent": out, "isError": False}
            except KeyError:
                return {"jsonrpc": "2.0", "id": mid,
                        "error": {"code": -32602, "message": f"Unknown tool: {name}"}}
            except (ValueError, OSError) as exc:
                result = {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True}
        else:
            return {"jsonrpc": "2.0", "id": mid,
                    "error": {"code": -32601, "message": f"Method not found: {method}"}}
        return {"jsonrpc": "2.0", "id": mid, "result": result}
    except Exception as exc:  # keep the server alive on unexpected input
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(exc)}}


def main() -> None:
    stdin = open(sys.stdin.fileno(), "r", encoding="utf-8", newline="\n", closefd=False)
    stdout = open(sys.stdout.fileno(), "w", encoding="utf-8", newline="\n", closefd=False)
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None,
                     "error": {"code": -32700, "message": "Parse error"}}
        else:
            reply = handle(msg) if isinstance(msg, dict) else None
        if reply is not None:
            stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            stdout.flush()


if __name__ == "__main__":
    main()
