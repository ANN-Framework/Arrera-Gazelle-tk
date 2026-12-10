# Arrera Gazelle (v4.0)

[Version française](README.md)

**Arrera Gazelle** is the Tkinter settings graphical interface for assistants built on **Arrera Neuron Network (ANN v4)** (`ann-core` / `ann-tkinter`), powered by `arrera-tk` (>= 3.0.4).

It is designed for **Arrera SIX**, **Arrera Ryley**, and **Arrera Copilote**, and provides **two independent Python packages**:

| Package | Style | Window Size | Directory |
| :--- | :--- | :--- | :--- |
| **`arrera-gazelle`** | Classic 4×4 grid | Fixed (`500×400`) | `packages/arrera-gazelle` |
| **`arrera-gazelle-modern`** | Scrollable cards (Gemini / Android style) | Responsive (`550×700` min, Split-View `>= 680 px`) | `packages/arrera-gazelle-modern` |

---

## Key Features (v4.0)

- **ANN v4 (Headless Core) compatible**: handles native file and folder dialogs (`filedialog`) on the GUI side.
- **Python Configuration (`confGazelle`)**: typed Python dataclass (no external JSON config file required).
- **AI Models v4**: 9 official GGUF models catalog, automatic hardware recommendation, AI mode toggle, and custom GGUF model download via direct URL.
- **Piper TTS**: offline assistant voice selection.
- **Structured Addresses**: home and work address management (street address, postal code, city).
- **Full Settings Coverage**: General, User, Addresses, AI, Search, External Software, Web Shortcuts, GitHub, and Micro & Voice.

---

## Installation (install either package independently)

Each interface has its own `pyproject.toml` inside `packages/`, so you can install **only** the one you want.

### Option 1: Classic interface (`arrera-gazelle`)

From GitHub:
```bash
pip install "git+https://github.com/Arrera-Software/Arrera-Gazelle-tk.git@4.0#subdirectory=packages/arrera-gazelle"
```

Or in editable mode for local development:
```bash
pip install -e packages/arrera-gazelle
```

### Option 2: Modern responsive interface (`arrera-gazelle-modern`)

From GitHub:
```bash
pip install "git+https://github.com/Arrera-Software/Arrera-Gazelle-tk.git@4.0#subdirectory=packages/arrera-gazelle-modern"
```

Or in editable mode for local development:
```bash
pip install -e packages/arrera-gazelle-modern
```

### Core Dependencies (installed automatically)
- `ann-tkinter` (includes `ann-core` v4)
- `arrera-tk>=3.0.4`
- `customtkinter`
- `pillow`

---

## Configuration (`confGazelle`)

Both packages use the `confGazelle` dataclass (matching `confNeuron` and `confTkinter`):

```python
from arrera_gazelle import confGazelle  # or from arrera_gazelle_modern import confGazelle

conf = confGazelle(
    iconSoft="asset/logo-six.png",   # Path to the assistant icon
    github_integration=True,         # Enable GitHub section
    micro_use=True,                  # Enable Micro & Voice (Piper TTS) section
    listGenre=["monsieur", "madame", "maitre"],
    listMoteurRecherche=["google", "brave", "duckduckgo", "qwant", "ecosia", "bing", "perplexity"],
)
```

> *Note: all fields have sensible defaults. `confGazelle(iconSoft="...")` is enough for most assistants.*

---

## Integration Examples

### 1. Classic interface (`arrera_gazelle`)

```python
from arrera_gazelle import arrera_gazelle, confGazelle
from arrera_tk import aTk

windows = aTk(theme="bleu-blanc")
conf = confGazelle(iconSoft="asset/logo-six.png")

gui = arrera_gazelle(windows, create_conf(), conf)
windows.maxsize(500, 400)
windows.minsize(500, 400)

gui.passFNCQuit(lambda: windows.destroy())
gui.passFNCBTNIcon(lambda: print("Icon"))
gui.active()
windows.mainloop()
```

### 2. Modern responsive interface (`arrera_gazelle_modern`)

```python
from arrera_gazelle_modern import arrera_gazelle_modern, confGazelle
from arrera_tk import aTk

windows = aTk(theme="bleu-blanc")
conf = confGazelle(iconSoft="asset/logo-six.png")

gui = arrera_gazelle_modern(windows, create_conf(), conf)
windows.geometry("550x700")
windows.minsize(550, 700)

gui.passFNCQuit(lambda: windows.destroy())
gui.passFNCBTNIcon(lambda: print("Icon"))
gui.active()
windows.mainloop()
```

---

## Running Local Examples

- Classic UI:
  ```bash
  python main.py
  ```
- Modern UI:
  ```bash
  python main_modern.py
  ```
