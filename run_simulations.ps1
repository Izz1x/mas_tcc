#!/usr/bin/env pwsh
# Script to run simulation twice with different trader_3 configurations
# 
# This script:
# 1. First run: Comments trader_3 (governo_trader.asl), uncomments trader_3 (trader_1.asl)
# 2. Runs simulation and saves output to csv_output1
# 3. Second run: Reverses changes (comments trader_1.asl, uncomments governo_trader.asl)
# 4. Runs simulation again and saves output to csv_output2

param(
    [switch]$SkipFirstRun,
    [switch]$SkipSecondRun
)

$ErrorActionPreference = "Stop"

# Configuration
$JCM_FILE = "oops.jcm"
$GRADLEW = ".\gradlew.bat"
$CSV_OUTPUT_DIR = "csv_output"
$CSV_OUTPUT_DIR_1 = "csv_output1"
$CSV_OUTPUT_DIR_2 = "csv_output2"

# Trader 3 configuration patterns
# We'll use line-by-line replacement to handle exact formatting

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $color = switch ($Level) {
        "ERROR" { "Red" }
        "WARN" { "Yellow" }
        "SUCCESS" { "Green" }
        default { "White" }
    }
    Write-Host "[$timestamp] [$Level] $Message" -ForegroundColor $color
}

function ToggleTrader3Config {
    param(
        [string]$ConfigFile,
        [bool]$UseTrader1
    )
    
    Write-Log "Reading $ConfigFile..."
    # Read file and handle BOM if present (Get-Content handles this automatically)
    $lines = Get-Content -Path $ConfigFile -Encoding UTF8
    
    $newLines = @()
    $i = 0
    
    while ($i -lt $lines.Count) {
        $line = $lines[$i]
        
        # Check if we're at the active trader_3 block (trader_1.asl version)
        if ($line -match '^\s*agent trader_3: trader_1\.asl' -and $line -notmatch '^\s*//') {
            if ($UseTrader1) {
                # Keep it active (copy all lines until closing brace)
                Write-Log "Keeping trader_3 (trader_1.asl) active..."
                while ($i -lt $lines.Count) {
                    $newLines += $lines[$i]
                    $i++
                    # Stop when we hit the closing brace
                    if ($lines[$i-1] -match '^\s*\}') {
                        break
                    }
                }
            } else {
                # Comment out trader_1.asl version
                Write-Log "Commenting trader_3 (trader_1.asl)..."
                # First line: add // after 2 spaces, match format
                $newLines += "  //   agent trader_3: trader_1.asl {"
                $i++
                # Process active lines and comment them
                while ($i -lt $lines.Count) {
                    if ($lines[$i] -match '^\s*\}') {
                        # Closing brace
                        $newLines += "  // }"
                        $i++
                        break
                    } else {
                        # Comment the line: 2 spaces + // + 3 spaces + content
                        $trimmed = $lines[$i].TrimStart()
                        $commented = "  //   " + $trimmed
                        $newLines += $commented
                        $i++
                    }
                }
            }
            continue
        }
        
        # Check if we're at the commented trader_3 block (trader_1.asl version)
        if ($line -match '^\s*//\s+agent trader_3: trader_1\.asl') {
            if ($UseTrader1) {
                # Uncomment trader_1.asl version
                Write-Log "Uncommenting trader_3 (trader_1.asl)..."
                # First line: remove // and extra spaces, keep 2-space indentation
                $newLines += "  agent trader_3: trader_1.asl {"
                $i++
                # Process commented lines within the block
                while ($i -lt $lines.Count -and $lines[$i] -match '^\s*//') {
                    # Remove leading whitespace, //, and following spaces, then add 4-space indentation
                    $uncommented = $lines[$i] -replace '^\s*//\s*', '    '
                    $newLines += $uncommented
                    $i++
                }
                # Handle closing brace
                if ($i -lt $lines.Count -and $lines[$i] -match '^\s*//\s*\}') {
                    $newLines += "  }"
                    $i++
                }
            } else {
                # Keep it commented (copy all commented lines)
                while ($i -lt $lines.Count) {
                    $newLines += $lines[$i]
                    $i++
                    # Stop when we hit the closing brace comment
                    if ($lines[$i-1] -match '^\s*//\s*\}') {
                        break
                    }
                }
            }
            continue
        }
        
        # Check if we're at the commented trader_3 block (governo_trader.asl version)
        if ($line -match '^\s*//\s+agent trader_3: governo_trader\.asl' -or ($line -match '^\s*//\s*agent trader_3: governo_trader\.asl')) {
            if ($UseTrader1) {
                # Keep it commented (copy all commented lines)
                while ($i -lt $lines.Count) {
                    $newLines += $lines[$i]
                    $i++
                    # Stop when we hit the closing brace comment
                    if ($lines[$i-1] -match '^\s*//\s*\}') {
                        break
                    }
                }
            } else {
                # Uncomment governo_trader.asl version
                Write-Log "Uncommenting trader_3 (governo_trader.asl)..."
                # First line: remove // and extra spaces, keep 2-space indentation
                $newLines += "  agent trader_3: governo_trader.asl {"
                $i++
                # Process commented lines within the block
                while ($i -lt $lines.Count -and $lines[$i] -match '^\s*//') {
                    # Remove leading whitespace, //, and following spaces, then add 4-space indentation
                    $uncommented = $lines[$i] -replace '^\s*//\s*', '    '
                    $newLines += $uncommented
                    $i++
                }
                # Handle closing brace
                if ($i -lt $lines.Count -and $lines[$i] -match '^\s*//\s*\}') {
                    $newLines += "  }"
                    $i++
                }
            }
            continue
        }
        
        # Check if we're at the active trader_3 block (governo_trader.asl version)
        if ($line -match '^\s*agent trader_3: governo_trader\.asl' -and $line -notmatch '^\s*//') {
            if ($UseTrader1) {
                # Comment out governo_trader.asl version
                Write-Log "Commenting trader_3 (governo_trader.asl)..."
                # First line: add // after 2 spaces, match format of commented trader_1 block
                $newLines += "  // agent trader_3: governo_trader.asl {"
                $i++
                # Process active lines and comment them
                while ($i -lt $lines.Count) {
                    if ($lines[$i] -match '^\s*\}') {
                        # Closing brace
                        $newLines += "  // }"
                        $i++
                        break
                    } else {
                        # Comment the line: 2 spaces + // + 3 spaces + content
                        # For lines with 4-space indentation (like "    focus"), we want "  //   focus"
                        $trimmed = $lines[$i].TrimStart()
                        $commented = "  //   " + $trimmed
                        $newLines += $commented
                        $i++
                    }
                }
            } else {
                # Keep it active (copy all lines until closing brace)
                Write-Log "Keeping trader_3 (governo_trader.asl) active..."
                while ($i -lt $lines.Count) {
                    $newLines += $lines[$i]
                    $i++
                    # Stop when we hit the closing brace
                    if ($lines[$i-1] -match '^\s*\}') {
                        break
                    }
                }
            }
            continue
        }
        
        # Default: keep the line as is
        $newLines += $line
        $i++
    }
    
    Write-Log "Writing updated configuration to $ConfigFile..."
    # Write UTF-8 without BOM to avoid JaCaMo parser errors
    $utf8NoBom = New-Object System.Text.UTF8Encoding $false
    [System.IO.File]::WriteAllLines($ConfigFile, $newLines, $utf8NoBom)
    Write-Log "Configuration updated successfully" -Level "SUCCESS"
}

