# TODO — Arrera Gazelle Modern (Style Gemini / Paramètres Android)

Ce document décrit le plan d'implémentation de la **deuxième présentation** des paramètres d'Arrera Gazelle (`arrera_gazelle_modern`), inspirée de **Gemini / Paramètres Android**, **100 % responsive** à partir de **550×700** minimum.

---

## 🎯 Objectifs principaux

1. **Deux packages Python distincts** dans le même dépôt (`arrera_gazelle` pour la grille classique et `arrera_gazelle_modern` pour la présentation Gemini / Android) avec deux points d'entrée (`main.py` et `main_modern.py`).
2. **Même contrat public** : conserver exactement les mêmes méthodes que la version classique (`__init__(windows, gest, file_setting)`, `active()`, `passFNCQuit()`, `passFNCBTNIcon()`, `clearAllFrame()`, `gettigerWordSet()`).
3. **Interface responsive (`550×700` minimum)** : affichage fluide en format portrait (`minsize(550, 700)`, sans `maxsize`) et en grand format lors du redimensionnement.
4. **Performance macOS / `arrera-tk`** : zéro appel à `.update()` bloquant, réutilisation des `aOptionMenu` via `.setValues(...)` sans recréation de widgets.

---

## 🏗️ Architecture cible

```text
main.py                        # Point d'entrée classique (arrera_gazelle)
main_modern.py                 # Point d'entrée moderne (arrera_gazelle_modern)
arrera_gazelle/                # Package classique (500x400)
├── __init__.py
├── arrera_gazelle.py
└── sections/
arrera_gazelle_modern/         # Package moderne responsive (550x700+)
├── __init__.py
├── arrera_gazelle_modern.py
└── sections/
    ├── __init__.py
    ├── base_modern_section.py
    ├── general_modern.py
    ├── user_modern.py
    ├── gps_modern.py
    ├── ia_modern.py
    ├── search_modern.py
    ├── software_modern.py
    ├── web_modern.py
    ├── github_modern.py
    └── micro_modern.py
```

---

## 📋 Checklist des tâches

### 1. Socle responsive & Orchestrateur (`arrera_gazelle_modern.py`)
- [x] **Layout fluide sans dimensions fixes ni `.place()`** :
  - Conteneur racine en `pack(fill="both", expand=True)` et grille en `sticky="nsew"` (`weight=1`).
- [x] **Navigation adaptative (Breakpoint `< 680 px` / `>= 680 px` via `<Configure>`)** :
  - **Largeur `< 680 px`** (ex. `550×700`) : barre de navigation compacte en haut (sélecteur de catégorie + bouton Retour) pour laisser un maximum de largeur aux cartes.
  - **Largeur `>= 680 px`** : passage automatique en **Split-View** (sidebar fixe ~195 px à gauche avec icône assistant + catégories en *pills* arrondies + bouton Retour en bas ; zone de contenu scrollable à droite).
- [x] **API publique compatible** :
  - Implémenter `active()`, `passFNCQuit(fnc)`, `passFNCBTNIcon(fnc)`, `clearAllFrame()`, `gettigerWordSet()`.
  - Respecter les flags de `conf-setting.json` (`github_integration`, `micro_use`, `iconSoft`, `listGenre`, `listMoteurRecherche`).

### 2. Base des pages en cartes (`modern_sections/base_modern_section.py`)
- [x] Créer `BaseModernSection` s'appuyant sur un `aScrollableFrame` extensible (`pack(fill="both", expand=True)`).
- [x] Ajouter un helper `_create_card(title, subtitle="")` créant une carte `aFrame` arrondie (`fill="x"`, `padx=14, pady=7`) utilisant les couleurs du thème actif `arrera-tk`.
- [x] Optimiser les performances : aucun `.update()`, réutilisation des `aOptionMenu` via `.setValues(...)`.

### 3. Implémentation des pages (`modern_sections/`)
- [x] **Général (`general_modern.py`)**
- [x] **Utilisateur (`user_modern.py`)**
- [x] **Adresses (`gps_modern.py`)**
- [x] **Intelligence Artificielle (`ia_modern.py`)**
- [x] **Recherche (`search_modern.py`)**
- [x] **Logiciels externes (`software_modern.py`)**
- [x] **Raccourcis Internet (`web_modern.py`)**
- [x] **GitHub (`github_modern.py`)**
- [x] **Micro & Voix (`micro_modern.py`)**

### 4. Packaging, Tests & Documentation
- [x] Exposer `arrera_gazelle_modern` dans `arrera_gazelle/__init__.py`.
- [x] Mettre à jour `src/setting_assistant.py` pour tester la présentation moderne (`windows.minsize(550, 700)` sans `maxsize`).
- [x] Documenter `arrera_gazelle_modern` et l'installation séparée des 2 packages dans `README.md` et `README_en.md`.
