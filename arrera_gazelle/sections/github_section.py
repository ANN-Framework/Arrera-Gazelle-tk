import webbrowser
from tkinter import END, messagebox
from arrera_tk import aButton, aEntryLengend, aFrame, aLabel
from .base_section import BaseSection


class GithubSection(BaseSection):
    """GitHub token management section."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__token_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion des accès GitHub", police_size=25),
            aLabel(self.__token_frame, text="Ajout du token GitHub", police_size=25),
        ]

        self.__btnToken = aButton(self.__welcome_frame, size=15)
        self.__eToken = aEntryLengend(self.__token_frame, text="Token GitHub", width=200)

        btn_valider = aButton(self.__token_frame, text="Valider", size=15, command=self.__save_token)
        btn_cancel = aButton(self.__token_frame, text="Annuler", size=15, command=self.show)

        for t in titles:
            t.placeTopCenter()

        self.__eToken.placeCenter()
        self.__btnToken.placeCenter()
        btn_valider.placeBottomLeft()
        btn_cancel.placeBottomRight()

    def show(self):
        self._begin_show()
        if self._gestUser.getTokenGithub() == "":
            self.__btnToken.configure(
                text="Enregistrer le token\nGitHub", command=self.__view_add_token
            )
        else:
            self.__btnToken.configure(
                text="Supprimer le token\nGitHub", command=self.__del_token
            )

        self.__welcome_frame.pack()
        self.__token_frame.pack_forget()
        self._windows.update()

    def __view_add_token(self):
        if not messagebox.askyesno("Paramètres", "Avez-vous généré le token GitHub ?"):
            webbrowser.open("https://github.com/settings/tokens/new")

        self.__welcome_frame.pack_forget()
        self.__token_frame.pack()
        self._frame.pack()
        self._back_frame.pack()
        self._windows.update()

    def __save_token(self):
        token = self.__eToken.getEntry().get()
        if token == "":
            messagebox.showerror("Erreur", "Le token ne peut pas être vide")
        elif self._gestUser.setTokenGithub(token):
            messagebox.showinfo("Paramètres", "Le token a bien été enregistré")

        self.__eToken.getEntry().delete(0, END)
        self.show()

    def __del_token(self):
        if self._gestUser.delTokenGithub():
            messagebox.showinfo("Paramètres", "Le token GitHub a bien été supprimé")
        self.show()
