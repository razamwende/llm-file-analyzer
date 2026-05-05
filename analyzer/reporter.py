from datetime import datetime
from pathlib import Path


def generate_report(results: list[dict], project_path: str) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    project_name = Path(project_path).name
    scores = [r["analysis"]["score"] for r in results if r["analysis"]["score"] > 0]
    avg_score = sum(scores) / len(scores) if scores else 0
    total_issues = sum(len(r["analysis"]["issues"]) for r in results)

    lines = [
        f"# 📊 Rapport d'analyse — {project_name}",
        f"*Généré le {now}*", "", "---", "",
        "## 📈 Synthèse globale", "",
        "| Métrique | Valeur |",
        "|----------|--------|",
        f"| Fichiers analysés | {len(results)} |",
        f"| Score moyen | {avg_score:.1f}/10 |",
        f"| Problèmes détectés | {total_issues} |",
        "", "---", "", "## 🔍 Détail par fichier", "",
    ]

    for r in results:
        a = r["analysis"]
        score = a["score"]
        emoji = "🟢" if score >= 7 else "🟡" if score >= 4 else "🔴" ""
        lines += [
            f"### {emoji} `{r['filepath']}` — {r['language']} ({score}/10)",
            "", f"**{a['summary']}**", "",
        ]
        if a["issues"]:
            lines += ["**Problèmes :**"] + [f"- {i}" for i in a["issues"]] + [""]
        if a["suggestions"]:
            lines += ["**Suggestions :**"] + [f"- {s}" for s in a["suggestions"]] + [""]
        lines += ["---", ""]
    return "\n".join(lines)


def write_report(content: str, output_path: str):
    Path(output_path).write_text(content, encoding="utf-8")