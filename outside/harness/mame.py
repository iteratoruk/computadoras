"""Starts the pinned MAME with no screen, no sound and no brake. Outside the seal."""
import os
import subprocess

_HERE = os.path.dirname(os.path.abspath(__file__))
BINARY = os.path.join(_HERE, "..", "emulators", "mame", "mamecomputadoras")

# Emulated seconds after which MAME gives up by itself, whatever the harness does.
BACKSTOP_SECONDS = 600


def start(machine, rompath, workdir, options=(), env=None):
    """Start one machine headless and return the process."""
    if not os.path.exists(BINARY):
        raise FileNotFoundError("the pinned MAME is not built: run outside/emulators/build")
    command = [
        BINARY, machine,
        "-rompath", rompath,
        "-noreadconfig",
        "-video", "none",
        "-sound", "none",
        "-nothrottle",
        "-skip_gameinfo",
        "-seconds_to_run", str(BACKSTOP_SECONDS),
        *options,
    ]
    environment = dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
    environment.update(env or {})
    return subprocess.Popen(
        command, cwd=workdir, env=environment,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
