"""Test package initialisation.

This module tweaks ``sys.path`` so that the ``naghz`` package in the source
tree can be imported without needing to install it first. It ensures that
``import naghz`` resolves to ``naghz/src/naghz`` when running tests via
``python -m unittest``.
"""

import os
import sys

# Add the src directory to sys.path if not already present
_src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
if _src_path not in sys.path:
    sys.path.insert(0, _src_path)