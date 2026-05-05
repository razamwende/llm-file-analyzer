# LLM File Analyzer

Un outil en ligne de commande qui scanne un projet, envoie chaque fichier source à un LLM pour review, et produit un rapport Markdown structuré avec scores, problèmes détectés et suggestions.

## Fonctionnalités

- Scan récursif d'un répertoire de projet
- Langages supportés : Python, Java, TypeScript, JavaScript, Go, Rust
- Deux backends LLM : **API Anthropic** (claude-haiku) ou **Ollama** (local)
- Analyse par fichier : score qualité (0–10), complexité, problèmes détectés, suggestions concrètes
- Interface terminal enrichie avec barre de progression et tableau des fichiers
- Mode `--dry-run` pour prévisualiser les fichiers sans appeler le LLM
- Génération d'un rapport Markdown propre

## Prérequis

- Python 3.12+
- Une clé API Anthropic **ou** une instance [Ollama](https://ollama.com) en cours d'exécution

## Installation

```bash
git clone https://github.com/your-username/llm-file-analyzer.git
cd llm-file-analyzer
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

Copier le fichier d'environnement exemple et renseigner la clé si vous utilisez Anthropic :

```bash
cp .env.example .env
# Éditer .env et définir ANTHROPIC_API_KEY=votre_clé_ici
```

## Utilisation

```bash
analyze --path <répertoire> [OPTIONS]
```

### Options

| Option | Court | Défaut | Description |
|--------|-------|--------|-------------|
| `--path` | `-p` | *(obligatoire)* | Chemin du projet à analyser |
| `--output` | `-o` | `rapport.md` | Fichier de rapport en sortie |
| `--lang` | `-l` | `all` | Filtrer par langage (`python`, `java`, `typescript`, `javascript`) |
| `--provider` | | `anthropic` | Backend LLM (`anthropic` ou `ollama`) |
| `--dry-run` | | `false` | Scanner les fichiers sans appeler le LLM |

### Exemples

```bash
# Analyser le répertoire courant avec Anthropic (rapide, recommandé)
analyze --path . --provider anthropic

# Analyser uniquement les fichiers Python
analyze --path ./monprojet --lang python --output review.md

# Prévisualiser les fichiers détectés sans appel LLM
analyze --path . --dry-run

# Utiliser un modèle Ollama local
analyze --path . --provider ollama
```

## Backends LLM

### Anthropic (recommandé)

Rapide et précis. Utilise `claude-haiku-4-5`. Nécessite `ANTHROPIC_API_KEY` dans le fichier `.env`.

### Ollama (local)

Fonctionne entièrement hors ligne. Installer Ollama et télécharger un modèle avant utilisation :

```bash
ollama pull qwen2.5-coder:1.5b   # léger et rapide
ollama pull qwen2.5-coder         # meilleure qualité, plus lent
```

Le modèle par défaut est `qwen2.5-coder`. Pour le changer, modifier `analyzer/llm_client.py`.

## Format du rapport

Le rapport Markdown généré contient :

- Un tableau de synthèse : nombre de fichiers analysés, score moyen, nombre total de problèmes
- Une section par fichier avec :
  - Score qualité (🟢 ≥7 · 🟡 ≥4 · 🔴 <4)
  - Résumé en une phrase
  - Liste des problèmes détectés
  - Suggestions d'amélioration concrètes

## Comportement du scanner

- Répertoires ignorés : `node_modules`, `.git`, `__pycache__`, `.venv`, `dist`, `build`, `target`, `.idea`
- Fichiers de plus de 50 Ko ignorés
- Contenu tronqué à 6 000 caractères avant envoi au LLM

## Développement

```bash
pip install -e ".[dev]"
pytest
```

## Licence

MIT
