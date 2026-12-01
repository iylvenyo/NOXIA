TITLE = r"""
 _   _  _____  __  __ ___    _
| \ | |/ _ \ \/ / |_ _/ _ \  / \
|  \| | | | \  /   | | |_| |/ _ \
| |\  | |_| /  \   | |  _  / ___ \
 |_| \_|\___/_/\_\ |___|_| |_/_/   \_\
""".strip("\n")

# Each line uses a 10-character canvas to keep the body parts aligned.
CLASS_ART = {
    "Warrior": (
        "    O     \n"
        "   /|\\==> \n"
        "   / \\    "
    ),
    "Tank": (
        "    O     \n"
        "   [|]    \n"
        "   / \\    "
    ),
    "Mage": (
        "    O  *  \n"
        "   /|\\    \n"
        "   / \\    "
    ),
    "Rogue": (
        "    O     \n"
        "   /|\\--> \n"
        "   / \\    "
    ),
}

VICTORY = (
    " \\O/  VICTORY!\n"
    "  |           \n"
    " / \\          "
)

DEFEAT = (
    "  x_x  DEFEAT\n"
    "  /|\\        \n"
    "  / \\        "
)

CSS = """
.ascii-art {
    font-family: "DejaVu Sans Mono", monospace;
    white-space: pre;
}
"""


def get_class_art(class_name):
    return CLASS_ART.get(class_name, "")


def health_bar(label, current, maximum, width=20):
    maximum = max(maximum, 1)
    current = max(0, current)
    filled = max(0, min(width, round(width * current / maximum)))
    bar = "#" * filled + "-" * (width - filled)
    return f"{label}\n[{bar}] {current}/{maximum}"
