# 6. De web a APK

[English](../en/06-web-to-apk.md) · [Todos los tutoriales](../../LEEME.md#tutoriales)

> Ejecuta las órdenes desde la carpeta `ai-game-studio-skills`, en una terminal nueva y con las [herramientas](../../LEEME.md#herramientas-para-los-tutoriales) instaladas.

Si tu juego es una carpeta con un `index.html`, ya tienes casi toda la aplicación de Android. [Capacitor](https://capacitorjs.com/docs/android) lo mete en una envoltura nativa.

Seguimos estos pasos el 23 de diciembre de 2026 con la [escena de voces](../../examples/voice-scene/) de este repositorio, Node 22, Java 21 y Capacitor 8. Salió un APK de prueba de 6,6 MB. Ese no lo hemos instalado en un móvil.

## 1. Qué necesitas

- Node 22 o posterior.
- Java 21.
- El SDK de Android. Lo fácil es instalar [Android Studio](https://developer.android.com/studio).

```bash
export ANDROID_HOME="$HOME/Android/Sdk"     # en Mac: $HOME/Library/Android/sdk
java -version                               # tiene que decir 21
```

## 2. Constrúyelo

```bash
mkdir ../mi-juego-android && cp -r examples/voice-scene ../mi-juego-android/www && cd ../mi-juego-android
npm init -y
npm install @capacitor/core@8 @capacitor/android@8
npm install -D @capacitor/cli@8
npx cap init "Mi Juego" com.example.mijuego --web-dir www
npx cap add android
npx cap sync android
cd android && ./gradlew assembleDebug
```

El APK queda en `android/app/build/outputs/apk/debug/app-debug.apk`. La primera vez descarga mucho y tarda varios minutos. Con un móvil conectado por cable:

```bash
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Cambia `www` por tu juego y `com.example.mijuego` por un nombre tuyo. Ese nombre no se puede cambiar después de publicar. Tras cada cambio en el juego, ejecuta `npx cap sync android` y vuelve a construir.

## 3. Lo que nos dio guerra

- **Página sin `<head>`.** Capacitor mete ahí su código. Escribe la etiqueta aunque esté vacía.
- **Service worker.** Dentro de la aplicación puede servir una versión vieja para siempre. No lo registres:

```js
const enApp = Boolean(window.Capacitor?.isNativePlatform?.());
if (!enApp && 'serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
```

- **Muesca y barra de gestos.** Usa `viewport-fit=cover` y `padding: env(safe-area-inset-top)` y los demás lados. Míralo en un móvil de verdad.
- **Rutas absolutas.** `/img/a.png` funciona en tu dominio y puede fallar en otros sitios. Usa `img/a.png`.
- **Cosas de internet.** Fuentes y librerías tienen que estar dentro de `www`, o el juego se rompe sin conexión.
- **Sonido en segundo plano.** Páralo con `visibilitychange`.

## 4. La versión para la gente

Un APK de prueba no sirve para una tienda. Crea tu clave una vez y guarda dos copias. Si la pierdes, puedes tener un problema serio para actualizar el juego.

```bash
keytool -genkeypair -v -keystore mi-juego.jks -alias mijuego -keyalg RSA -keysize 4096 -validity 10000
```

Guarda la clave y sus contraseñas **fuera del repositorio**. Sigue la guía oficial para [firmar la aplicación](https://developer.android.com/studio/publish/app-signing). Nuestros juegos con APK pesan entre 3 y 19 MB.

Antes de subirlo: `/launch-checklist` y `/security-audit`. Si hay cofres o premios al azar, enseña las probabilidades.

Siguiente: [revisión con agentes](07-revision-con-agentes.md)
