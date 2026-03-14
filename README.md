# Instagram Profile Post Downloader

A simple Python CLI tool that downloads all posts from a public Instagram profile.

## Features

- Accepts either a profile URL or username.
- Downloads images/videos for all available posts.
- Saves files into a local output folder.
- Handles common errors (invalid URL, private account, profile not found).

## Setup

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python download_instagram_posts.py https://www.instagram.com/natgeo/
```

Or pass only a username:

```bash
python download_instagram_posts.py natgeo
```

Use a custom output directory:

```bash
python download_instagram_posts.py natgeo --output-dir my_downloads
```

## Notes

- This script works for **public profiles** out of the box.
- Downloading private profiles requires adding authenticated login flow.
- Respect Instagram terms of service and content ownership rights.
