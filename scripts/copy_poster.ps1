$src = "C:\Users\User\Downloads\Multimedia Final Project Poster.jpeg"
$dstDir = Join-Path $PSScriptRoot "..\assets"
$dst = Join-Path $dstDir "Multimedia Final Project Poster.jpeg"
New-Item -ItemType Directory -Force -Path $dstDir | Out-Null
Copy-Item -LiteralPath $src -Destination $dst -Force
Get-Item -LiteralPath $dst | Select-Object FullName, Length
