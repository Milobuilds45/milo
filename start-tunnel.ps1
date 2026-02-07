$logFile = "C:\Users\derek\clawd\tunnel-url.txt"
$proc = Start-Process -FilePath "C:\Users\derek\clawd\cloudflared.exe" -ArgumentList "tunnel","--url","http://localhost:18789" -RedirectStandardError "C:\Users\derek\clawd\tunnel-stderr.log" -PassThru -WindowStyle Hidden
Start-Sleep 10
$log = Get-Content "C:\Users\derek\clawd\tunnel-stderr.log" -Raw
if ($log -match "(https://[a-z0-9-]+\.trycloudflare\.com)") {
    $Matches[1] | Out-File $logFile -Force
    Write-Host "Tunnel URL: $($Matches[1])"
}
# Keep running
while (!$proc.HasExited) { Start-Sleep 30 }
