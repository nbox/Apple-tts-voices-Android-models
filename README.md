# Apple TTS Voices for Android — Model Repository

Release assets for the **Apple TTS Voices for Android** application https://github.com/nbox/Apple-TTS-Voices-for-Android.

This repository contains the immutable model-package index and release metadata. Large ZIP archives are published as GitHub Release assets and are intentionally excluded from Git history.

## Contents

- `manifest.json` — package URLs, versions, sizes and SHA-256 pins.
- `MODEL_INDEX.md` — human-readable list of the 28 profiles and the shared Maui runtime.
- `release-assets/` — local staging directory; ZIP files are not committed.

The Android application must verify the archive size and SHA-256 before extraction and installation.

## Release

The GitHub Release is created from tag `technical-prerelease-0.1`. Upload the 29 ZIP files as Release assets; they are intentionally not committed to Git history.
