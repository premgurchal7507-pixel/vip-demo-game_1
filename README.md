# VIP Demo Game - Android APK

This project converts the supplied terminal-based `game.py` demo into a simple Kivy Android app.

## Build the APK with GitHub Actions (no Kivy install in Termux)

1. Create a new **public or private** repository on GitHub named `vip-game`.
2. Upload all files and folders from this project into the repository root. Make sure `.github/workflows/build-apk.yml` is included.
3. Open the repository's **Actions** tab.
4. Select **Build Android APK** and press **Run workflow**. (A push to `main` also starts a build.)
5. Wait for the workflow to finish successfully.
6. Open the completed workflow run, scroll to **Artifacts**, and download `VIP-Demo-Game-APK`.
7. Extract the ZIP. Install the `.apk` on your Android phone. Android may ask you to allow installs from that browser/file manager.

## Important

- This is a standalone demo app. The VIP and money values are local demo values only; this does not modify money, VIP status, or data in any other game.
- The first Android build can take several minutes.
- If the build fails, open the failed workflow run and share the last 30-50 lines of its log.
