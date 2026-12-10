from dataclasses import dataclass, field
from typing import List


@dataclass
class confGazelle:
    """Configuration Python pour les interfaces Arrera Gazelle (classique et moderne)."""

    iconSoft: str = ""
    github_integration: bool = True
    micro_use: bool = True
    listGenre: List[str] = field(default_factory=lambda: ["monsieur", "madame", "maitre"])
    listMoteurRecherche: List[str] = field(
        default_factory=lambda: [
            "google",
            "brave",
            "duckduckgo",
            "qwant",
            "ecosia",
            "bing",
            "perplexity",
        ]
    )
