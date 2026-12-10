import threading as th
from tkinter import END, messagebox
import customtkinter as ctk
from arrera_tk import aButton, aFrame, aLabel, aOptionMenu, aSwicht
from .base_modern_section import BaseModernSection


class IAModernSection(BaseModernSection):
    """AI models management page (toggle, selection, catalog, custom GGUF)."""

    def __init__(self, parent, windows, gest_user):
        super().__init__(parent, windows, gest_user)
        self.__thread_download = th.Thread()
        self.__thread_custom = th.Thread()
        self.__custom_success = False
        self.__is_downloading = False
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Intelligence Artificielle", "Modèles locaux GGUF et activation du mode IA")

        # Status banner when downloading
        self.__lbl_status = aLabel(
            self._scroll,
            text="",
            font=("Roboto", 13, "bold"),
            justify="left",
        )

        # Card 1: Active model & switch
        active_body = self._create_card("Mode IA et modèle actif")
        self.__switch_ia = aSwicht(
            active_body,
            text="Activer le mode IA",
            default_value=False,
            command=self.__toggle_ia,
        )
        self.__switch_ia.pack(anchor="w", pady=(0, 10))

        self.__menu_models = aOptionMenu(active_body, value=[])
        self.__menu_models.pack(fill="x", pady=(0, 8))

        btns_row = aFrame(active_body, fg_color="transparent")
        btns_row.pack(fill="x")
        self.__btn_select = aButton(
            btns_row, text="Utiliser ce modèle", height=34, command=self.__set_model
        )
        self.__btn_select.pack(side="left", padx=(0, 8))
        self.__btn_delete = aButton(
            btns_row, text="Supprimer", height=34, command=self.__delete_model
        )
        self.__btn_delete.pack(side="left")

        # Card 2: Official catalog
        self.__catalog_body = self._create_card(
            "Catalogue officiel", "Modèles GGUF disponibles au téléchargement"
        )

        # Card 3: Custom GGUF
        custom_body = self._create_card(
            "Modèle personnalisé (GGUF)", "Télécharger un modèle GGUF depuis une URL directe"
        )
        self.__e_custom_name = self._create_field(custom_body, "Nom du modèle")
        self.__e_custom_url = self._create_field(custom_body, "URL directe (.gguf)")
        self.__e_custom_desc = self._create_field(custom_body, "Description (optionnel)")
        self.__btn_custom_dl = aButton(
            custom_body,
            text="Télécharger le modèle personnalisé",
            height=34,
            command=self.__download_custom,
        )
        self.__btn_custom_dl.pack(anchor="e", pady=(4, 0))

    def _refresh(self):
        current = self._gestUser.get_ia_model()
        if current and current.strip():
            self.__switch_ia.setOn()
        else:
            self.__switch_ia.setOff()

        downloaded = self._gestUser.get_model_downloaded() or []
        self.__menu_models.setValues(downloaded)

        recommended = self._gestUser.get_recommended_ia_model()
        if current and current in downloaded:
            self.__menu_models.set(current)
        elif recommended in downloaded:
            self.__menu_models.set(recommended)

        state = "normal" if (downloaded and not self.__is_downloading) else "disabled"
        self.__btn_select.configure(state=state)
        self.__btn_delete.configure(state=state)

        self.__rebuild_catalog(downloaded, recommended)

    def __rebuild_catalog(self, downloaded: list, recommended: str):
        for w in self.__catalog_body.winfo_children():
            w.destroy()

        available = [m for m in self._gestUser.get_list_model_ia_available() if m not in downloaded]
        if not available:
            aLabel(
                self.__catalog_body,
                text="Tous les modèles du catalogue sont déjà téléchargés.",
                font=("Roboto", 12),
                justify="left",
            ).pack(anchor="w")
            return

        card_color = ctk.ThemeManager.theme["CTkFrame"].get("fg_color", None)
        border_color = ctk.ThemeManager.theme["CTkFrame"].get("border_color", None)

        for model in available:
            data = self._gestUser.get_data_model_ia_available(model)
            item = aFrame(
                self.__catalog_body,
                fg_color=card_color,
                corner_radius=10,
                border_width=1,
                border_color=border_color,
            )
            item.pack(fill="x", pady=4)
            item.columnconfigure(0, weight=1)
            item.columnconfigure(1, weight=0)

            rec_tag = " [Recommandé]" if model == recommended else ""
            aLabel(
                item,
                text=f"{data[0]}{rec_tag} ({model})",
                font=("Roboto", 13, "bold"),
                justify="left",
            ).grid(row=0, column=0, sticky="w", padx=10, pady=(6, 2))

            aLabel(
                item,
                text=data[2],
                font=("Roboto", 11),
                wraplength=280,
                justify="left",
            ).grid(row=1, column=0, sticky="w", padx=10, pady=(0, 6))

            btn_state = "disabled" if self.__is_downloading else "normal"
            aButton(
                item,
                text="Télécharger",
                width=95,
                height=30,
                state=btn_state,
                command=lambda m=model: self.__download_model(m),
            ).grid(row=0, column=1, rowspan=2, padx=10, pady=6, sticky="e")

    def __toggle_ia(self):
        enabled = bool(self.__switch_ia.getValue())
        if enabled:
            current = self._gestUser.get_ia_model()
            if not current or not current.strip():
                downloaded = self._gestUser.get_model_downloaded()
                if not downloaded:
                    messagebox.showwarning(
                        "Intelligence Artificielle",
                        "Aucun modèle n'a été téléchargé.\nVeuillez télécharger un modèle avant d'activer le mode IA.",
                    )
                    self.__switch_ia.setOff()
                    return
                recommended = self._gestUser.get_recommended_ia_model()
                chosen = recommended if recommended in downloaded else downloaded[0]
                if self._gestUser.set_ia_model(chosen):
                    messagebox.showinfo("Intelligence Artificielle", f"Mode IA activé avec : {chosen}")
                else:
                    messagebox.showerror("Erreur", "Impossible d'activer le mode IA.")
                    self.__switch_ia.setOff()
        else:
            self._gestUser.set_ia_model("")
            messagebox.showinfo("Intelligence Artificielle", "Mode IA désactivé (modèle déchargé)")
        self._refresh()

    def __set_model(self):
        model = self.__menu_models.getValue()
        if not model:
            return
        if self._gestUser.set_ia_model(model):
            messagebox.showinfo("Paramètres", f"Le modèle '{model}' a bien été sélectionné et activé")
        else:
            messagebox.showerror("Erreur", "Impossible de charger le modèle sélectionné")
        self._refresh()

    def __delete_model(self):
        model = self.__menu_models.getValue()
        if not model:
            return
        if messagebox.askyesno(
            "Supprimer",
            f"Voulez-vous vraiment supprimer le modèle '{model}' de votre ordinateur ?",
        ):
            if self._gestUser.get_ia_model() == model:
                self._gestUser.set_ia_model("")
            if self._gestUser.del_ia_model(model):
                messagebox.showinfo("Paramètres", f"Le modèle '{model}' a bien été supprimé")
            else:
                messagebox.showerror("Erreur", "Impossible de supprimer le modèle")
            self._refresh()

    def __set_downloading_state(self, downloading: bool, label: str = ""):
        self.__is_downloading = downloading
        self.__btn_custom_dl.configure(state="disabled" if downloading else "normal")
        if downloading:
            self.__lbl_status.configure(text=label)
            self.__lbl_status.pack(anchor="w", padx=16, pady=(0, 4))
        else:
            self.__lbl_status.pack_forget()
        self._refresh()

    def __download_model(self, model: str):
        if self.__is_downloading:
            return
        self.__set_downloading_state(True, f"Téléchargement de '{model}' en cours...")
        self.__thread_download = th.Thread(target=self._gestUser.download_ia_model, args=(model,))
        self.__thread_download.start()
        self._windows.after(100, self.__poll_download)

    def __poll_download(self):
        if self.__thread_download.is_alive():
            self._windows.after(100, self.__poll_download)
        else:
            self.__set_downloading_state(False)
            messagebox.showinfo("Paramètres", "Le modèle a bien été téléchargé")

    def __download_custom(self):
        if self.__is_downloading:
            return
        name = self.__e_custom_name.get().strip()
        url = self.__e_custom_url.get().strip()
        desc = self.__e_custom_desc.get().strip()

        if not name or not url:
            messagebox.showerror("Erreur", "Veuillez renseigner le nom et l'URL du modèle.")
            return

        self.__custom_success = False
        self.__set_downloading_state(True, f"Téléchargement du modèle personnalisé '{name}'...")
        self.__thread_custom = th.Thread(target=self.__run_custom, args=(name, url, desc))
        self.__thread_custom.start()
        self._windows.after(100, self.__poll_custom)

    def __run_custom(self, name: str, url: str, desc: str):
        self.__custom_success = self._gestUser.download_custom_ia_model(name, url, desc)

    def __poll_custom(self):
        if self.__thread_custom.is_alive():
            self._windows.after(100, self.__poll_custom)
        else:
            self.__set_downloading_state(False)
            if self.__custom_success:
                self.__e_custom_name.delete(0, END)
                self.__e_custom_url.delete(0, END)
                self.__e_custom_desc.delete(0, END)
                messagebox.showinfo("Paramètres", "Le modèle personnalisé a bien été téléchargé.")
            else:
                messagebox.showerror(
                    "Erreur",
                    "Échec du téléchargement du modèle personnalisé.\nVérifiez l'URL (.gguf) et votre connexion.",
                )
