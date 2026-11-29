from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

import yaml

from content_factory.channel_config import ChannelConfigError, load_channel_config


ROOT = Path(__file__).resolve().parents[1]
HALLOMINUTE = ROOT / "config/channels/ch-001.yaml"


class ChannelConfigTests(unittest.TestCase):
    def setUp(self):
        self.config = load_channel_config(HALLOMINUTE, repository_root=ROOT)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / HALLOMINUTE.name

    def validate(self, config):
        self.path.write_text(yaml.safe_dump(config), encoding="utf-8")
        return load_channel_config(self.path, repository_root=ROOT)

    def test_hallominute_brief(self):
        self.assertEqual(self.config["channel_id"], "CH-001")
        self.assertEqual(self.config["brand"], "HalloMinute")
        self.assertEqual(self.config["cefr_levels"], ["A1", "A2", "B1", "B2"])
        self.assertEqual(self.config["video"], {
            "aspect_ratio": "9:16", "width": 1080, "height": 1920,
        })

    def test_rejects_missing_or_wrong_fields(self):
        cases = (
            ("channel_id", "CH-002"),
            ("brand", None),
            ("platforms", "TikTok"),
            ("cefr_levels", ["D1"]),
            ("brand_colors", {"navy": "navy"}),
            ("brand_assets_path", "../outside"),
        )
        for field, value in cases:
            with self.subTest(field=field):
                with self.assertRaisesRegex(ChannelConfigError, field):
                    self.validate({**self.config, field: value})
        with self.assertRaisesRegex(ChannelConfigError, "slogan"):
            self.validate({key: value for key, value in self.config.items() if key != "slogan"})

    def test_rejects_inconsistent_video_dimensions(self):
        config = deepcopy(self.config)
        config["video"]["height"] = 1080
        with self.assertRaisesRegex(ChannelConfigError, "video.aspect_ratio"):
            self.validate(config)
        config["video"]["height"] = True
        with self.assertRaisesRegex(ChannelConfigError, "video.height"):
            self.validate(config)

    def test_rejects_malformed_yaml_and_python_tags(self):
        for source in ("brand: [", "!!python/object/apply:builtins.str [example]"):
            with self.subTest(source=source):
                self.path.write_text(source, encoding="utf-8")
                with self.assertRaises(ChannelConfigError):
                    load_channel_config(self.path, repository_root=ROOT)

    def test_rejects_non_mapping_documents(self):
        for value in (None, ["HalloMinute"]):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ChannelConfigError, "mapping"):
                    self.validate(value)
