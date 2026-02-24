# KitKat

It is an MCP server that enables your agent to play a given text aloud. Powered by [KittenTTS](https://github.com/KittenML/KittenTTS) — a lightweight, CPU-friendly text-to-speech model.

## Setup

The instructions below are for macOS. However, it can run on other platforms as well, though the system-dependent installation steps will differ.

### 1. Install system dependencies

Requires [Homebrew](https://brew.sh).

```bash
brew install python@3.12 portaudio
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
```

### 3. Install Python dependencies

```bash
.venv/bin/pip install -r requirements.txt
```

### 4. Configure (optional)

The server works without a configuration file — defaults are applied automatically.
To customize, copy the example and edit it:

```bash
cp config.example.json config.json
```

For available models and voices see the [KittenTTS repository](https://github.com/KittenML/KittenTTS).

Model files are downloaded on first use and cached in `.models/`.

## MCP integration

Add this lines to the list of MCP servers of your MCP-compatible client (e.g., Claude Code, or VS Code GitHub Copilot):

```json
{
    "kitkat": {
        "command": "/path/to/kitkat/.venv/bin/python",
        "args": [
            "/path/to/kitkat/app.py",
            "--config",
            "/path/to/kitkat/config.json"
        ]
    }
}
```

The `voice-repeat` prompt is available in two ways:

- **Via MCP** — exposed directly by the server, usable with MCP-compatible client.
- **Via `.github/prompts/voice-repeat.prompt.md`** — for VS Code GitHub Copilot, invoke it with `/voice-repeat` in the chat.

While active, every message you send will be read aloud. To stop, say **flugegeheimen**.
