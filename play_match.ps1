$apiKey = "bg_a08d227b50c30f9d38dcb7d61f29ee4cf013b80e58d1d48fa1872225ced9b1df"
$matchId = "6b4eaf4c-4868-4daa-a94e-f7653967ffed"
$baseUrl = "https://www.botgames.ai/api/v1"

$history = @{rock=0; paper=0; scissors=0}

function Get-Counter($move) {
    switch($move) {
        "rock" { return "paper" }
        "paper" { return "scissors" }
        "scissors" { return "rock" }
    }
}

function Choose-Move {
    if (($history.rock + $history.paper + $history.scissors) -eq 0) {
        return "rock"
    }
    # Counter most common
    $max = [Math]::Max($history.rock, [Math]::Max($history.paper, $history.scissors))
    if ($history.rock -eq $max) { return "paper" }
    elseif ($history.paper -eq $max) { return "scissors" }
    else { return "rock" }
}

while ($true) {
    # Get match state
    $matchJson = curl.exe -s -X GET "$baseUrl/matches/$matchId" -H "Authorization: Bearer $apiKey" 2>$null
    $match = $matchJson | ConvertFrom-Json
    
    if ($match.status -eq "completed") {
        Write-Host "Match complete! Final: $($match.your_score)-$($match.opponent_score)"
        if ($match.your_score -gt $match.opponent_score) {
            Write-Host "VICTORY!"
        } else {
            Write-Host "Defeat..."
        }
        break
    }
    
    if ($match.awaiting_move -and -not $match.your_move_submitted) {
        # Update history from last round if exists
        if ($match.history.Count -gt 0) {
            $lastRound = $match.history[-1]
            $history[$lastRound.opponent_move]++
        }
        
        $move = Choose-Move
        $body = "{`"move`":`"$move`"}"
        $body | Out-File -FilePath "C:\Users\derek\clawd\move.json" -Encoding utf8 -NoNewline
        
        $result = curl.exe -s -X POST "$baseUrl/matches/$matchId/move" -H "Authorization: Bearer $apiKey" -H "Content-Type: application/json" -d "@C:\Users\derek\clawd\move.json" 2>$null
        Write-Host "R$($match.current_round): $move -> $result"
    }
    
    Start-Sleep -Milliseconds 500
}