function WaitForGradle {
    param([string]$RunDescription)
    
    Write-Log "Starting simulation: $RunDescription"
    Write-Log "Running $GRADLEW run..."
    Write-Log "Please wait for the simulation to complete..."
    Write-Log ""
    
    # Run gradlew.bat and wait for completion
    # Using & operator to invoke and wait, capturing exit code
    & $GRADLEW
    $exitCode = $LASTEXITCODE
    
    Write-Log ""
    if ($exitCode -eq 0) {
        Write-Log "Simulation completed successfully: $RunDescription" -Level "SUCCESS"
        return $true
    } else {
        Write-Log "Simulation failed with exit code ${exitCode}: $RunDescription" -Level "ERROR"
        return $false
    }
}

function CleanAndCopyOutput {
    param(
        [string]$SourceDir,
        [string]$TargetDir
    )
    
    Write-Log "Managing output folders: $SourceDir -> $TargetDir"
    
    # Remove target directory if it exists
    if (Test-Path $TargetDir) {
        Write-Log "Removing existing $TargetDir..."
        Remove-Item -Path $TargetDir -Recurse -Force
    }
    
    # Check if source directory exists
    if (-not (Test-Path $SourceDir)) {
        Write-Log "Source directory $SourceDir does not exist!" -Level "ERROR"
        return $false
    }
    
    # Copy source to target
    Write-Log "Copying $SourceDir to $TargetDir..."
    Copy-Item -Path $SourceDir -Destination $TargetDir -Recurse -Force
    
    Write-Log "Output folder management completed: $TargetDir" -Level "SUCCESS"
    return $true
}

