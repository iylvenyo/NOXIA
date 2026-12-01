#!/usr/bin/env python3
# Starts the application

import sys
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Gsk", "4.0")

from gi.repository import Gtk, Gsk  # type: ignore

from ui.windows.terminal_window import NoxiaTerminalWindow
from ui.windows.graphics_window import NoxiaGraphicsWindow
from music.MusicPlayer import MusicPlayer


class NoxiaApplication(Gtk.Application):
    def __init__(self):
        super().__init__(
            application_id="com.github.iylvenyo.noxia",
        )

        self.terminal_window = None
        self.graphics_window = None
        self.music_player = None
        self.minigame_windows = {}

    def do_activate(self):
        self.present_terminal_window()

    def present_terminal_window(self):
        if self.terminal_window is None:
            self.terminal_window = NoxiaTerminalWindow(self)
        self.terminal_window.present()

    def present_graphics_window(self):
        if self.graphics_window is None:
            self.graphics_window = NoxiaGraphicsWindow(self)
        self.graphics_window.present()

    def present_music_player_window(self):
        if self.music_player is None:
            self.music_player = MusicPlayer(self)
        self.music_player.present()

    def present_minigame(self, name):
        name = name.lower()

        if name == "rpg":
            from ui.Minigames.NoxiaRPG import NoxiaRPG

            window_class = NoxiaRPG
        elif name in ("click", "apple-rush", "apple_rush"):
            from ui.Minigames.ClickMinigame import ClickingMinigame

            name = "click"
            window_class = ClickingMinigame
        elif name == "blaster":
            from ui.Minigames.BlasterWindow import BlasterWindow

            window_class = BlasterWindow
        else:
            return False

        window = self.minigame_windows.get(name)

        if window is None:
            if name == "blaster":
                # BlasterWindow's constructor takes the app positionally.
                window = window_class(self)
            else:
                window = window_class(application=self)

            self.minigame_windows[name] = window

            if name in ("rpg", "click"):
                window.start_game()

            def forget_window(closed_window):
                if self.minigame_windows.get(name) is closed_window:
                    del self.minigame_windows[name]
                return False

            window.connect("close-request", forget_window)

        window.present()
        return True


def main():
    app = NoxiaApplication()
    return app.run(sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())