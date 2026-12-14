#!/bin/bash
# 本地打 deb（需要 macOS + Xcode 命令行工具）
set -e
cd "$(dirname "$0")"
python3 tools/mk_table.py
SDK=$(xcrun --sdk iphoneos --show-sdk-path)
xcrun --sdk iphoneos clang \
  -arch arm64 -arch arm64e -miphoneos-version-min=15.0 \
  -isysroot "$SDK" -fobjc-arc -O2 -dynamiclib \
  -framework Foundation -framework UIKit \
  -Wl,-install_name,@rpath/TWIGalaxyZH.dylib \
  -o TWIGalaxyZH.dylib TWIGalaxyZH.m TWZHTable.m
python3 tools/mkdeb.py
echo "完成：dist/"
