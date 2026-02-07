
# Extract Bobby's briefs from session transcripts (v2 - correct JSONL format)
$sessionsDir = "C:\Users\derek\.clawdbot\agents\bobby\sessions"
$briefsDir = "C:\Users\derek\OneDrive\Desktop\MILO\Bobby\briefs"
$analysisDir = "C:\Users\derek\OneDrive\Desktop\MILO\Bobby\analysis"

$files = Get-ChildItem "$sessionsDir\*.jsonl" | Sort-Object LastWriteTime

$results = @()

foreach ($file in $files) {
    $lwt = $file.LastWriteTime
    $date = $lwt.ToString("yyyy-MM-dd")
    $hour = $lwt.Hour
    $minute = $lwt.Minute
    $dayOfWeek = $lwt.DayOfWeek
    $timeStr = $lwt.ToString("HH:mm")
    
    # Read all lines and find assistant text content
    $lines = Get-Content $file.FullName -Encoding UTF8
    $assistantTexts = @()
    
    foreach ($line in $lines) {
        if ($line.Trim() -eq "") { continue }
        try {
            $obj = $line | ConvertFrom-Json -ErrorAction Stop
            
            # Check for message type with assistant role
            if ($obj.type -eq "message" -and $obj.message.role -eq "assistant") {
                $textParts = @()
                foreach ($part in $obj.message.content) {
                    if ($part.type -eq "text" -and $part.text -and $part.text.Length -gt 50) {
                        # Skip NO_REPLY, HEARTBEAT_OK, and other short non-brief messages
                        if ($part.text -notmatch "^(NO_REPLY|HEARTBEAT_OK|HEARTBEAT)$") {
                            $textParts += $part.text
                        }
                    }
                }
                if ($textParts.Count -gt 0) {
                    $combined = $textParts -join "`n`n"
                    $assistantTexts += $combined
                }
            }
        } catch {
            # Skip malformed lines
        }
    }
    
    if ($assistantTexts.Count -eq 0) {
        $results += "SKIP: $($file.Name) ($timeStr) - No assistant text content found"
        continue
    }
    
    # Find the longest assistant message (the actual brief)
    $mainBrief = $assistantTexts | Sort-Object { $_.Length } -Descending | Select-Object -First 1
    
    # Determine type based on time
    $briefType = ""
    $outPath = ""
    $headerType = ""
    
    # Options scans: 9:45, 10:15, 12:05, 3:05
    if (($hour -eq 9 -and $minute -ge 43 -and $minute -le 55) -or
        ($hour -eq 10 -and $minute -ge 12 -and $minute -le 25) -or
        ($hour -eq 12 -and $minute -ge 4 -and $minute -le 12) -or
        ($hour -eq 15 -and $minute -ge 3 -and $minute -le 12)) {
        $briefType = "options"
        $headerType = "Options Scan"
        $hhmm = $lwt.ToString("HHmm")
        $outPath = "$analysisDir\$date-$hhmm-options.md"
    }
    # Morning brief: ~9:10 AM
    elseif ($hour -eq 9 -and $minute -ge 0 -and $minute -le 20) {
        $briefType = "morning"
        $headerType = "Morning"
        $outPath = "$briefsDir\$date-morning.md"
    }
    # Midday: ~12 PM
    elseif ($hour -eq 12 -and $minute -ge 0 -and $minute -le 5) {
        $briefType = "midday"
        $headerType = "Midday"
        $outPath = "$briefsDir\$date-midday.md"
    }
    # Afternoon: ~3 PM
    elseif ($hour -eq 15 -and $minute -ge 0 -and $minute -le 3) {
        $briefType = "afternoon"
        $headerType = "Afternoon"
        $outPath = "$briefsDir\$date-afternoon.md"
    }
    # Daily/Weekly recap: ~4:30 PM
    elseif ($hour -eq 16 -and $minute -ge 25 -and $minute -le 40) {
        if ($dayOfWeek -eq "Friday") {
            $briefType = "weekly"
            $headerType = "Weekly Recap"
            $outPath = "$briefsDir\$date-weekly.md"
        } else {
            $briefType = "recap"
            $headerType = "Daily Recap"
            $outPath = "$briefsDir\$date-recap.md"
        }
    }
    # After hours: ~8 PM
    elseif ($hour -eq 20 -and $minute -ge 0 -and $minute -le 10) {
        $briefType = "afterhours"
        $headerType = "After Hours"
        $outPath = "$briefsDir\$date-afterhours.md"
    }
    # Afternoon late (3:30 PM) - special case
    elseif ($hour -eq 15 -and $minute -ge 25 -and $minute -le 40) {
        $briefType = "afternoon-extended"
        $headerType = "Afternoon Extended"
        $hhmm = $lwt.ToString("HHmm")
        $outPath = "$briefsDir\$date-afternoon-$hhmm.md"
    }
    # Evening edge cases
    elseif ($hour -ge 19 -and $hour -le 21) {
        $briefType = "afterhours"
        $headerType = "After Hours"
        $outPath = "$briefsDir\$date-afterhours.md"
    }
    else {
        # Fallback - use time
        $briefType = "session"
        $headerType = "Session"
        $hhmm = $lwt.ToString("HHmm")
        $outPath = "$briefsDir\$date-$hhmm-session.md"
    }
    
    # Build the file content
    $header = "# Bobby Axelrod - $headerType Brief`n## Date: $date`n`n"
    $fullContent = $header + $mainBrief
    
    # Write the file
    [System.IO.File]::WriteAllText($outPath, $fullContent, [System.Text.Encoding]::UTF8)
    
    $results += "SAVED: $briefType | $date $timeStr | $($mainBrief.Length) chars | $(Split-Path $outPath -Leaf)"
}

# Output results
$results | ForEach-Object { Write-Output $_ }
Write-Output ""
Write-Output "Total files processed: $($files.Count)"
Write-Output "Total saved: $(($results | Where-Object { $_ -like 'SAVED:*' }).Count)"
Write-Output "Total skipped: $(($results | Where-Object { $_ -like 'SKIP:*' }).Count)"
