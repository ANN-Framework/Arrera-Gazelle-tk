# Arrera Gazelle (v4.0)

[English version](README_en.md)

**Arrera Gazelle** est l'interface graphique Tkinter des paramètres pour les assistants de l'écosystème **Arrera Neuron Network (ANN v4)** (`ann-core` / `ann-tkinter`), propulsée par `arrera-tk` (>= 3.0.4).

Elle est destinée aux assistants **Arrera SIX**, **Arrera Ryley** et **Arrera Copilote**, et propose **deux packages indépendants** au choix :

| Package | Style | Taille de fenêtre | Dossier |
| :--- | :--- | :--- | :--- |
| **`arrera-gazelle`** | Grille classique 4×4 | Fixe (`500×400`) | `packages/arrera-gazelle` |
| **`arrera-gazelle-modern`** | Cartes scrollables style Gemini / Android | Responsive (`550×700` min, Split-View `>= 680 px`) | `packages/arrera-gazelle-modern` |

---

## Fonctionnalités principales (v4.0)

- **Compatible ANN v4 (Headless Core)** : gestion des sélecteurs natifs (`filedialog`) côté interface.
- **Configuration Python (`confGazelle`)** : dataclass Python typée (plus besoin de fichier JSON externe).
- **Modèles IA v4** : catalogue de 9 modèles GGUF officiels, recommandation matérielle automatique, activation/désactivation du mode IA et téléchargement de modèles GGUF personnalisés via URL.
- **Synthèse vocale Piper TTS** : sélection de la voix hors-ligne de l'assistant.
- **Adresses structurées** : gestion des adresses domicile et travail (adresse, code postal, ville).
- **Paramètres complets** : Général, Utilisateur, Adresses, IA, Recherche, Logiciels externes, Raccourcis Internet, GitHub, Micro & Voix.

---

## Installation (choisir un seul package)

Chaque interface dispose de son propre `pyproject.toml` dans `packages/` : vous pouvez donc installer **uniquement** celle dont vous avez besoin.

### Option 1 : Interface classique (`arrera-gazelle`)

Depuis GitHub :
```bash
pip install "git+https://github.com/Arrera-Software/Arrera-Gazelle-tk.git@4.0#subdirectory=packages/arrera-gazelle"
```

Ou en installation locale (développement) :
```bash
pip install -e packages/arrera-gazelle
```

### Option 2 : Interface moderne responsive (`arrera-gazelle-modern`)

Depuis GitHub :
```bash
pip install "git+https://github.com/Arrera-Software/Arrera-Gazelle-tk.git@4.0#subdirectory=packages/arrera-gazelle-modern"
```

Ou en installation locale (développement) :
```bash
pip install -e packages/arrera-gazelle-modern
```

### Dépendances principales (installées automatiquement)
- `ann-tkinter` (incluant `ann-core` v4)
- `arrera-tk>=3.0.4`
- `customtkinter`
- `pillow`

---

## Configuration (`confGazelle`)

Les deux packages utilisent la dataclass `confGazelle` (sur le même modèle que `confNeuron` et `confTkinter`) :

```python
from arrera_gazelle import confGazelle  # ou from arrera_gazelle_modern import confGazelle

conf = confGazelle(
    iconSoft="asset/logo-six.png",   # Chemin vers l'icône de l'assistant
    github_integration=True,         # Afficher la section GitHub
    micro_use=True,                  # Afficher la section Micro & Voix (Piper TTS)
    listGenre=["monsieur", "madame", "maitre"],
    listMoteurRecherche=["google", "brave", "duckduckgo", "qwant", "ecosia", "bing", "perplexity"],
)
```

> *Note : tous les champs ont des valeurs par défaut. `confGazelle(iconSoft="...")` suffit dans la majorité des cas.*

---

## Exemples d'intégration

### 1. Interface classique (`arrera_gazelle`)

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

### 2. Interface moderne responsive (`arrera_gazelle_modern`)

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

## Lancer les tests locaux

- Version classique :
  ```bash
  python main.py
  ```
- Version moderne :
  ```bash
  python main_modern.py
  ```
