#!/usr/bin/env python3
"""Gera data/channels.json a partir do README (a fonte da verdade)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "data" / "channels.json"
LINK = re.compile(r"^\s*-\s*\[(.+?)\]\((https?://[^)\s]+)\)")


def build():
    channels, topic, inside = {}, None, False
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            inside = line.strip() == "# Canais por tópico"
        elif inside and line.startswith("### "):
            topic = line[4:].strip()
        elif inside and topic and (match := LINK.match(line)):
            name, url = match.groups()
            channel = channels.setdefault(name, {"name": name, "urls": [], "topics": []})
            if url not in channel["urls"]:
                channel["urls"].append(url)
            if topic not in channel["topics"]:
                channel["topics"].append(topic)
    ordered = sorted(channels.values(), key=lambda c: c["name"].casefold())
    return json.dumps({"language": "pt-BR", "channels": ordered}, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    content = build()
    if "--check" in sys.argv:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            sys.exit("data/channels.json desatualizado. Rode: python3 scripts/build_channels.py")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
