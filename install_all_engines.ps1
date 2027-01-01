# OMEGA installer (Windows): CHECK by default. Installs nothing without -InstallLight.
param([switch]$InstallLight)
$ErrorActionPreference = "Stop"
Write-Host "OMEGA capability check"
foreach ($cmd in @("python","node","npm","ffmpeg","ffprobe","git","blender","godot","piper","yt-dlp")) {
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  if ($found) { Write-Host "FOUND   $cmd $($found.Source)" } else { Write-Host "MISSING $cmd (optional unless core)" }
}
New-Item -ItemType Directory -Force -Path "01_INPUT_REFERENCES/transcripts","01_INPUT_REFERENCES/videos","01_INPUT_REFERENCES/audios" | Out-Null
if ($InstallLight) { Write-Host "Installing LIGHT core only"; python -m pip install --user Pillow pytest }
Write-Host "Done. Heavy engines are never blind-installed."
