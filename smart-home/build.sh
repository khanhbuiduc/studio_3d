#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
sdk=${ANDROID_HOME:-$HOME/Android/Sdk}
bt="$sdk/build-tools/36.0.0"
jar="$sdk/platforms/android-36/android.jar"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
mkdir -p "$out/classes" "$out/dex"
mkdir -p "$out/gen"
"$bt/aapt" package -f -M AndroidManifest.xml -A assets -S res -m -J "$out/gen" -I "$jar" -F "$out/app.apk"
javac --release 8 -classpath "$jar" -d "$out/classes" src/vn/studio/smarthome/Main.java "$out/gen/vn/studio/smarthome/R.java"
"$bt/d8" --min-api 23 --lib "$jar" --output "$out/dex" "$out"/classes/vn/studio/smarthome/*.class
(cd "$out/dex" && "$bt/aapt" add "$out/app.apk" classes.dex)
"$bt/zipalign" -f 4 "$out/app.apk" "$out/aligned.apk"
"$bt/apksigner" sign --ks "$HOME/.android/debug.keystore" --ks-pass pass:android --out "$out/SmartHome.apk" "$out/aligned.apk"
"$bt/apksigner" verify "$out/SmartHome.apk"
cp "$out/SmartHome.apk" .
