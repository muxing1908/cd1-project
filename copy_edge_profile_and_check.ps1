$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$sourceRoot = Join-Path $env:LOCALAPPDATA "Microsoft\Edge\User Data"
$targetRoot = Join-Path $projectRoot "edge-profile-copy"

if (Test-Path $targetRoot) {
  Remove-Item -LiteralPath $targetRoot -Recurse -Force
}

New-Item -ItemType Directory -Path $targetRoot | Out-Null
Copy-Item -LiteralPath "$sourceRoot\Local State" -Destination "$targetRoot\Local State" -Force
Copy-Item -LiteralPath "$sourceRoot\Default" -Destination "$targetRoot\Default" -Recurse -Force
