#!/bin/bash
set -eu
cd "$(dirname "$0")"
out="$PWD/../../dist/rome10"
d=$(mktemp -d)
export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
export PATH="$JAVA_HOME/bin:$HOME/Library/Android/sdk/build-tools/35.0.1:$PATH"
lib="$HOME/Library/Android/sdk/platforms/android-35/android.jar"
mkdir "$d/assets"
cp "$out/Rome10.html" "$d/assets"
javac --release 11 -classpath "$lib" -d "$d" Rome.java
d8 --min-api 26 --lib "$lib" --output "$d" "$d"/com/decima/romeplay/*.class
aapt package -f -M AndroidManifest.xml -I "$lib" -A "$d/assets" -F "$d/game.apk"
cd "$d"
zip -q game.apk classes.dex
zipalign -f 4 game.apk ready.apk
apksigner sign --ks "$HOME/.android/debug.keystore" --ks-pass pass:android --out "$out/Rome10.apk" ready.apk
apksigner verify "$out/Rome10.apk"
