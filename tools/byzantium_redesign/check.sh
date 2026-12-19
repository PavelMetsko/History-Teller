#!/bin/bash
set -eu
# Pass the compiled Android Kotlin classes and optionally an alternate logic build.
cp="$1:android/engine/build/libs/engine.jar:/Applications/Android Studio.app/Contents/plugins/Kotlin/kotlinc/lib/kotlin-stdlib.jar"
for f in ~/.gradle/caches/modules-2/files-2.1/org.jetbrains.kotlinx/kotlinx-serialization-{json,core}-jvm/1.7.3/*/*.jar;do cp="$cp:$f";done
for check in CheckByzantiumHints CheckByzantium;do
  "/Applications/Android Studio.app/Contents/jbr/Contents/Home/bin/java" -Dcontent="${2:-dist/byzantium-source}" -Xmx512m -cp "$cp" "tools/byzantium_redesign/$check.java"
done
