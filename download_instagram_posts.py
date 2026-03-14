#!/usr/bin/env python3
"""Download all posts from a public Instagram profile.

Usage:
    python download_instagram_posts.py https://www.instagram.com/<username>/
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import instaloader


PROFILE_URL_RE = re.compile(r"^https?://(?:www\.)?instagram\.com/([A-Za-z0-9._]+)/?$")


def parse_username(profile_input: str) -> str:
    """Extract a username from either a profile URL or plain username."""
    value = profile_input.strip()

    match = PROFILE_URL_RE.match(value)
    if match:
        return match.group(1)

    # Allow passing username directly.
    if re.fullmatch(r"[A-Za-z0-9._]+", value):
        return value

    raise ValueError(
        "Invalid input. Provide a profile URL like "
        "https://www.instagram.com/<username>/ or a plain username."
    )


def build_loader(target_dir: Path) -> instaloader.Instaloader:
    """Create and configure the Instaloader client."""
    return instaloader.Instaloader(
        dirname_pattern=str(target_dir / "{profile}"),
        filename_pattern="{date_utc}_UTC",
        download_videos=True,
        download_video_thumbnails=False,
        download_comments=False,
        save_metadata=True,
        post_metadata_txt_pattern="",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download all posts from a public Instagram profile."
    )
    parser.add_argument(
        "profile",
        help="Instagram profile URL or username (e.g. https://www.instagram.com/natgeo/)",
    )
    parser.add_argument(
        "--output-dir",
        default="downloads",
        help="Directory where files are saved (default: downloads)",
    )

    args = parser.parse_args()

    try:
        username = parse_username(args.profile)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    loader = build_loader(output_dir)

    print(f"Downloading posts for profile: {username}")
    print(
        "Note: This script only works for public profiles unless you add login support "
        "to Instaloader."
    )

    try:
        loader.download_profile(username, profile_pic=False, fast_update=False)
    except instaloader.exceptions.ProfileNotExistsException:
        print(f"Error: Instagram profile '{username}' does not exist.", file=sys.stderr)
        return 1
    except instaloader.exceptions.PrivateProfileNotFollowedException:
        print(
            "Error: The profile is private. Login support is required to download it.",
            file=sys.stderr,
        )
        return 1
    except Exception as error:  # noqa: BLE001 - show user-friendly failure
        print(f"Download failed: {error}", file=sys.stderr)
        return 1

    print(f"Done. Files saved under: {output_dir / username}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
