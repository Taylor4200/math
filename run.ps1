# PowerShell script to replicate Makefile functionality
param(
    [string]$Game = "",
    [string]$Action = "run"
)

$Python = "python"
$VenvDir = "env"
$VenvPython = "$VenvDir\Scripts\python.exe"

function Setup-Environment {
    Write-Host "Setting up virtual environment..."
    if (-not (Test-Path $VenvDir)) {
        & $Python -m venv $VenvDir
    }
    
    Write-Host "Installing packages..."
    & $VenvPython -m pip install --upgrade pip
    & $VenvPython -m pip install -r requirements.txt
    & $VenvPython -m pip install -e .
    
    Write-Host "Virtual environment ready."
    Write-Host "To activate it, run: $VenvDir\Scripts\activate"
}

function Run-Game {
    param([string]$GameName)
    
    if (-not $GameName) {
        Write-Host "Error: Please specify a game name. Usage: .\run.ps1 -Game 0_0_lines"
        exit 1
    }
    
    Write-Host "Running game: $GameName"
    & $VenvPython "games\$GameName\run.py"
    
    # Check if compression is disabled and format books
    $runFile = "games\$GameName\run.py"
    if (Test-Path $runFile) {
        $content = Get-Content $runFile -Raw
        if ($content -match "compression\s*=\s*False") {
            Write-Host "Compression is disabled, formatting books files..."
            & $VenvPython "utils\format_books_json.py" "games\$GameName"
        } else {
            Write-Host "Compression is enabled, skipping formatting."
        }
    }
}

# Main execution
switch ($Action.ToLower()) {
    "setup" {
        Setup-Environment
    }
    "run" {
        if (-not (Test-Path $VenvDir)) {
            Write-Host "Virtual environment not found. Running setup first..."
            Setup-Environment
        }
        Run-Game -GameName $Game
    }
    default {
        Write-Host "Usage:"
        Write-Host "  .\run.ps1 -Action setup                    # Setup environment"
        Write-Host "  .\run.ps1 -Action run -Game 0_0_lines      # Run a game"
    }
} 