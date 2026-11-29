---
name: channel-config-review
description: Review channel YAML for completeness, consistency with its brand brief, and safe configuration.
---

# Review a channel configuration

1. Read the channel YAML and the approved brand brief. Check that the channel ID is unique across channel files and matches the filename and asset directory with the repository's lowercase path convention.
2. Check the audience, niche, CEFR levels where applicable, content languages, platforms, video dimensions and aspect ratio, content types, colors, and slogan against the brief.
3. Check that asset paths are repository-relative, stay within the channel's brand directory, and resolve to existing resources when referenced. Confirm that the YAML contains no credentials.
4. Check that any configured provider or platform capability is supported by verified documentation. Flag assumptions and unverified capabilities.
5. Report discrepancies with file and field names. Distinguish checks performed manually from checks run with an available parser or validator.
