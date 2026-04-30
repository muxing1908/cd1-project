$sourceRoot = "C:\Users\Administrator\AppData\Local\Microsoft\Edge\User Data"
$targetRoot = "D:\cd 1\edge-profile-copy"

if (Test-Path $targetRoot) {
  Remove-Item -LiteralPath $targetRoot -Recurse -Force
}

New-Item -ItemType Directory -Path $targetRoot | Out-Null
Copy-Item -LiteralPath "$sourceRoot\Local State" -Destination "$targetRoot\Local State" -Force
Copy-Item -LiteralPath "$sourceRoot\Default" -Destination "$targetRoot\Default" -Recurse -Force
