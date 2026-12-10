# TODO — Arrera Gazelle Modern (Style Gemini / Paramètres Android)

Ce document décrit le plan d'implémentation de la **deuxième présentation** des paramètres d'Arrera Gazelle (`arrera_gazelle_modern`), inspirée de **Gemini / Paramètres Android**, **100 % responsive** à partir de **550×700** minimum.

---

## 🎯 Objectifs principaux

1. **Même package Python (`arrera-gazelle`)** : exposer `arrera_gazelle_modern` aux côtés de `arrera_gazelle` dans `arrera_gazelle/__init__.py` (aucune nouvelle dépendance pip pour les assistants).
2. **Même contrat public** : conserver exactement les mêmes méthodes que la version classique (`__init__(windows, gest, file_setting)`, `active()`, `passFNCQuit()`, `passFNCBTNIcon()`, `clearAllFrame()`, `gettigerWordSet()`).
3. **Interface responsive (`550×700` minimum)** : affichage fluide en format portrait (`minsize(550, 700)`, sans `maxsize`) et en grand format lors du redimensionnement.
4. **Performance macOS / `arrera-tk`** : zéro appel à `.update()` bloquant, réutilisation des `aOptionMenu` via `.setValues(...)` sans recréation de widgets.

---

## 🏗️ Architecture cible

```text
arrera_gazelle/
├── __init__.py                # Exporte arrera_gazelle et arrera_gazelle_modern
├── arrera_gazelle.py          # Présentation grille 4x4 (existante)
├── sections/                  # Sections classiques (500x400)
├── arrera_gazelle_modern.py   # Orchestrateur responsive (navigation + breakpoint)
└── modern_sections/           # Pages en cartes scrollables
    ├── __init__.py
    ├── base_modern_section.py # Base (aScrollableFrame fluide + helper de cartes)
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
- [ ] **Layout fluide sans dimensions fixes ni `.place()`** :
  - Conteneur racine en `pack(fill="both", expand=True)` et grille en `sticky="nsew"` (`weight=1`).
- [ ] **Navigation adaptative (Breakpoint `< 680 px` / `>= 680 px` via `<Configure>`)** :
  - **Largeur `< 680 px`** (ex. `550×700`) : barre de navigation compacte en haut (sélecteur de catégorie + bouton Retour) pour laisser un maximum de largeur aux cartes.
  - **Largeur `>= 680 px`** : passage automatique en **Split-View** (sidebar fixe ~190 px à gauche avec icône assistant + catégories en *pills* arrondies + bouton Retour en bas ; zone de contenu scrollable à droite).
- [ ] **API publique compatible** :
  - Implémenter `active()`, `passFNCQuit(fnc)`, `passFNCBTNIcon(fnc)`, `clearAllFrame()`, `gettigerWordSet()`.
  - Respecter les flags de `conf-setting.json` (`github_integration`, `micro_use`, `iconSoft`, `listGenre`, `listMoteurRecherche`).

### 2. Base des pages en cartes (`modern_sections/base_modern_section.py`)
- [ ] Créer `BaseModernSection` s'appuyant sur un `aScrollableFrame` extensible (`grid(sticky="nsew")`).
- [ ] Ajouter un helper `_create_card(title, subtitle="")` créant une carte `aFrame` arrondie (`fill="x"`, `padx=12, pady=6`) utilisant les couleurs du thème actif `arrera-tk`.
- [ ] Optimiser les performances : aucun `.update()`, réutilisation des `aOptionMenu` via `.setValues(...)`.

### 3. Implémentation des pages (`modern_sections/`)
- [ ] **Général (`general_modern.py`)** :
  - Carte Dossier de travail Arrera Work (état actuel + configurer/supprimer via `filedialog`).
  - Carte Dossier de téléchargement (état actuel + configurer/supprimer via `filedialog`).
  - Carte Historique (switch `Activer l'historique`).
- [ ] **Utilisateur (`user_modern.py`)** :
  - Carte Identité (champs Prénom, Nom + bouton Enregistrer).
  - Carte Civilité / Genre (`aOptionMenu` + bouton Enregistrer).
- [ ] **Adresses (`gps_modern.py`)** :
  - Carte Adresse Domicile (Rue, Code Postal, Ville pré-remplis + Enregistrer).
  - Carte Adresse Travail (Rue, Code Postal, Ville pré-remplis + Enregistrer).
- [ ] **Intelligence Artificielle (`ia_modern.py`)** :
  - Carte Mode IA & Modèle actif (switch d'activation, `aOptionMenu` des modèles téléchargés via `.setValues()`, boutons Activer / Supprimer).
  - Carte Catalogue officiel (liste des modèles non téléchargés avec badge `[Recommandé]` et bouton Télécharger en thread).
  - Carte Modèle personnalisé GGUF (Nom, URL `.gguf`, Description + téléchargement en thread).
- [ ] **Recherche (`search_modern.py`)** :
  - Carte Moteur de recherche (`aOptionMenu` + Enregistrer).
- [ ] **Logiciels externes (`software_modern.py`)** :
  - Carte Ajouter un logiciel (Nom + sélection exécutable via `filedialog`).
  - Carte Logiciels enregistrés (liste + suppression directe).
- [ ] **Raccourcis Internet (`web_modern.py`)** :
  - Carte Ajouter un raccourci (Nom + URL + Ajouter).
  - Carte Raccourcis enregistrés (liste + suppression).
- [ ] **GitHub (`github_modern.py`)** :
  - Carte Token GitHub (état, lien génération token, saisie/enregistrement ou suppression).
- [ ] **Micro & Voix (`micro_modern.py`)** :
  - Carte Son du micro (switch Activer/Désactiver).
  - Carte Voix Piper TTS (`aOptionMenu` via `.setValues()` + Enregistrer).
  - Carte Empreintes vocales (1, 2, 3 : enregistrer en thread, voir le mot, supprimer).

### 4. Packaging, Tests & Documentation
- [ ] Exposer `arrera_gazelle_modern` dans `arrera_gazelle/__init__.py`.
- [ ] Mettre à jour `src/setting_assistant.py` pour pouvoir tester la présentation moderne (`windows.minsize(550, 700)` sans `maxsize`).
- [ ] Documenter `arrera_gazelle_modern` dans `README.md` et `README_en.md`.
