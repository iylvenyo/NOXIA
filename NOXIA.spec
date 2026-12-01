from PyInstaller.utils.hooks import collect_all

gl_data, gl_binaries, gl_imports = collect_all("OpenGL")

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=gl_binaries,
    datas=gl_data + [
        ("backend/json", "backend/json"),
        ("ui/css", "ui/css"),
        ("graphics/shaders", "graphics/shaders"),
        ("music/songs", "music/songs"),
    ],
    hiddenimports=gl_imports + [
        "cairo",
        "gi.repository.Gtk",
        "gi.repository.Gdk",
        "gi.repository.Gsk",
        "gi.repository.Gst",
    ],
    hookspath=[],
    hooksconfig={
        "gi": {
            "module-versions": {
                "Gtk": "4.0",
                "Gdk": "4.0",
                "Gsk": "4.0",
                "Gst": "1.0",
            },
        },
    },
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="NOXIA",
	icon="logo.ico",
    debug=False,
    strip=False,
    upx=False,
    console=True,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="NOXIA",
)