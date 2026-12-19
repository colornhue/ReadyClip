# ReadyClip Mobile changelog

[Development timeline and test history](DEVLOG.md)

## Unreleased

## iOS 3.0.0 · 2026-12-19 UTC · Released on the U.S. App Store

- Browse recordings on a compatible action camera over Wi-Fi and edit them into a reel without moving the originals off the camera.
- Preview color grades while editing and play the reel in fullscreen.
- Export more reliably over a wireless camera connection.

[ReadyClip on the U.S. App Store](https://apps.apple.com/us/app/readyclip/id6840257914)

## Android closed-test access · 2026-12-19 UTC

U.S. testers can [request access on Google Groups](https://groups.google.com/g/readyclip-android-beta). After approval, use the same Google account to [opt in on Google Play](https://play.google.com/apps/testing/app.readyclip.mobile). The test asks participants to stay opted in for 14 days, make a reel and share private feedback. A camera is optional.

The [download page](https://readyclip.studio/#android-test) specifies Android 3.0.0 or later for wireless editing. The direct build 17 APK supports wired editing.

## iOS 2.1.0 · 2026-12-06 UTC · Released on the U.S. App Store

- Open local videos from Photos in place.
- Find imported clips below **Add footage**.
- Use **Optimize For** to format exports for five social platforms.

[ReadyClip on the U.S. App Store](https://apps.apple.com/us/app/readyclip/id6840257914)

## Mobile downloads · 2026-12-06 UTC

The [download page](https://github.com/colornhue/ReadyClip/commit/f347ad47018ef7b32a62c55936ada9525e4b2d71) now links directly to the [Android 0.1.0 build 17 APK](https://github.com/colornhue/ReadyClip/releases/tag/v0.1.0-android-build17) and the [App Store listing for iPhone and iPad](https://apps.apple.com/us/app/readyclip/id6840257914). On the homepage, [Downloads](https://github.com/colornhue/ReadyClip/commit/3e88650e638182f664afaeff731169e45e0cc7cb) leads to the **Android beta** and **iPhone & iPad** buttons. The site reported that iOS 2.1.0 had been submitted for App Review.

## iOS · 2026-12-05 UTC · App Store listing observed

The [ReadyClip App Store page](https://apps.apple.com/app/id6840257914) lists the app as free for iPhone and iPad.

## iOS 0.1.0 · 2026-11-30 · Approved for distribution

Apple approved ReadyClip for the App Store. The U.S. listing was still pending when checked.

## Android 0.1.0 build 17 · 2026-11-28 · Public prerelease

- As of November 30, download this APK from the [GitHub prerelease](https://github.com/colornhue/ReadyClip/releases/tag/v0.1.0-android-build17). The [ReadyClip website](https://github.com/colornhue/ReadyClip/commit/2152f7391389128c89ff40f65d6c1a185191100f) removed its direct APK link.

- Fixed portrait exports from footage with non-square pixels. Compact MP4 and High Quality HEVC now keep the selected reel dimensions. [APK and release notes](https://github.com/colornhue/ReadyClip/releases/tag/v0.1.0-android-build17)

## Android 0.1.0 build 16 · 2026-11-28 · Public prerelease

- Install the Play-signed APK on a compatible 64-bit Android phone or tablet running Android 7.0 or later (ARM64 or x86-64). [APK and SHA-256 checksums](https://github.com/colornhue/ReadyClip/releases/tag/v0.1.0-android-build16)
- Import action-camera footage, review suggested highlights and export a reel on the device. Choose Compact MP4, High Quality HEVC on supported devices or a lossless master for compatible footage.

## Earlier Android and iOS 0.1.0 development builds

### Added

- Import footage from Photos or Files, detect audio highlights, review the chosen time ranges and assemble a reel. Randomize builds a reel with a target length from one to four minutes. On Android, remove individual shots and review the updated duration and preview.
- Choose Racing Blue, Alpine Cyan, Factory Orange or Stealth in settings.
- Save exported video or open the system share sheet.
- **Android test build** — Copy a complete supported MP4 byte for byte, or trim compatible SDR AVC/HEVC footage at independently decodable keyframes. ReadyClip asks before moving a cut to a nearby keyframe and verifies the output before saving.
- **iOS test source** — Preview and export through AVFoundation. The lossless exporter checks sample bytes, timing and format compatibility. App Store Connect received iOS 0.1.0 build 15. Physical iPhone verification remains open.
- **iOS 0.1.0 build 13** — Choose Mono for a black-and-white reel and mute or unmute the preview. On iPhone and iPad simulators, tests confirmed the exported reel was monochrome, appeared in Photos after saving and opened the native share sheet.

### Changed

- **Android test build** — Faster audio analysis for long recordings. An emulator test reduced analysis time from 3:17 to 1:46 for the same 31-minute clip and preserved the detected highlight boundaries.
- **Android and iOS development builds** — Preview generation and export report progress. Preview controls include Warm, Cool and Trail grades and a blur range of 0–99. The Android emulator kept playing while blur was adjusted. On-device progress display remains unverified.
- **Android development build** — Previews use 720p H.264 with sound enabled by default. The build also introduced a dark Racing Blue launcher icon. Audible preview playback remains unverified.

### Known limitations

- Preview lag has been reported on Android.
- For lossless export, choose Natural and turn motion blur off. Effects can be reviewed in preview.
- Android device checks for long DJI recordings, rotation and low storage remain open.

## Release practice

Keep user-visible changes under Unreleased, grouped under Added, Changed, Fixed or Removed as needed. When a mobile build ships, move its entries under the actual version and release date, link the tag or store listing, and start a fresh Unreleased section. Label Android and iOS separately when their capabilities or release dates differ.
