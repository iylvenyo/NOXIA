import math
import random
import time

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import GLib, Gtk

from OpenGL import GL
from graphics.apple_rush_renderer import AppleRushRenderer


ROUND_SECONDS = 45
APPLE_COUNT = 7


class ClickingMinigame(Gtk.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs, title="Apple Rush")
        self.set_default_size(900, 650)

        self.score = 0
        self.started_at = None
        self.finished = False
        self.apples = []
        self.renderer = None
        self.timer_id = None

        self.area = Gtk.GLArea()
        self.area.set_required_version(3, 3)
        self.area.set_has_depth_buffer(True)
        self.area.set_auto_render(False)
        self.area.set_hexpand(True)
        self.area.set_vexpand(True)
        self.area.connect("realize", self.on_realize)
        self.area.connect("resize", self.on_resize)
        self.area.connect("unrealize", self.on_unrealize)
        self.area.connect("render", self.on_render)

        click = Gtk.GestureClick()
        click.connect("pressed", self.on_click)
        self.area.add_controller(click)

        self.overlay = Gtk.Overlay()
        self.overlay.set_child(self.area)

        self.hud = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=28,
        )
        self.hud.set_halign(Gtk.Align.CENTER)
        self.hud.set_valign(Gtk.Align.START)
        self.hud.set_margin_top(18)

        self.score_label = Gtk.Label(label="APPLES  0")
        self.timer_label = Gtk.Label(label=f"TIME  {ROUND_SECONDS}")

        for label in (self.score_label, self.timer_label):
            label.add_css_class("title-2")
            label.set_markup(
                f'<span foreground="#c9b4a0">{label.get_text()}</span>'
            )
            self.hud.append(label)

        self.overlay.add_overlay(self.hud)
        self.set_child(self.overlay)

        self.timer_id = GLib.timeout_add(33, self.tick)
        self.connect("close-request", self.on_close_request)

    def on_close_request(self, _window):
        if self.timer_id is not None:
            GLib.source_remove(self.timer_id)
            self.timer_id = None
        return False

    def start_game(self):
        self.score = 0
        self.started_at = None
        self.finished = False
        self.apples.clear()

        self.score_label.set_text("APPLES  0")
        self.timer_label.set_text(f"TIME  {ROUND_SECONDS}")

        for index in range(APPLE_COUNT):
            apple = self.generate_apple()
            apple["x"] = -1.5 + 3.0 * index / max(APPLE_COUNT - 1, 1)
            self.apples.append(apple)

        self.area.queue_render()

    def generate_apple(self):
        return {
            "x": random.uniform(-1.5, 1.5),
            "floor_y": -2.0,
            "phase": random.uniform(0, math.tau),
            "speed": random.uniform(-0.45, 0.45),
            "bounce": random.uniform(1.2, 2.0),
            "bounce_speed": random.uniform(1.5, 1.8),
            "scale": random.uniform(0.72, 0.88),
        }

    def randomize_apple(self, apple):
        apple.update(self.generate_apple())

    def on_realize(self, area):
        area.make_current()
        error = area.get_error()
        if error is not None:
            print(f"Could not create OpenGL context: {error}")
            return

        try:
            self.renderer = AppleRushRenderer()
            self.resize_renderer(area)
        except Exception as error:
            print(f"Could not initialize Apple Rush renderer: {error}")
            self.renderer = None

    def resize_renderer(self, area):
        if self.renderer is None:
            return

        scale = area.get_scale_factor()
        width = area.get_width() * scale
        height = area.get_height() * scale
        self.renderer.resize(width, height)

    def on_resize(self, area, _width, _height):
        area.make_current()
        if area.get_error() is None:
            self.resize_renderer(area)

    def on_unrealize(self, area):
        area.make_current()
        if self.renderer is not None and area.get_error() is None:
            self.renderer.dispose()
        self.renderer = None

    def on_render(self, area, _context):
        if self.renderer is None:
            return True

        self.resize_renderer(area)
        elapsed = (
            time.perf_counter() - self.started_at
            if self.started_at is not None
            else 0.0
        )
        self.renderer.render(self.apples, elapsed)
        return True

    def on_click(self, _gesture, _press_count, x, y):
        if self.finished or self.renderer is None:
            return

        if self.started_at is None:
            self.started_at = time.perf_counter()

        elapsed = time.perf_counter() - self.started_at
        scale = self.area.get_scale_factor()
        click_x = x * scale
        click_y = y * scale

        for apple in self.apples:
            apple_x, apple_y, radius = self.renderer.project(
                apple, elapsed
            )
            if (click_x - apple_x) ** 2 + (click_y - apple_y) ** 2 <= radius ** 2:
                self.randomize_apple(apple)
                self.score += 1
                self.score_label.set_text(f"APPLES  {self.score}")
                break

        self.area.queue_render()

    def tick(self):
        if self.started_at is not None and not self.finished:
            elapsed = time.perf_counter() - self.started_at
            remaining = max(0, math.ceil(ROUND_SECONDS - elapsed))
            self.timer_label.set_text(f"TIME  {remaining}")

            if remaining == 0:
                self.finished = True
                self.apples.clear()

        self.area.queue_render()
        return GLib.SOURCE_CONTINUE


def on_activate(app):
    window = ClickingMinigame(application=app)
    window.start_game()
    window.present()


if __name__ == "__main__":
    app = Gtk.Application(application_id="com.example.AppleRush")
    app.connect("activate", on_activate)
    app.run(None)