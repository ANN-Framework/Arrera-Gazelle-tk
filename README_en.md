# Arrera Gazelle (v4.0)

[Version française](README.md)

**Arrera Gazelle** is the Tkinter settings graphical interface for assistants built on **Arrera Neuron Network (ANN v4)** (`ann-core` / `ann-tkinter`), powered by `arrera-tk` (>= 3.0.0).

It is designed for **Arrera SIX**, **Arrera Ryley**, and **Arrera Copilote**.

## Key Features (v4.0)

- **ANN v4 (Headless Core) compatible**: handles native file and directory dialogs (`filedialog`) on the GUI side.
- **AI Models v4**: 9 official GGUF models catalog, automatic hardware recommendation, AI mode toggle, and custom GGUF model download via direct URL.
- **Piper TTS**: offline assistant voice selection.
- **Structured Addresses**: home and work address management (street address, postal code, city).
- **Full Settings Coverage**: General, User, Weather, AI, GPS, Search, Web, Software, Micro/Audio, and GitHub.

## Installation

### As a Python package

```bash
pip install arrera-gazelle
```

Or in editable mode for local development:

```bash
pip install -e .
```

### Core Dependencies

- `ann-tkinter` (includes `ann-core` v4)
- `arrera-tk>=3.0.0`
- `customtkinter`
- `pillow`

## Integration

### Configuration File (`conf-setting.json`)

```json
{
    "listGenre": ["monsieur", "madame", "maitre"],
    "iconSoft": "asset/logo-six.png",
    "listMoteurRecherche": ["google", "brave", "duckduckgo", "qwant", "ecosia", "bing", "perplexity"],
    "github_integration": "1",
    "micro_use": "1"
}
```

- `listGenre`: list of genders or titles available to the user.
- `iconSoft`: relative path to the icon used by the application.
- `listMoteurRecherche`: list of available search engines.
- `github_integration`: `"1"` to enable GitHub integration, `"0"` to disable.
- `micro_use`: `"1"` to enable the Micro/Audio section (voice print, sound, Piper TTS voice), `"0"` to disable.

### Initialization and Usage

The `arrera_gazelle` class takes the following parameters:
1. An `aTk` or `aTopLevel` window (from `arrera_tk`).
2. A `gestionnaire` object (from `ann-core`'s `gestionnaire.gestion`) configured with `confNeuron`.
3. The path to the JSON configuration file (`conf-setting.json`).

Example initialization (based on `src/setting_assistant.py`):

```python
from arrera_gazelle import arrera_gazelle
from arrera_tk import aTk
from config.confNeuron import confNeuron
from gestionnaire.gestion import gestionnaire

# Create the main window using a built-in arrera-tk theme
windows = aTk(theme="bleu-blanc")

# Initialize the Gazelle settings interface
gui = arrera_gazelle(windows, create_conf(), "json_conf/conf-setting.json")

# Configure window size
windows.maxsize(500, 400)
windows.minsize(500, 400)

# Custom callbacks
gui.passFNCQuit(lambda: windows.destroy())
gui.passFNCBTNIcon(lambda: print("Icon"))

# Activate and run
gui.active()
windows.mainloop()
```
