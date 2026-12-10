from typing import Union
import customtkinter as ctk
from arrera_tk import aEntry, aFrame, aLabel, aScrollableFrame, aTk, aTopLevel


class BaseModernSection:
    """Base class for responsive card-based modern settings pages."""

    def __init__(self, parent: aFrame, windows: Union[aTk, aTopLevel], gest_user):
        self._parent = parent
        self._windows = windows
        self._gestUser = gest_user
        self._scroll = aScrollableFrame(self._parent, corner_radius=0, fg_color="transparent")

    def show(self):
        self._refresh()
        self._scroll.pack(fill="both", expand=True)

    def hide(self):
        self._scroll.pack_forget()

    def _refresh(self):
        """Hook called right before displaying the section."""

    def _add_page_header(self, title: str, subtitle: str = ""):
        header = aFrame(self._scroll, fg_color="transparent")
        header.pack(fill="x", padx=16, pady=(14, 6))
        lbl = aLabel(header, text=title, police_size=22, justify="left")
        lbl.pack(anchor="w")
        if subtitle:
            sub = aLabel(
                header,
                text=subtitle,
                font=("Roboto", 12),
                justify="left",
                text_color=("gray40", "gray70"),
            )
            sub.pack(anchor="w", pady=(2, 0))

    def _create_card(self, title: str, subtitle: str = "") -> aFrame:
        card_color = ctk.ThemeManager.theme["CTkFrame"].get("top_fg_color", None)
        border_color = ctk.ThemeManager.theme["CTkFrame"].get("border_color", None)
        card = aFrame(
            self._scroll,
            fg_color=card_color,
            corner_radius=14,
            border_width=1,
            border_color=border_color,
        )
        card.pack(fill="x", padx=14, pady=7)

        lbl_title = aLabel(card, text=title, police_size=16, justify="left")
        lbl_title.pack(anchor="w", padx=14, pady=(12, 2))

        if subtitle:
            lbl_sub = aLabel(
                card,
                text=subtitle,
                font=("Roboto", 12),
                justify="left",
                text_color=("gray40", "gray70"),
            )
            lbl_sub.pack(anchor="w", padx=14, pady=(0, 4))

        body = aFrame(card, fg_color="transparent")
        body.pack(fill="x", padx=14, pady=(6, 14))
        return body

    @staticmethod
    def _create_field(parent: aFrame, label_text: str) -> aEntry:
        lbl = aLabel(parent, text=label_text, font=("Roboto", 13, "bold"), justify="left")
        lbl.pack(anchor="w", pady=(4, 2))
        entry = aEntry(parent, height=34)
        entry.pack(fill="x", pady=(0, 6))
        return entry
