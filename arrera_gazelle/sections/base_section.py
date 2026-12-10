from typing import Callable, Union
from arrera_tk import aFrame, aTk, aTopLevel


class BaseSection:
    """Base class for Arrera Gazelle settings sections."""

    def __init__(
        self,
        windows: Union[aTk, aTopLevel],
        gest_user,
        on_open_section: Callable[[], None],
        back_frame: aFrame,
    ):
        self._windows = windows
        self._gestUser = gest_user
        self._on_open_section = on_open_section
        self._back_frame = back_frame
        self._frame = aFrame(self._windows, width=500, height=330)

    def show(self):
        """Display the main view of this section."""
        raise NotImplementedError

    def hide(self):
        """Hide this section's root frame."""
        self._frame.pack_forget()

    def _begin_show(self):
        """Clear all active frames, then pack this section and the back bar."""
        self._on_open_section()
        self._frame.pack()
        self._back_frame.pack()
