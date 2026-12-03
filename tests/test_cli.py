"""CLI and Docker runtime configuration checks."""

from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from app.cli import _env_host, _env_port


class CliEnvironmentTests(unittest.TestCase):
    def test_run_command_defaults_follow_host_and_port_env(self):
        with patch.dict(os.environ, {"HOST": "0.0.0.0", "PORT": "8123"}):
            self.assertEqual(_env_host(), "0.0.0.0")
            self.assertEqual(_env_port(), 8123)

    def test_invalid_port_falls_back_to_8000(self):
        with patch.dict(os.environ, {"PORT": "not-a-port"}):
            self.assertEqual(_env_port(), 8000)

    def test_unset_port_defaults_to_8000(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(_env_port(), 8000)
            self.assertEqual(_env_host(), "127.0.0.1")
