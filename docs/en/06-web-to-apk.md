# 6. From web to APK

[Español](../es/06-de-web-a-apk.md) · [All tutorials](../../README.md#tutorials)

> Run the commands from the `ai-game-studio-skills` folder, in a new terminal, with the [tools](../../README.md#tools-for-the-tutorials) installed.

If your game is a folder with an `index.html`, you already have most of an Android app. [Capacitor](https://capacitorjs.com/docs/android) puts it in a native shell.

We ran these steps on 23 December 2026 with the [voice scene](../../examples/voice-scene/) of this repository, Node 22, Java 21 and Capacitor 8. The result was a 6.6 MB test APK. We did not install that one on a phone.

## 1. What you need

- Node 22 or later.
- Java 21.
- The Android SDK. The easy way is to install [Android Studio](https://developer.android.com/studio).

```bash
export ANDROID_HOME="$HOME/Android/Sdk"     # on a Mac: $HOME/Library/Android/sdk
java -version                               # must say 21
```

## 2. Build it

```bash
mkdir ../my-game-android && cp -r examples/voice-scene ../my-game-android/www && cd ../my-game-android
npm init -y
npm install @capacitor/core@8 @capacitor/android@8
npm install -D @capacitor/cli@8
npx cap init "My Game" com.example.mygame --web-dir www
npx cap add android
npx cap sync android
cd android && ./gradlew assembleDebug
```

The APK is in `android/app/build/outputs/apk/debug/app-debug.apk`. The first build downloads a lot and takes several minutes. With a phone connected by cable:

```bash
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Replace `www` with your game, and `com.example.mygame` with a name of your own. You cannot change that name after publishing. After each change in the game, run `npx cap sync android` and build again.

## 3. What gave us trouble

- **No `<head>` in the page.** Capacitor puts its code there. Write the tag even if it is empty.
- **Service worker.** Inside the app it can serve an old version for ever. Do not register it:

```js
const inApp = Boolean(window.Capacitor?.isNativePlatform?.());
if (!inApp && 'serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
```

- **Notch and gesture bar.** Use `viewport-fit=cover` and `padding: env(safe-area-inset-top)` and the others. Look at it on a real phone.
- **Absolute paths.** `/img/a.png` works on your domain and can fail in other places. Use `img/a.png`.
- **Things from the internet.** Fonts and libraries must be inside `www`, or the game breaks without a connection.
- **Sound in the background.** Stop it on `visibilitychange`.

## 4. The version for people

A test APK is not for a store. Create your key once and keep two copies. If you lose it, you can have serious trouble updating your game.

```bash
keytool -genkeypair -v -keystore my-game.jks -alias mygame -keyalg RSA -keysize 4096 -validity 10000
```

Keep the key and its passwords **outside the repository**. Follow the official guide to [sign the app](https://developer.android.com/studio/publish/app-signing). Our games with an APK weigh between 3 and 19 MB.

Before uploading: `/launch-checklist` and `/security-audit`. If there are chests or prizes by chance, show the odds.

Next: [review with agents](07-agent-review.md)