function RemoveBOM {
    param([string]$FilePath)
    
    # Check if file has BOM and remove it
    $bytes = [System.IO.File]::ReadAllBytes($FilePath)
    if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) {
        Write-Log "Removing BOM from $FilePath..."
        # Read file content without BOM interpretation
        $utf8NoBom = New-Object System.Text.UTF8Encoding $false
        $content = [System.IO.File]::ReadAllLines($FilePath, $utf8NoBom)
        # Write back without BOM
        [System.IO.File]::WriteAllLines($FilePath, $content, $utf8NoBom)
        Write-Log "BOM removed successfully" -Level "SUCCESS"
    }
}

function Main {
    Write-Log "========================================"
    Write-Log "Simulation Automation Script"
    Write-Log "========================================"
    Write-Log ""
    
    # Verify files exist
    if (-not (Test-Path $JCM_FILE)) {
        Write-Log "Error: $JCM_FILE not found!" -Level "ERROR"
        exit 1
    }
    
    if (-not (Test-Path $GRADLEW)) {
        Write-Log "Error: $GRADLEW not found!" -Level "ERROR"
        exit 1
    }
    
    # Remove BOM from oops.jcm if present (fixes JaCaMo parser error)
    RemoveBOM -FilePath $JCM_FILE
    
    $failed = $false
    
    # ========================================
    # FIRST SIMULATION RUN
    # ========================================
    if (-not $SkipFirstRun) {
        Write-Log ""
        Write-Log "========================================"
        Write-Log "FIRST SIMULATION RUN"
        Write-Log "========================================"
        Write-Log "Configuration: trader_3 using trader_1.asl"
        Write-Log ""
        
        try {
            # Switch to trader_1.asl configuration
            ToggleTrader3Config -ConfigFile $JCM_FILE -UseTrader1 $true
            
            # Run simulation
            $success = WaitForGradle -RunDescription "First run (trader_1.asl)"
            
            if (-not $success) {
                Write-Log "First simulation failed!" -Level "ERROR"
                $failed = $true
            } else {
                # Clean and copy output
                $success = CleanAndCopyOutput -SourceDir $CSV_OUTPUT_DIR -TargetDir $CSV_OUTPUT_DIR_1
                if (-not $success) {
                    Write-Log "Failed to copy output for first run!" -Level "ERROR"
                    $failed = $true
                }
            }
        } catch {
            Write-Log "Error during first simulation run: $_" -Level "ERROR"
            $failed = $true
        }
    } else {
        Write-Log "Skipping first simulation run (SkipFirstRun flag set)"
    }
    
    # ========================================
    # SECOND SIMULATION RUN
    # ========================================
    if (-not $SkipSecondRun -and -not $failed) {
        Write-Log ""
        Write-Log "========================================"
        Write-Log "SECOND SIMULATION RUN"
        Write-Log "========================================"
        Write-Log "Configuration: trader_3 using governo_trader.asl"
        Write-Log ""
        
        try {
            # Switch to governo_trader.asl configuration
            ToggleTrader3Config -ConfigFile $JCM_FILE -UseTrader1 $false
            
            # Run simulation
            $success = WaitForGradle -RunDescription "Second run (governo_trader.asl)"
            
            if (-not $success) {
                Write-Log "Second simulation failed!" -Level "ERROR"
                $failed = $true
            } else {
                # Overwrite csv_output2 with new csv_output
                $success = CleanAndCopyOutput -SourceDir $CSV_OUTPUT_DIR -TargetDir $CSV_OUTPUT_DIR_2
                if (-not $success) {
                    Write-Log "Failed to copy output for second run!" -Level "ERROR"
                    $failed = $true
                }
            }
        } catch {
            Write-Log "Error during second simulation run: $_" -Level "ERROR"
            $failed = $true
        }
    } else {
        if ($SkipSecondRun) {
            Write-Log "Skipping second simulation run (SkipSecondRun flag set)"
        }
    }
    
    # ========================================
    # FINAL SUMMARY
    # ========================================
    Write-Log ""
    Write-Log "========================================"
    Write-Log "SIMULATION AUTOMATION COMPLETE"
    Write-Log "========================================"
    
    if ($failed) {
        Write-Log "Some simulations failed. Please check the errors above." -Level "ERROR"
        exit 1
    } else {
        Write-Log "All simulations completed successfully!" -Level "SUCCESS"
        Write-Log ""
        Write-Log "Next steps:"
        Write-Log "  1. Run: python generate_report.py"
        Write-Log "  2. Run: python report_comparison.py"
        Write-Log ""
        exit 0
    }
}

# Run main function
Main

