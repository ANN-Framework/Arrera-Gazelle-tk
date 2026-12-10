import threading as th
from tkinter import messagebox
from arrera_tk import aButton, aFrame, aLabel, aOptionMenu, aSwicht
from .base_modern_section import BaseModernSection


class MicroModernSection(BaseModernSection):
    """Microphone, wake-word voice prints, and Piper TTS voice selection page."""

    def __init__(self, parent, windows, gest_user, arr_voice):
        super().__init__(parent, windows, gest_user)
        self.__arrVoice = arr_voice
        self.__thread_vp = th.Thread()
        self.__var_out_trigger = 0
        self.__out_text_micro = ""
        self._build_ui()

    def _build_ui(self):
        self._add_page_header("Micro & Voix", "Audio, synthèse vocale Piper TTS et empreintes vocales")

        # Card 1: Micro sound
        sound_body = self._create_card("Son à l'écoute du micro")
        self.__switch_sound = aSwicht(
            sound_body,
            text="Émettre un son lorsque le micro s'active",
            default_value=False,
            command=self.__toggle_sound,
        )
        self.__switch_sound.pack(anchor="w")

        # Card 2: Piper TTS voice
        voice_body = self._create_card("Voix de l'assistant (Piper TTS)")
        self.__menu_voice = aOptionMenu(voice_body, value=[])
        self.__menu_voice.pack(fill="x", pady=(2, 10))
        self.__btn_save_voice = aButton(
            voice_body, text="Enregistrer la voix", height=34, command=self.__save_voice
        )
        self.__btn_save_voice.pack(anchor="e")

        # Card 3: Trigger words / voice prints
        vp_body = self._create_card(
            "Empreintes vocales (mots de déclenchement)",
            "Jusqu'à 3 mots de déclenchement configurables",
        )
        self.__lbl_vp_status = aLabel(vp_body, text="", font=("Roboto", 12), justify="left")
        self.__lbl_vp_status.pack(anchor="w", pady=(0, 8))

        self.__vp_rows = []
        for idx in range(1, 4):
            row = aFrame(vp_body, fg_color="transparent")
            row.pack(fill="x", pady=3)
            lbl = aLabel(row, text=f"Empreinte {idx} :", font=("Roboto", 13, "bold"), justify="left")
            lbl.pack(side="left")
            btn_action = aButton(row, text="Enregistrer", width=100, height=30)
            btn_action.pack(side="right")
            self.__vp_rows.append((lbl, btn_action))

    def is_trigger_word_set(self) -> bool:
        return len(self._gestUser.getListWord()) != 0

    def _refresh(self):
        if self._gestUser.getSoundMicro() == "1":
            self.__switch_sound.setOn()
        else:
            self.__switch_sound.setOff()

        voices = self._gestUser.get_list_voice_available() or []
        self.__menu_voice.setValues(voices)
        current_voice = self._gestUser.get_voice_selected()
        if current_voice and current_voice in voices:
            self.__menu_voice.set(current_voice)
        self.__btn_save_voice.configure(state="normal" if voices else "disabled")

        words = self._gestUser.getListWord()
        for idx, (lbl, btn) in enumerate(self.__vp_rows):
            if idx < len(words):
                lbl.configure(text=f"Empreinte {idx + 1} : {words[idx]}")
                btn.configure(
                    text="Supprimer",
                    state="normal",
                    command=lambda w=words[idx]: self.__delete_word(w),
                )
            elif idx == len(words):
                lbl.configure(text=f"Empreinte {idx + 1} : Non configurée")
                btn.configure(
                    text="Enregistrer",
                    state="normal",
                    command=self.__start_record,
                )
            else:
                lbl.configure(text=f"Empreinte {idx + 1} : Non configurée")
                btn.configure(text="Enregistrer", state="disabled")

    def __toggle_sound(self):
        self._gestUser.setSoundMicro(bool(self.__switch_sound.getValue()))
        self._refresh()

    def __save_voice(self):
        voice = self.__menu_voice.getValue()
        if self._gestUser.set_voice(voice):
            messagebox.showinfo("Paramètres", f"La voix '{voice}' a bien été enregistrée.")
        else:
            messagebox.showerror("Erreur", "Impossible d'enregistrer cette voix.")

    def __start_record(self):
        if self.__thread_vp.is_alive():
            return
        self.__lbl_vp_status.configure(text="Écoute en cours... Dites votre mot de déclenchement.")
        self.__thread_vp = th.Thread(target=self.__record_worker)
        self.__thread_vp.start()
        self._windows.after(100, self.__poll_record)

    def __record_worker(self):
        self.__var_out_trigger = self.__arrVoice.listen()
        if self.__var_out_trigger == 0:
            self.__out_text_micro = self.__arrVoice.getTextMicro()

    def __poll_record(self):
        if self.__thread_vp.is_alive():
            self._windows.after(100, self.__poll_record)
            return
        self.__lbl_vp_status.configure(text="")
        if self.__var_out_trigger == 0 and self.__out_text_micro:
            if messagebox.askyesno(
                "Empreinte vocale",
                f"Mot détecté : '{self.__out_text_micro}'.\nVoulez-vous l'enregistrer ?",
            ):
                if self._gestUser.addWord(self.__out_text_micro):
                    messagebox.showinfo("Paramètres", "Le mot déclencheur a bien été enregistré.")
        else:
            messagebox.showerror("Erreur", "Impossible de reconnaître le mot déclencheur.")
        self._refresh()

    def __delete_word(self, word: str):
        if self._gestUser.removeWord(word):
            messagebox.showinfo("Paramètres", f"Le mot '{word}' a bien été supprimé.")
        else:
            messagebox.showinfo("Paramètres", "Le mot déclencheur n'a pas pu être supprimé.")
        self._refresh()
