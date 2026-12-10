# Arrera Gazelle (v4.0)

[English version](README_en.md)

**Arrera Gazelle** est l'interface graphique Tkinter des paramètres pour les assistants de l'écosystème **Arrera Neuron Network (ANN v4)** (`ann-core` / `ann-tkinter`), conçue avec `arrera-tk` (>= 3.0.0).

Elle est destinée aux assistants **Arrera SIX**, **Arrera Ryley** et **Arrera Copilote**.

## Fonctionnalités principales (v4.0)

- **Compatible ANN v4 (Headless Core)** : gestion des sélecteurs graphiques de fichiers et dossiers (`filedialog`) côté interface.
- **Modèles IA v4** : catalogue de 9 modèles GGUF officiels, recommandation matérielle automatique, activation/désactivation du mode IA et téléchargement de modèles GGUF personnalisés via URL.
- **Synthèse vocale Piper TTS** : sélection de la voix hors-ligne de l'assistant.
- **Adresses structurées** : gestion des adresses domicile et travail (adresse, code postal, ville).
- **Paramètres complets** : Général, Utilisateur, Météo, IA, GPS, Recherche, Web, Logiciels, Micro/Audio et GitHub.

## Installation

### En tant que package Python

```bash
pip install arrera-gazelle
```

Ou en installation locale pour le développement :

```bash
pip install -e .
```

### Dépendances principales

- `ann-tkinter` (incluant `ann-core` v4)
- `arrera-tk>=3.0.0`
- `customtkinter`
- `pillow`

## Intégration

### Fichier de configuration (`conf-setting.json`)

```json
{
    "listGenre": ["monsieur", "madame", "maitre"],
    "iconSoft": "asset/logo-six.png",
    "listMoteurRecherche": ["google", "brave", "duckduckgo", "qwant", "ecosia", "bing", "perplexity"],
    "github_integration": "1",
    "micro_use": "1"
}
```

- `listGenre` : liste des genres ou civilités disponibles.
- `iconSoft` : chemin relatif vers l'icône utilisée par le logiciel.
- `listMoteurRecherche` : liste des moteurs de recherche disponibles.
- `github_integration` : `"1"` pour activer les fonctionnalités GitHub, `"0"` pour désactiver.
- `micro_use` : `"1"` pour activer la section Micro/Audio (empreinte vocale, son, voix Piper TTS), `"0"` pour désactiver.

### Initialisation et utilisation

L'objet `arrera_gazelle` prend en paramètres :
1. Une fenêtre `aTk` ou `aTopLevel` (issue de `arrera_tk`).
2. Un objet `gestionnaire` (issu de `gestionnaire.gestion` d'`ann-core`) configuré avec `confNeuron`.
3. Le chemin vers le fichier JSON de configuration (`conf-setting.json`).

Exemple d'initialisation (basé sur `src/setting_assistant.py`) :

```python
from arrera_gazelle import arrera_gazelle
from arrera_tk import aTk
from config.confNeuron import confNeuron
from gestionnaire.gestion import gestionnaire

# Création de la fenêtre principale avec un thème natif arrera-tk
windows = aTk(theme="bleu-blanc")

# Initialisation de l'interface Gazelle
gui = arrera_gazelle(windows, create_conf(), "json_conf/conf-setting.json")

# Configuration de la taille de la fenêtre
windows.maxsize(500, 400)
windows.minsize(500, 400)

# Actions personnalisées
gui.passFNCQuit(lambda: windows.destroy())
gui.passFNCBTNIcon(lambda: print("Icon"))

# Activation et lancement
gui.active()
windows.mainloop()
```
