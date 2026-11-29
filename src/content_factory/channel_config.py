"""Load and validate a channel YAML file."""

import argparse
from math import gcd
from pathlib import Path
import re

import yaml


class ChannelConfigError(ValueError):
    """A channel file could not be read or failed validation."""


def load_channel_config(path: Path, *, repository_root: Path) -> dict:
    """Return validated channel data from a UTF-8 YAML file."""
    try:
        config = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as error:
        raise ChannelConfigError(f"{path}: {error}") from error

    if not isinstance(config, dict):
        raise ChannelConfigError("Channel YAML must contain a mapping.")

    text_fields = (
        "channel_id", "brand", "niche", "target_audience", "teaching_language",
        "explanation_language", "slogan", "brand_assets_path",
    )
    for field in text_fields:
        value = config.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ChannelConfigError(f"{field} must be a nonempty string.")

    channel_id = config["channel_id"]
    if not re.fullmatch(r"CH-[0-9]{3,}", channel_id) or path.stem != channel_id.lower():
        raise ChannelConfigError("channel_id must match CH-001 format and the lowercase filename.")

    for field in ("platforms", "content_types"):
        values = config.get(field)
        if not isinstance(values, list) or not values or any(
            not isinstance(value, str) or not value.strip() for value in values
        ):
            raise ChannelConfigError(f"{field} must be a nonempty list of strings.")

    if "cefr_levels" in config:
        levels = config["cefr_levels"]
        if not isinstance(levels, list) or not levels or any(
            level not in ("A1", "A2", "B1", "B2", "C1", "C2") for level in levels
        ):
            raise ChannelConfigError("cefr_levels must be a nonempty list of CEFR levels A1–C2.")

    video = config.get("video")
    if not isinstance(video, dict):
        raise ChannelConfigError("video must be a mapping.")
    width, height = video.get("width"), video.get("height")
    if any(type(value) is not int or value <= 0 for value in (width, height)):
        raise ChannelConfigError("video.width and video.height must be positive integers.")
    ratio = video.get("aspect_ratio")
    if not isinstance(ratio, str) or not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", ratio):
        raise ChannelConfigError("video.aspect_ratio must have the form 9:16.")
    ratio_width, ratio_height = ratio.split(":")
    # Compare the normalized dimensions as strings to avoid parsing arbitrary-length integers.
    divisor = gcd(width, height)
    if (ratio_width, ratio_height) != (str(width // divisor), str(height // divisor)):
        raise ChannelConfigError("video.aspect_ratio must match the reduced width:height ratio.")

    colors = config.get("brand_colors")
    if not isinstance(colors, dict) or not colors or any(
        not isinstance(name, str) or not name.strip()
        or not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value)
        for name, value in colors.items()
    ):
        raise ChannelConfigError("brand_colors must map color names to six-digit hex colors.")

    expected_assets = f"assets/brands/{channel_id.lower()}"
    asset_directory = repository_root.resolve() / expected_assets
    if (
        config["brand_assets_path"] != expected_assets
        or asset_directory.resolve() != asset_directory
        or not asset_directory.is_dir()
    ):
        raise ChannelConfigError(f"brand_assets_path must point to the local directory {expected_assets}.")

    return config


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Path to a channel YAML file.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root.")
    args = parser.parse_args()
    try:
        config = load_channel_config(args.path, repository_root=args.root)
    except ChannelConfigError as error:
        parser.exit(1, f"Invalid channel configuration: {error}\n")
    print(f"Valid channel configuration for {config['channel_id']} ({config['brand']}).")


if __name__ == "__main__":
    main()
