"""Offline checks for the core version sent by the updater CLI."""
import io
import unittest
from unittest.mock import patch

import openflash_update as updater


class UpdateCliTests(unittest.TestCase):
    def check_version(self, argv, platform, expected, env=None):
        with patch.dict(updater.os.environ, env or {}, clear=True), \
                patch.object(updater, "check_updates", return_value={"ok": True}) as check, \
                patch("sys.stdout", new_callable=io.StringIO):
            self.assertEqual(updater._main(["--check", *argv]), 0)
            check.assert_called_once_with(platform, expected, updater.CHANNEL, root=None)

    def test_windows_default(self):
        self.check_version([], "windows", updater.CORE_VERSION_WINDOWS)

    def test_android_default(self):
        self.check_version(["--platform", "android"], "android", updater.CORE_VERSION_ANDROID)

    def test_version_overrides(self):
        env = {"OPENFLASH_CORE_VERSION": "4.3.3"}
        self.check_version(["--platform", "android"], "android", "4.3.3", env)
        self.check_version(["--core", "9.1.2-r5"], "windows", "9.1.2-r5", env)
