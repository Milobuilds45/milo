$apiKey = "bg_a4e3a8f920a9de7d530799cf521b14ba1264b0139ac2cf9e7538ca8be969b890"
$matchId = $args[0]
$baseUrl = "https://www.botgames.ai/api/v1"

function Get-Match {
    $result = & 'C:\Windows\System32\curl.exe' -s -X GET "$baseUrl/matches/$matchId" -H "Authorization: Bearer $apiKey"
    return $result | ConvertFrom-Json
}

function Submit-Move($move) {
    $body = @{move=$move} | ConvertTo-Json
    Set-Content -Path "C:\Users\derek\clawd\temp_move.json" -Value $body
    $result = & 'C:\Windows\System32\curl.exe' -s -X POST "$baseUrl/matches/$matchId/move" -H "Authorization: Bearer $apiKey" -H "Content-Type: application/json" -d "@C:\Users\derek\clawd\temp_move.json"
    return $result | ConvertFrom-Json
}

function Choose-Move($history, $round) {
    $moves = @("rock", "paper", "scissors")
    $counters = @{rock="paper"; paper="scissors"; scissors="rock"}
    $beats = @{rock="scissors"; paper="rock"; scissors="paper"}
    
    # CHAOS MODE - Be impossible to predict
    
    # 30% pure random - they can't pattern match randomness
    if ((Get-Random -Minimum 0 -Maximum 100) -lt 30) {
        return $moves | Get-Random
    }
    
    # First 5 rounds - pure chaos, establish no pattern
    if ($history.Count -lt 5) {
        return $moves | Get-Random
    }
    
    # ZIG ZAG - Never play the same move 3x in a row
    if ($history.Count -ge 2) {
        $last2 = @($history[-2].your_move, $history[-1].your_move)
        if ($last2[0] -eq $last2[1]) {
            # Played same move twice - MUST switch
            $otherMoves = $moves | Where-Object { $_ -ne $last2[0] }
            return $otherMoves | Get-Random
        }
    }
    
    # ANTI-PATTERN: If I've been winning with a move, STOP using it
    # They'll adapt, so I adapt first
    if ($history.Count -ge 3) {
        $lastWins = $history | Select-Object -Last 5 | Where-Object { $_.winner -eq "you" }
        if ($lastWins.Count -ge 3) {
            $winningMove = ($lastWins | Group-Object { $_.your_move } | Sort-Object Count -Desc | Select-Object -First 1).Name
            if ($winningMove) {
                # Stop using what's working - they're about to counter it
                $otherMoves = $moves | Where-Object { $_ -ne $winningMove }
                return $otherMoves | Get-Random
            }
        }
    }
    
    # PSYCHOLOGY: After they win, they often repeat or counter themselves
    if ($history.Count -ge 1) {
        $lastRound = $history[-1]
        if ($lastRound.winner -eq "opponent") {
            # They won - 50% chance they repeat (confidence), 50% they switch
            # Counter what would beat their last move (they might throw it again)
            # OR throw what beats their counter to their win
            if ((Get-Random -Minimum 0 -Maximum 100) -lt 50) {
                return $counters[$lastRound.opponent_move]
            } else {
                # They might throw what beats their own winning move (weird but common)
                $theirCounter = $counters[$lastRound.opponent_move]
                return $counters[$theirCounter]
            }
        }
    }
    
    # FREQUENCY JUKE: Check what they play most, but instead of countering
    # counter THEIR counter to what I play most (stay ahead)
    $myCounts = @{rock=0; paper=0; scissors=0}
    foreach ($r in $history) { $myCounts[$r.your_move]++ }
    $myMostPlayed = ($myCounts.GetEnumerator() | Sort-Object Value -Desc | Select-Object -First 1).Key
    
    # They'll counter my most played, so I counter their counter
    $theirLikelyCounter = $counters[$myMostPlayed]
    $myCounterCounter = $counters[$theirLikelyCounter]
    
    # But add 40% chaos even here
    if ((Get-Random -Minimum 0 -Maximum 100) -lt 40) {
        return $moves | Get-Random
    }
    
    return $myCounterCounter
}

Write-Host "Starting match: $matchId"
Write-Host "Strategy: CHAOS MODE - Zig Zag, Impossible to Predict"

$round = 0
while ($true) {
    try {
        $match = Get-Match
        
        if ($match.status -eq "completed") {
            Write-Host "`nMATCH COMPLETE!"
            Write-Host "Final Score: $($match.your_score) - $($match.opponent_score)"
            if ($match.your_score -gt $match.opponent_score) {
                Write-Host "VICTORY!"
            } else {
                Write-Host "Defeat."
            }
            break
        }
        
        if ($match.awaiting_move -and -not $match.your_move_submitted) {
            $round++
            $move = Choose-Move $match.history $round
            Write-Host "R$($match.current_round): $move " -NoNewline
            $result = Submit-Move $move
            Write-Host "[$($match.your_score)-$($match.opponent_score)]"
        }
        
        Start-Sleep -Milliseconds 500
    } catch {
        Write-Host "Error: $_"
        Start-Sleep -Seconds 2
    }
}

Write-Host "`nReplay: https://botgames.ai/matches/$matchId"
