#!/usr/bin/env python3
"""KitKat — KittenTTS MCP server."""

import argparse
import json
from pathlib import Path

import sounddevice as sd
from kittentts import KittenTTS
from mcp.server.fastmcp import FastMCP

SAMPLE_RATE = 24000
CACHE_DIR = Path(__file__).parent / ".models"

DEFAULTS = {
    "model": "KittenML/kitten-tts-micro-0.8",
    "voice": "Jasper",
    "speed": 1.0,
}


def load_config(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open() as f:
        return json.load(f)


parser = argparse.ArgumentParser()
parser.add_argument("--config", type=Path, default=Path(__file__).parent / "config.json")
args, _ = parser.parse_known_args()

config = {**DEFAULTS, **load_config(args.config)}
model = KittenTTS(config["model"], cache_dir=CACHE_DIR)

mcp = FastMCP("KitKat")


@mcp.prompt()
def voice_repeat() -> str:
    """Repeat every user message aloud using KitKat TTS."""
    return "For every user message, starting from the next one, call the `kitkat/voice` tool to repeat it aloud. Stop when the user says **flugegeheimen**."


@mcp.tool()
def voice(text: str) -> str:
    """Convert text to speech and play it aloud."""
    audio = model.generate(
        text,
        voice=config["voice"],
        speed=config["speed"],
    )
    sd.play(audio, SAMPLE_RATE)
    sd.wait()
    return f'Spoken: "{text}"'


if __name__ == "__main__":
    mcp.run(transport="stdio")
