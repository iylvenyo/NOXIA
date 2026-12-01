import random

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gdk, Gtk

from ui.Minigames import CharacterClasses
from graphics import noxia_rpg_art as art


def install_art_css():
    display = Gdk.Display.get_default()
    if display is None:
        return

    css = Gtk.CssProvider()
    css.load_from_data(
        b"""
        .ascii-art {
            font-family: monospace;
            white-space: pre;
        }
        """
    )
    Gtk.StyleContext.add_provider_for_display(
        display,
        css,
        Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
    )


class NoxiaRPG(Gtk.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs, title="Noxia RPG")
        install_art_css()

        self.classes = {
            "Warrior": CharacterClasses.Warrior,
            "Tank": CharacterClasses.Tank,
            "Mage": CharacterClasses.Mage,
            "Rogue": CharacterClasses.Rogue,
        }
        self.enemies_defeated = 0

    def art_label(self, text):
        label = Gtk.Label(label=text)
        label.add_css_class("ascii-art")
        label.set_justify(Gtk.Justification.CENTER)
        label.set_xalign(0.5)
        label.set_wrap(False)
        return label

    def start_game(self):
        self.start_prompt()

    def start_prompt(self):
        screen = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=30,
        )
        screen.set_halign(Gtk.Align.CENTER)
        screen.set_valign(Gtk.Align.CENTER)

        screen.append(self.art_label(art.TITLE))
        screen.append(Gtk.Label(label="A small turn-based adventure"))

        button = Gtk.Button(label="Start")
        button.connect("clicked", lambda _button: self.class_prompt())
        screen.append(button)

        self.set_child(screen)

    def class_prompt(self):
        screen = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
        )
        screen.set_halign(Gtk.Align.CENTER)
        screen.set_valign(Gtk.Align.CENTER)

        screen.append(self.art_label(art.TITLE))
        screen.append(Gtk.Label(label="Choose Your Class"))

        for class_name in self.classes:
            button = Gtk.Button(label=class_name)
            button.connect("clicked", self.select_class, class_name)
            screen.append(button)

        self.set_child(screen)

    def select_class(self, _button, class_name):
        self.player_character = self.classes[class_name]()
        self.player_max_health = self.player_character.max_health
        self.main_screen()

    def generate_enemy(self):
        class_name = random.choice(list(self.classes))
        self.enemy_character = self.classes[class_name]()
        self.enemy_max_health = self.enemy_character.max_health

    def main_screen(self):
        self.generate_enemy()

        screen = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
        )
        screen.set_margin_top(18)
        screen.set_margin_bottom(18)
        screen.set_margin_start(18)
        screen.set_margin_end(18)

        screen.append(self.art_label(art.TITLE))

        battle_row = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=30,
            homogeneous=True,
        )
        battle_row.set_vexpand(True)

        player_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
        )
        player_box.set_valign(Gtk.Align.CENTER)
        player_box.append(
            Gtk.Label(
                label=f"Player — {self.player_character.class_name}"
            )
        )
        player_box.append(
            self.art_label(
                art.get_class_art(self.player_character.class_name)
            )
        )
        self.player_health_label = self.art_label("")
        player_box.append(self.player_health_label)

        enemy_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
        )
        enemy_box.set_valign(Gtk.Align.CENTER)
        enemy_box.append(
            Gtk.Label(
                label=f"Enemy — {self.enemy_character.class_name}"
            )
        )
        enemy_box.append(
            self.art_label(
                art.get_class_art(self.enemy_character.class_name)
            )
        )
        self.enemy_health_label = self.art_label("")
        enemy_box.append(self.enemy_health_label)

        battle_row.append(player_box)

        self.text_output_box = Gtk.TextView()
        self.text_output_box.set_editable(False)
        self.text_output_box.set_cursor_visible(False)
        self.text_output_box.set_wrap_mode(Gtk.WrapMode.WORD_CHAR)
        self.text_output_box.set_vexpand(True)

        self.text_scroll = Gtk.ScrolledWindow()
        self.text_scroll.set_min_content_width(280)
        self.text_scroll.set_min_content_height(180)
        self.text_scroll.set_vexpand(True)
        self.text_scroll.set_child(self.text_output_box)
        battle_row.append(self.text_scroll)

        battle_row.append(enemy_box)
        screen.append(battle_row)

        self.update_labels()

        moves = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=10,
            homogeneous=True,
        )
        for move_name in self.player_character.moveset:
            button = Gtk.Button(label=move_name)
            button.connect("clicked", self.take_turn, move_name)
            moves.append(button)

        screen.append(moves)
        self.set_child(screen)

    def output_text(self, message):
        buffer = self.text_output_box.get_buffer()
        buffer.insert(buffer.get_end_iter(), message + "\n")
        buffer.place_cursor(buffer.get_end_iter())

        self.text_output_box.scroll_to_iter(
            buffer.get_end_iter(),
            0.0,
            False,
            0.0,
            1.0,
        )

    def take_turn(self, _button, move_name):
        player = self.player_character
        enemy = self.enemy_character

        if move_name == "Block":
            self.output_text(f"Player {player.block()}")

        elif move_name == "Dodge":
            if hasattr(player, "dodge"):
                self.output_text(f"Player {player.dodge()}")
            else:
                self.output_text("This class cannot dodge.")

        elif move_name == "Heal":
            self.output_text("Player uses Heal.")
            self.output_text(player.heal(player.moveset[move_name]))

        else:
            self.output_text(f"Player {player.class_name} uses {move_name}.")
            self.output_text(
                player.deal_damage(player.moveset[move_name], enemy)
            )

        self.update_labels()

        if enemy.health <= 0:
            self.end_screen(victory=True)
            return

        self.enemy_turn()

    def enemy_turn(self):
        enemy = self.enemy_character
        player = self.player_character
        move_name = random.choice(list(enemy.moveset))

        if move_name == "Block":
            self.output_text(f"Enemy {enemy.block()}")

        elif move_name == "Dodge":
            if hasattr(enemy, "dodge"):
                self.output_text(f"Enemy {enemy.dodge()}")
            else:
                self.output_text("Enemy cannot dodge.")

        elif move_name == "Heal":
            self.output_text("Enemy uses Heal.")
            self.output_text(enemy.heal(enemy.moveset[move_name]))

        else:
            self.output_text(f"Enemy {enemy.class_name} uses {move_name}.")
            self.output_text(
                enemy.deal_damage(enemy.moveset[move_name], player)
            )

        self.update_labels()

        if player.health <= 0:
            self.end_screen(victory=False)

    def update_labels(self):
        self.player_health_label.set_text(
            art.health_bar(
                "Player HP",
                self.player_character.health,
                self.player_max_health,
            )
        )
        self.enemy_health_label.set_text(
            art.health_bar(
                "Enemy HP",
                self.enemy_character.health,
                self.enemy_max_health,
            )
        )

    def end_screen(self, victory):
        screen = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=24,
        )
        screen.set_halign(Gtk.Align.CENTER)
        screen.set_valign(Gtk.Align.CENTER)

        screen.append(self.art_label(art.TITLE))
        screen.append(Gtk.Label(label="Journey Results"))

        if victory:
            self.enemies_defeated += 1
            screen.append(self.art_label(art.VICTORY))
            screen.append(
                Gtk.Label(
                    label=f"Enemies defeated: {self.enemies_defeated}"
                )
            )

            continue_button = Gtk.Button(label="Continue")
            continue_button.connect(
                "clicked",
                lambda _button: self.main_screen(),
            )
            screen.append(continue_button)
        else:
            screen.append(self.art_label(art.DEFEAT))
            screen.append(
                Gtk.Label(
                    label=f"Enemies defeated: {self.enemies_defeated}"
                )
            )

        menu_button = Gtk.Button(label="Go to main menu")
        menu_button.connect("clicked", self.main_menu_button)
        screen.append(menu_button)

        self.set_child(screen)

    def main_menu_button(self, _button):
        self.enemies_defeated = 0
        self.start_game()


def on_activate(app):
    window = NoxiaRPG(application=app)
    window.set_default_size(1000, 700)
    window.start_game()
    window.present()


if __name__ == "__main__":
    app = Gtk.Application(
        application_id="com.example.NoxiaRPG"
    )
    app.connect("activate", on_activate)
    app.run(None)
