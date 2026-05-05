from pathlib import Path
SUPPORTED_EXTENSIONS = {
    ".py": "python", ".java": "java",
    ".ts": "typescript", ".js": "javascript",
    ".go": "go", ".rs": "rust",
}

IGNORE_DIRS = {
    "node_modules", ".git", "target", "__pycache__",
    ".venv", "venv", "dist", "build", ".idea"
}

def scan_files(path: str, lang_filter: str = "all") -> list[dict]:
    """Retourne la liste des fichiers de code à analyser."""
    root = Path(path)
    files = []
    for file_path in root.rglob("*"):
        if any(ex in file_path.parts for ex in IGNORE_DIRS):
            continue
        ext = file_path.suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue
        language = SUPPORTED_EXTENSIONS[ext]
        if lang_filter != "all" and language != lang_filter:
            continue
        size_kb = file_path.stat().st_size / 1024
        if size_kb > 50:  # Ignorer les fichiers > 50 Ko
            continue
        files.append({"path": str(file_path), "language": language, "size_kb": round(size_kb, 1)})
    return sorted(files, key=lambda f: f["path"])

def read_file_content(filepath: str, max_chars: int = 6000) -> str:
    """Lit un fichier et tronque si trop long."""
    try:
        content = Path(filepath).read_text(encoding="utf-8", errors="replace")
        if len(content) > max_chars:
            return content[:max_chars] + "\n\n... [fichier tronqué]"
        return content
    except Exception as e:
        return f"[Erreur de lecture : {e}]"