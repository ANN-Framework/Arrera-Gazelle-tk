import threading as th
from tkinter import messagebox
from arrera_tk import aButton, aFrame, aLabel, aOptionMenu
from .base_section import BaseSection


class MicroSection(BaseSection):
    """Microphone, wake-word voice prints, and Piper TTS voice selection section."""

    def __init__(self, windows, gest_user, arr_voice, on_open_section, back_frame):
        super().__init__(windows, gest_user, on_open_section, back_frame)
        self.__arrVoice = arr_voice
        self.__thread_save_voice_print = th.Thread()
        self.__var_out_trigger = 0
        self.__out_text_micro = ""
        self._build_ui()

    def _build_ui(self):
        self.__welcome_frame = aFrame(self._frame, width=500, height=330)
        self.__sound_frame = aFrame(self._frame, width=500, height=330)
        self.__trigger_word_frame = aFrame(self._frame, width=500, height=330)
        self.__voice_print_frame = aFrame(self._frame, width=500, height=330)
        self.__during_save_frame = aFrame(self._frame, width=500, height=330)
        self.__view_save_frame = aFrame(self._frame, width=500, height=330)
        self.__view_word_save_frame = aFrame(self._frame, width=500, height=330)
        self.__voice_frame = aFrame(self._frame, width=500, height=330)

        titles = [
            aLabel(self.__welcome_frame, text="Gestion du microphone", police_size=25),
            aLabel(self.__sound_frame, text="Son émis à l'écoute du micro", police_size=25),
            aLabel(
                self.__trigger_word_frame,
                text="Définition du mot\nde déclenchement du micro",
                police_size=25,
            ),
            aLabel(self.__view_save_frame, text="Enregistrement de l'empreinte vocale", police_size=25),
            aLabel(self.__view_word_save_frame, text="Mots enregistrés"),
        ]
        self.__label_voice_print = aLabel(
            self.__voice_print_frame, text="Empreinte vocale", police_size=25
        )
        self.__label_word_voice_print = aLabel(self.__view_save_frame, text="", police_size=20)
        self.__label_word_view_save = aLabel(self.__view_word_save_frame, text="", police_size=15)
        label_during_save = aLabel(
            self.__during_save_frame,
            text="Dites le mot de déclenchement que vous voulez",
            police_size=15,
        )

        btn_sound = aButton(self.__welcome_frame, text="Son\némis", command=self.__view_sound)
        btn_trigger = aButton(
            self.__welcome_frame, text="Empreinte\nvocale", command=self.__view_trigger_word
        )
        btn_voice = aButton(
            self.__welcome_frame, text="Voix\nPiper TTS", command=self.__view_voice
        )

        self.__btn_sound_state = aButton(
            self.__sound_frame, text="", command=self.__change_micro_sound
        )

        btn_back_micro = [
            aButton(self.__sound_frame, text="Retour", command=self.show),
            aButton(self.__trigger_word_frame, text="Retour", command=self.show),
        ]

        self.__btn_vp1 = aButton(
            self.__trigger_word_frame,
            text="Empreinte\nvocale 1",
            command=lambda: self.__view_voice_print(1),
        )
        self.__btn_vp2 = aButton(
            self.__trigger_word_frame,
            text="Empreinte\nvocale 2",
            command=lambda: self.__view_voice_print(2),
        )
        self.__btn_vp3 = aButton(
            self.__trigger_word_frame,
            text="Empreinte\nvocale 3",
            command=lambda: self.__view_voice_print(3),
        )

        btn_save_vp_word = aButton(
            self.__view_save_frame, text="Sauvegarder", command=self.__save_trigger_word
        )
        btn_back_vp = [
            aButton(self.__voice_print_frame, text="Retour", command=self.__view_trigger_word),
            aButton(self.__view_save_frame, text="Annuler", command=self.show),
        ]
        btn_retour_view_word = aButton(
            self.__view_word_save_frame, text="Retour", command=self.__view_trigger_word
        )

        self.__btn_save_vp = aButton(
            self.__voice_print_frame, text="Enregistrer", command=self.__save_voice_print
        )
        self.__btn_suppr_vp = aButton(self.__voice_print_frame, text="Supprimer")
        self.__btn_view_vp = aButton(self.__voice_print_frame, text="Voir le mot")

        # Piper TTS voice selection
        label_title_voice = aLabel(
            self.__voice_frame, text="Choix de la voix\n(Piper TTS)", police_size=25
        )
        self.__menu_voice = aOptionMenu(self.__voice_frame, value=[""])
        btn_valider_voice = aButton(self.__voice_frame, text="Valider", command=self.__save_voice)
        btn_back_voice = aButton(self.__voice_frame, text="Retour", command=self.show)

        for t in titles:
            t.placeTopCenter()

        self.__label_voice_print.placeTopCenter()
        self.__label_word_voice_print.placeCenter()
        btn_save_vp_word.placeBottomLeft()
        btn_retour_view_word.placeBottomRight()
        self.__label_word_view_save.placeCenter()
        label_during_save.placeCenter()

        btn_sound.placeRightCenter()
        btn_trigger.placeLeftCenter()
        btn_voice.placeBottomCenter()

        self.__btn_sound_state.placeCenter()

        for b in btn_back_micro:
            b.placeBottomCenter()
        for b in btn_back_vp:
            b.placeBottomRight()

        label_title_voice.placeTopCenter()
        self.__menu_voice.placeCenter()
        btn_valider_voice.placeBottomRight()
        btn_back_voice.placeBottomLeft()

    def __hide_subframes(self):
        self.__welcome_frame.pack_forget()
        self.__sound_frame.pack_forget()
        self.__trigger_word_frame.pack_forget()
        self.__voice_print_frame.pack_forget()
        self.__during_save_frame.pack_forget()
        self.__view_save_frame.pack_forget()
        self.__view_word_save_frame.pack_forget()
        self.__voice_frame.pack_forget()

    def show(self):
        self._begin_show()
        self.__hide_subframes()
        self.__welcome_frame.pack()
        self._windows.update()

    def is_trigger_word_set(self) -> bool:
        return len(self._gestUser.getListWord()) != 0

    def __view_sound(self):
        self.__hide_subframes()
        self.__sound_frame.pack()
        if self._gestUser.getSoundMicro() == "1":
            self.__btn_sound_state.configure(text="Désactiver le son")
        else:
            self.__btn_sound_state.configure(text="Activer le son")

    def __change_micro_sound(self):
        enable = self._gestUser.getSoundMicro() != "1"
        self._gestUser.setSoundMicro(enable)
        self.show()

    def __view_voice(self):
        self.__hide_subframes()
        list_voices = self._gestUser.get_list_voice_available() or []
        if not list_voices:
            messagebox.showerror("Erreur", "Aucune voix Piper TTS n'est disponible.")
            self.show()
            return

        del self.__menu_voice
        self.__menu_voice = aOptionMenu(self.__voice_frame, value=list_voices)
        current_voice = self._gestUser.get_voice_selected()
        if current_voice and current_voice in list_voices:
            self.__menu_voice.set(current_voice)
        self.__menu_voice.placeCenter()

        self.__voice_frame.pack()
        self._windows.update()

    def __save_voice(self):
        voice = self.__menu_voice.getValue()
        if self._gestUser.set_voice(voice):
            messagebox.showinfo("Paramètres", f"La voix '{voice}' a bien été enregistrée.")
            self.show()
        else:
            messagebox.showerror("Erreur", "Impossible d'enregistrer cette voix.")

    def __view_trigger_word(self):
        self.__hide_subframes()
        self.__trigger_word_frame.pack()

        nb_trigger = len(self._gestUser.getListWord())
        self.__btn_vp1.place_forget()
        self.__btn_vp2.place_forget()
        self.__btn_vp3.place_forget()

        if nb_trigger == 0:
            self.__btn_vp1.placeCenter()
        elif nb_trigger == 1:
            self.__btn_vp1.placeCenterLeft()
            self.__btn_vp2.placeRightCenter()
        else:
            self.__btn_vp1.placeCenterLeft()
            self.__btn_vp2.placeCenter()
            self.__btn_vp3.placeRightCenter()
        self._windows.update()

    def __view_voice_print(self, mode: int):
        self.__hide_subframes()
        self.__voice_print_frame.pack()

        nb = len(self._gestUser.getListWord())
        self.__btn_save_vp.place_forget()
        self.__btn_suppr_vp.place_forget()
        self.__btn_view_vp.place_forget()

        self.__label_voice_print.configure(text=f"Gestion empreinte vocale {mode}")
        if nb == mode - 1:
            self.__btn_save_vp.placeCenter()
        else:
            self.__btn_suppr_vp.placeLeftCenter()
            self.__btn_view_vp.placeRightCenter()
            self.__btn_view_vp.configure(command=lambda m=mode: self.__view_save_word(m))
            self.__btn_suppr_vp.configure(command=lambda m=mode: self.__suppr_trigger_word(m))

    def __save_voice_print(self):
        self.__thread_save_voice_print = th.Thread(target=self.__record_trigger_word)
        self.__thread_save_voice_print.start()
        self.__hide_subframes()
        self.__during_save_frame.pack()
        self._windows.update()
        self._windows.after(100, self.__during_save_voice_print)

    def __record_trigger_word(self):
        self.__var_out_trigger = self.__arrVoice.listen()
        if self.__var_out_trigger == 0:
            self.__out_text_micro = self.__arrVoice.getTextMicro()

    def __during_save_voice_print(self):
        if self.__thread_save_voice_print.is_alive():
            self._windows.after(100, self.__during_save_voice_print)
            self._windows.update()
        else:
            if self.__var_out_trigger == 0:
                self.__hide_subframes()
                self.__view_save_frame.pack()
                self.__label_word_voice_print.configure(
                    text="Mot enregistré : " + self.__out_text_micro
                )
            else:
                self.__voice_print_frame.pack()
            self.__thread_save_voice_print = th.Thread()

    def __save_trigger_word(self):
        self.show()
        if self._gestUser.addWord(self.__out_text_micro):
            messagebox.showinfo("Paramètres", "Le mot déclencheur a bien été enregistré.")

    def __view_save_word(self, mode: int):
        self.__hide_subframes()
        self.__view_word_save_frame.pack()
        self._windows.update()

        word = self._gestUser.getListWord()[mode - 1]
        self.__label_word_view_save.configure(text="Le mot enregistré est : " + word)

    def __suppr_trigger_word(self, mode: int):
        self.show()
        word = self._gestUser.getListWord()[mode - 1]
        if not self._gestUser.removeWord(word):
            messagebox.showinfo("Paramètres", "Le mot déclencheur n'a pas pu être supprimé.")
