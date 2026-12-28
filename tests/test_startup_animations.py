import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QWidget

from core.startup_animations import (
    AnimationKind,
    StartupAnimationCanvas,
    StartupAnimationManager,
)
from memory import config_manager
from ui import CustomizeOverlay


class StartupAnimationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_twenty_effects_are_independently_toggleable_and_render(self):
        canvas = StartupAnimationCanvas(low_performance=True)
        canvas.resize(960, 640)
        canvas.phase = 4
        canvas.phase_progress = 0.6
        canvas.statuses = {
            "AI CORE": ("READY", ""),
            "DASHBOARD": ("READY", ""),
            "NEURAL NETWORK": ("CONNECTING", "Gemini Live"),
        }

        self.assertEqual(len(AnimationKind), 20)
        self.assertEqual(len(canvas.library.enabled_effects), 20)
        canvas.library.set_enabled(AnimationKind.DIGITAL_GRID, False)
        self.assertNotIn(AnimationKind.DIGITAL_GRID, canvas.library.enabled_effects)
        self.assertIn(AnimationKind.PARTICLES, canvas.library.enabled_effects)
        self.assertEqual(len(canvas.library.particles.particles), 48)
        for phase in range(8):
            with self.subTest(phase=phase):
                canvas.phase = phase
                self.assertFalse(canvas.grab().isNull())
        canvas.close()

    def test_skip_intro_reveals_existing_dashboard(self):
        dashboard = QWidget()
        manager = StartupAnimationManager(dashboard, enabled=True)

        manager.start()
        self.assertIsNotNone(manager.screen)
        self.assertTrue(manager.screen.isVisible())
        manager.skip_intro()
        QTest.qWait(1000)

        self.assertTrue(dashboard.isVisible())
        self.assertIsNone(manager.screen)
        manager.close()
        dashboard.close()

    def test_disabled_intro_opens_dashboard_immediately(self):
        dashboard = QWidget()
        manager = StartupAnimationManager(dashboard, enabled=False)

        manager.start()

        self.assertIsNone(manager.screen)
        self.assertTrue(dashboard.isVisible())
        self.assertFalse(manager._timer.isActive())
        manager.close()
        dashboard.close()

    def test_completed_intro_transitions_without_waiting_for_backend_statuses(self):
        dashboard = QWidget()
        manager = StartupAnimationManager(dashboard, enabled=True)
        manager.start()
        started_at = manager._started_at

        with patch("core.startup_animations.time.monotonic",
                   return_value=started_at + manager._DURATION):
            manager._tick()
        QTest.qWait(1000)

        self.assertTrue(dashboard.isVisible())
        self.assertIsNone(manager.screen)
        manager.close()
        dashboard.close()

    def test_startup_preferences_preserve_existing_config(self):
        with tempfile.TemporaryDirectory() as directory:
            config_file = Path(directory) / "api_keys.json"
            config_file.write_text(
                json.dumps({"gemini_api_key": "configured-key"}),
                encoding="utf-8",
            )
            with (
                patch.object(config_manager, "CONFIG_DIR", Path(directory)),
                patch.object(config_manager, "CONFIG_FILE", config_file),
            ):
                config_manager.save_startup_preferences(False, True, True)
                config = json.loads(config_file.read_text(encoding="utf-8"))

                self.assertEqual(config["gemini_api_key"], "configured-key")
                self.assertFalse(config_manager.get_startup_animations_enabled())
                self.assertTrue(config_manager.get_reduced_motion_enabled())
                self.assertTrue(config_manager.get_low_performance_mode_enabled())

    def test_customize_overlay_emits_saved_motion_preferences(self):
        overlay = CustomizeOverlay(
            startup_enabled=False, reduced_motion=True, low_performance=True
        )
        saved = []
        overlay.startup_options_saved.connect(lambda *values: saved.append(values))

        overlay._save()

        self.assertEqual(saved, [(False, True, True)])
        overlay.close()


if __name__ == "__main__":
    unittest.main()
