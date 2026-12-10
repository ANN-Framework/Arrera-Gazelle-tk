import threading as th
from tkinter import END, messagebox
import customtkinter as ctk
from arrera_tk import (
    aButton,
    aEntryLengend,
    aFrame,
    aLabel,
    aOptionMenu,
    aScrollableFrame,
    aSwicht,
)
from .base_section import BaseSection


class IASection(BaseSection):
    """AI models management section (catalog, selection, custom GGUF download, toggle)."""

    def __init__(self, windows, gest_user, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self.__thread_download = th.Thread()
        self.__thread_custom_download = th.Thread()
        self.__custom_download_success = False
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__download_frame = aFrame(self._frame, width=500, height=330)
        self.__choose_frame = aFrame(self._frame, width=500, height=330)
        self.__during_download_frame = aFrame(self._frame, width=500, height=330)
        self.__custom_download_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(
                self.__welcome_frame,
                text="Gestion des modèles \nd'intelligence artificielle",
                police_size=25,
            ),
            aLabel(
                self.__choose_frame,
                text="Choix du modèle \nd'intelligence artificielle",
                police_size=25,
            ),
            aLabel(
                self.__download_frame,
                text="Téléchargement \nd'un modèle d'intelligence artificielle",
                police_size=25,
            ),
        ]

        btn_choix = aButton(
            self.__welcome_frame, text="Choix d'un modèle", command=self.__view_choose
        )
        btn_download = aButton(
            self.__welcome_frame, text="Téléchargement d'un modèle", command=self.__view_download
        )

        self.__btn_enable_ia = aSwicht(
            self.__welcome_frame,
            text="Activer le mode IA",
            default_value=False,
            command=self.__set_enable_ia_mode,
        )

        back_btns = [
            aButton(self.__download_frame, text="Terminer", command=self.show),
            aButton(self.__choose_frame, text="Retour", command=self.show),
        ]

        # Choose model
        self.__menu_choose = aOptionMenu(self.__choose_frame, value=["", ""])
        btn_valider_choose = aButton(
            self.__choose_frame, text="Valider", command=self.__set_model_to_use
        )
        self.__btn_delete_model = aButton(
            self.__choose_frame, text="Supprimer", command=self.__delete_selected_model
        )

        # Catalog download
        self.__download_scroll = aScrollableFrame(
            self.__download_frame, width=460, height=200, corner_radius=8
        )
        label_during = aLabel(
            self.__during_download_frame,
            text="Téléchargement d'un modèle\nen cours...",
            police_size=25,
        )

        # Custom GGUF download
        label_title_custom = aLabel(
            self.__custom_download_frame,
            text="Télécharger un modèle\npersonnalisé (GGUF)",
            police_size=22,
        )
        self.__e_custom_name = aEntryLengend(
            self.__custom_download_frame, text="Nom du modèle", width=300
        )
        self.__e_custom_url = aEntryLengend(
            self.__custom_download_frame, text="URL directe (.gguf)", width=300
        )
        self.__e_custom_desc = aEntryLengend(
            self.__custom_download_frame, text="Description (optionnel)", width=300
        )
        btn_valider_custom = aButton(
            self.__custom_download_frame, text="Télécharger", command=self.__download_custom_model
        )
        btn_back_custom = aButton(
            self.__custom_download_frame, text="Retour", command=self.__view_download
        )
        btn_open_custom = aButton(
            self.__download_frame, text="Modèle personnalisé", command=self.__view_custom_download
        )

        for t in titles:
            t.placeTopCenter()
        for b in back_btns:
            b.placeBottomLeft()

        btn_choix.placeLeftCenter()
        btn_download.placeRightCenter()

        self.__menu_choose.placeCenter()
        btn_valider_choose.placeBottomRight()
        self.__btn_delete_model.placeBottomCenter()

        label_during.placeCenter()
        self.__download_scroll.placeCenter()
        self.__btn_enable_ia.placeBottomCenter()

        label_title_custom.placeTopCenter()
        self.__e_custom_name.placeCenterOnWidth(85)
        self.__e_custom_url.placeCenterOnWidth(145)
        self.__e_custom_desc.placeCenterOnWidth(205)
        btn_valider_custom.placeBottomRight()
        btn_back_custom.placeBottomLeft()
        btn_open_custom.placeBottomRight()

        self.__init_enable_switch()

    def __hide_subframes(self):
        self.__welcome_frame.pack_forget()
        self.__download_frame.pack_forget()
        self.__choose_frame.pack_forget()
        self.__custom_download_frame.pack_forget()
        self.__during_download_frame.pack_forget()

    def __get_state_ia_mode(self) -> bool:
        model = self._gestUser.get_ia_model()
        return bool(model and model.strip() != "")

    def __init_enable_switch(self):
        if self.__get_state_ia_mode():
            self.__btn_enable_ia.setOn()
        else:
            self.__btn_enable_ia.setOff()

    def show(self):
        self._begin_show()
        self.__hide_subframes()
        self.__welcome_frame.pack()
        self.__init_enable_switch()
        self._windows.update()

    def __view_choose(self):
        self._begin_show()
        self.__hide_subframes()

        list_model = self._gestUser.get_model_downloaded()
        if not list_model:
            messagebox.showerror(
                "Erreur", "Aucun modèle n'a été téléchargé.\nVeuillez d'abord en télécharger un."
            )
            self.show()
            return

        del self.__menu_choose
        self.__menu_choose = aOptionMenu(self.__choose_frame, value=list_model)

        current = self._gestUser.get_ia_model()
        recommended = self._gestUser.get_recommended_ia_model()
        if current and current in list_model:
            self.__menu_choose.set(current)
        elif recommended in list_model:
            self.__menu_choose.set(recommended)

        self.__menu_choose.placeCenter()
        self.__choose_frame.pack()
        self._windows.update()

    def __set_model_to_use(self):
        model = self.__menu_choose.getValue()
        if not model:
            return
        if self._gestUser.set_ia_model(model):
            messagebox.showinfo("Paramètres", f"Le modèle '{model}' a bien été sélectionné et activé")
        else:
            messagebox.showerror("Erreur", "Impossible de charger le modèle sélectionné")
        self.__init_enable_switch()
        self.show()

    def __delete_selected_model(self):
        model = self.__menu_choose.getValue()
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
            self.show()

    def __set_enable_ia_mode(self):
        enabled = bool(self.__btn_enable_ia.getValue())
        if enabled:
            current_model = self._gestUser.get_ia_model()
            if not current_model or current_model.strip() == "":
                downloaded = self._gestUser.get_model_downloaded()
                if not downloaded:
                    messagebox.showwarning(
                        "Intelligence Artificielle",
                        "Aucun modèle n'a été téléchargé.\nVeuillez télécharger un modèle avant d'activer le mode IA.",
                    )
                    self.__btn_enable_ia.setOff()
                    return
                recommended = self._gestUser.get_recommended_ia_model()
                chosen = recommended if recommended in downloaded else downloaded[0]
                if self._gestUser.set_ia_model(chosen):
                    messagebox.showinfo(
                        "Intelligence Artificielle", f"Mode IA activé avec le modèle : {chosen}"
                    )
                else:
                    messagebox.showerror("Erreur", "Impossible d'activer le mode IA.")
                    self.__btn_enable_ia.setOff()
        else:
            self._gestUser.set_ia_model("")
            messagebox.showinfo("Intelligence Artificielle", "Mode IA désactivé (modèle déchargé)")

    def __view_download(self):
        self._begin_show()
        self.__hide_subframes()
        self.__download_frame.pack()

        for widget in self.__download_scroll.winfo_children():
            widget.destroy()

        list_model = self._gestUser.get_list_model_ia_available()
        downloaded = self._gestUser.get_model_downloaded() or []

        for model in list_model:
            if model not in downloaded:
                self.__add_download_card(model)

        self._windows.update()

    def __add_download_card(self, model: str):
        model_data = self._gestUser.get_data_model_ia_available(model)
        recommended = self._gestUser.get_recommended_ia_model()

        card_color = ctk.ThemeManager.theme["CTkFrame"].get("top_fg_color", None)
        border_color = ctk.ThemeManager.theme["CTkFrame"].get("border_color", None)
        card = aFrame(
            self.__download_scroll,
            fg_color=card_color,
            corner_radius=12,
            border_width=1,
            border_color=border_color,
        )
        card.pack(fill="x", padx=6, pady=5)
        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=0)

        rec_tag = "[Recommandé]" if model == recommended else ""
        title = aLabel(card, text=f"{model_data[0]}{rec_tag}\n({model})", police_size=15, justify="left")
        title.grid(row=0, column=0, sticky="w", padx=10, pady=(6, 2))

        desc = aLabel(card, text=model_data[2], wraplength=260, justify="left", font=("Roboto", 11))
        desc.grid(row=1, column=0, sticky="w", padx=10, pady=(0, 6))

        btn = aButton(
            card, text="Télécharger", width=95, height=32, command=lambda m=model: self.__download_model(m)
        )
        btn.grid(row=0, column=1, rowspan=2, padx=10, pady=6, sticky="e")

    def __download_model(self, model: str):
        self.__thread_download = th.Thread(target=self._gestUser.download_ia_model, args=(model,))
        self._begin_show()
        self.__hide_subframes()
        self.__during_download_frame.pack()
        self._windows.update()

        self.__thread_download.start()
        self._windows.after(100, self.__update_download_model)

    def __update_download_model(self):
        if self.__thread_download.is_alive():
            self._windows.after(100, self.__update_download_model)
            self._windows.update()
        else:
            messagebox.showinfo("Paramètres", "Le modèle a bien été téléchargé")
            self.show()

    def __view_custom_download(self):
        self._begin_show()
        self.__hide_subframes()

        self.__e_custom_name.getEntry().delete(0, END)
        self.__e_custom_url.getEntry().delete(0, END)
        self.__e_custom_desc.getEntry().delete(0, END)

        self.__custom_download_frame.pack()
        self._windows.update()

    def __download_custom_model(self):
        name = self.__e_custom_name.getEntry().get().strip()
        url = self.__e_custom_url.getEntry().get().strip()
        desc = self.__e_custom_desc.getEntry().get().strip()

        if not name or not url:
            messagebox.showerror("Erreur", "Veuillez renseigner le nom et l'URL du modèle.")
            return

        self.__custom_download_success = False
        self.__thread_custom_download = th.Thread(
            target=self.__run_custom_download, args=(name, url, desc)
        )

        self._begin_show()
        self.__hide_subframes()
        self.__during_download_frame.pack()
        self._windows.update()

        self.__thread_custom_download.start()
        self._windows.after(100, self.__update_custom_download_model)

    def __run_custom_download(self, name: str, url: str, desc: str):
        self.__custom_download_success = self._gestUser.download_custom_ia_model(name, url, desc)

    def __update_custom_download_model(self):
        if self.__thread_custom_download.is_alive():
            self._windows.after(100, self.__update_custom_download_model)
            self._windows.update()
        elif self.__custom_download_success:
            messagebox.showinfo("Paramètres", "Le modèle personnalisé a bien été téléchargé.")
            self.show()
        else:
            messagebox.showerror(
                "Erreur",
                "Échec du téléchargement du modèle personnalisé.\nVérifiez l'URL (.gguf) et votre connexion.",
            )
            self.__view_custom_download()
