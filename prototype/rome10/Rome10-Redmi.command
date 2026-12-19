#!/bin/bash
set -eu
cd "$(dirname "$0")/../.."
adb="$HOME/Library/Android/sdk/platform-tools/adb"
apk="$PWD/dist/rome10/Rome10.apk"
echo "Рим • 10 — установка на Redmi 15C по USB"
echo "Разблокируй Redmi и разреши отладку по USB, если появится запрос."
"$adb" start-server
for ((i=0;i<60;i++)); do
 if [[ "$("$adb" -d get-state 2>/dev/null || true)" == device ]]; then break; fi
 sleep 1
done
"$adb" devices -l
model=$("$adb" -d shell 'getprop ro.product.marketname; getprop ro.product.model; getprop ro.product.vendor.marketname; getprop ro.product.brand' | tr -d '\r')
echo "$model"
if ! echo "$model" | grep -Eiq 'redmi|25078RA3'; then echo "Не удалось подтвердить Redmi. Проверь подключение."; exit 1; fi
echo "Если телефон попросит, подтверди установку."
"$adb" -d install -r "$apk"
"$adb" -d shell am start -W -n com.decima.romeplay/.Rome
echo "Готово. Открой «Рим • 10»."
