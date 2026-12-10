import webbrowser
from tkinter import END, messagebox
from arrera_tk import aButton, aFrame, aLabel
from .base_modern_section import BaseModernSection


class GithubModernSection(BaseModernSection):
    """GitHub token management page."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Intégration GitHub", "Connexion via token personnel GitHub")

        body = self._create_card("Token d'accès GitHub")
        self.__lbl_state = aLabel(body, text="", font=("Roboto", 12), justify="left")
        self.__lbl_state.pack(anchor="w", pady=(0, 8))

        self.__entry_token = self._create_field(body, "Nouveau token GitHub")

        btns = aFrame(body, fg_color="transparent")
        btns.pack(fill="x", pady=(4, 0))
        aButton(btns, text="Générer un token", height=34, command=self.__open_github_tokens).pack(
            side="left", padx=(0, 8)
        )
        aButton(btns, text="Enregistrer", height=34, command=self.__save_token).pack(
            side="left", padx=(0, 8)
        )
        self.__btn_del = aButton(btns, text="Supprimer", height=34, command=self.__del_token)
        self.__btn_del.pack(side="left")

    def _refresh(self):
        has_token = self._gestUser.getTokenGithub() != ""
        if has_token:
            self.__lbl_state.configure(text="Statut : Token GitHub enregistré")
            self.__btn_del.configure(state="normal")
        else:
            self.__lbl_state.configure(text="Statut : Aucun token enregistré")
            self.__btn_del.configure(state="disabled")

    @staticmethod
    def __open_github_tokens():
        webbrowser.open("https://github.com/settings/tokens/new")

    def __save_token(self):
        token = self.__entry_token.get().strip()
        if not token:
            messagebox.showerror("Erreur", "Le token ne peut pas être vide")
            return
        if self._gestUser.setTokenGithub(token):
            messagebox.showinfo("Paramètres", "Le token a bien été enregistré")
        self.__entry_token.delete(0, END)
        self._refresh()

    def __del_token(self):
        if self._gestUser.delTokenGithub():
            messagebox.showinfo("Paramètres", "Le token GitHub a bien été supprimé")
        self._refresh()
