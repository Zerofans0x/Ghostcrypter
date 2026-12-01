$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot\src\core\ghost_loader
cargo build --release
Write-Host "==> Loader template:" (Resolve-Path .\target\release\ghost_loader.exe)
