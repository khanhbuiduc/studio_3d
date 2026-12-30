#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for tool in uv git-lfs ffmpeg ffprobe; do
  command -v "$tool" >/dev/null || { echo 'Cần brew install uv git-lfs ffmpeg' >&2; exit 2; }
  if [[ ! -x ".runtime/bin/$tool" ]]; then
    ln -sf "$(command -v "$tool")" ".runtime/bin/$tool"
  fi
done
if [[ "${1:-}" == --system-blender ]]; then
  command -v blender >/dev/null || { echo 'Thiếu blender trong PATH' >&2; exit 2; }
  exit 0
fi
cd .runtime
if [[ ! -x Blender.app/Contents/MacOS/Blender ]]; then
  image=blender-5.3.0-macos-arm64.dmg
  check_image() {
    echo "2d802b54766741e612cead50b03ebbc8eb64dadc71eda932573d256b8a784720  $image" | shasum -a 256 -c -
  }
  if [[ ! -f "$image" ]] || ! check_image; then
    curl -fsSL --retry 3 "https://download.blender.org/release/Blender5.3/$image" -o "$image"
    check_image
  fi
  mkdir -p mount
  hdiutil attach -readonly -nobrowse -mountpoint "$PWD/mount" "$image"
  trap 'hdiutil detach "$PWD/mount"' EXIT
  ditto mount/Blender.app Blender.app
fi
cat > bin/blender.tmp <<'LAUNCH'
#!/bin/bash
exec "$(dirname "$0")/../Blender.app/Contents/MacOS/Blender" "$@"
LAUNCH
chmod +x bin/blender.tmp
mv -f bin/blender.tmp bin/blender
