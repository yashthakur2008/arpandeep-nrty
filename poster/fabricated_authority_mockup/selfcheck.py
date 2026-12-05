"""Mockup-only entry point for the shared, explicitly classified validator."""
import runpy
from pathlib import Path
scope=runpy.run_path(str(Path(__file__).resolve().parent.parent/'fabricated_authority'/'selfcheck.py'))
scope['check'](True)
