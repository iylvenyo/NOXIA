# NOXIA

NOXIA is a desktop application with a custom terminal, graphics window, music player, and minigames.

## Run NOXIA

Open a system terminal in the project folder—the folder containing `main.py`.

### Linux or macOS

You need Python 3, GTK 4, and the system dependencies required by PyGObject and Pycairo.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

If your system uses `python` instead of `python3`, use `python`.

### Windows development setup

For development, use **MSYS2 UCRT64** rather than PowerShell. Install MSYS2 from [msys2.org](https://www.msys2.org/), open its UCRT64 terminal, then install the dependencies:

```bash
pacman -Syu
pacman -S mingw-w64-ucrt-x86_64-gtk4 mingw-w64-ucrt-x86_64-python mingw-w64-ucrt-x86_64-python-gobject mingw-w64-ucrt-x86_64-python-cairo git
```

Run the app from the project folder:

```bash
python main.py
```

### Windows installer

A Windows MSI installer is available from the project’s [GitHub Releases page](https://github.com/iylvenyo/NOXIA/releases). Download the `.msi` file from the release assets and run it to install NOXIA.

## Use the NOXIA terminal

When NOXIA opens, its terminal window appears. Click the command entry near the bottom, type a command, and press **Enter**.

| Command | Opens |
| --- | --- |
| `open noxia` | NOXIA graphics window |
| `open music_player` | Music player |
| `open rpg` | RPG minigame |
| `open click` | Apple Rush minigame |
| `open blaster` | Blaster minigame |

## Help menu note

Type `help` to open the interactive help menu. While Help is open, the terminal treats your input as a menu choice. Commands such as `open click` will not run until you exit Help.

- At the Help starting screen, enter `4` to exit.
- On another Help page, enter `1` to go back, then `4` to exit.

When the normal terminal prompt returns, enter the desired `open ...` command.

## Build and run with Docker

Docker is optional. The included Dockerfile builds a Linux image for NOXIA. Since NOXIA is a graphical application, the container also needs access to a graphical display.

Build the image from the project folder:

```bash
docker build -t noxia .
```

On a Linux desktop with X11 access, allow local containers to connect to the display and run the image:

```bash
xhost +local:docker
docker run --rm \
  -e DISPLAY="$DISPLAY" \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  noxia
```

Alternatively, use the included Compose configuration:

```bash
docker compose up --build
```

The Compose setup uses X11 and includes settings for WSLg. Docker GUI display access may need additional setup depending on the host operating system.

To check that the image's Python and graphics dependencies load:

```bash
docker run --rm noxia python -c "import gi, cairo, numpy; from OpenGL import GL; gi.require_version('Gtk', '4.0'); from gi.repository import Gtk; print('Dependencies loaded')"
```

## Troubleshooting

- Run `python main.py` from the project folder, not from inside `ui/Minigames`.
- If minigame commands do nothing after using `help`, exit Help first.
- If a game window opens but is blank, check the system terminal for GTK or OpenGL errors.
- Docker needs access to a graphical display to show the NOXIA window.