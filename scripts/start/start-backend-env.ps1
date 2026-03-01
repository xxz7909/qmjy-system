param(
  [ValidateSet('dev','development','test','prod','production')][string]$Mode = 'dev',
  [string]$BindHost = '127.0.0.1',
  [int]$Port = 8000,
  [switch]$Detach,
  [string]$LogFile
)

$ErrorActionPreference = 'Stop'

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent (Split-Path -Parent $scriptDir)
Set-Location $root

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Start backend (loads .env.* by mode)" -ForegroundColor Cyan
Write-Host "Mode: $Mode  Host: $BindHost  Port: $Port" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

$py = Join-Path $root 'backend\venv\Scripts\python.exe'
if (-not (Test-Path $py)) {
  $py = 'python'
}

# backend/main.py 会按 --mode 加载：
# dev/development -> .env.development
# test            -> .env.test
# prod/production -> .env.production

$safeMode = $Mode -replace '[^a-zA-Z0-9_-]', '_'

if ($Detach) {
  if (-not $LogFile) {
    $logsDir = Join-Path $root 'logs'
    if (-not (Test-Path $logsDir)) {
      New-Item -ItemType Directory -Path $logsDir | Out-Null
    }
    $LogFile = Join-Path $logsDir ("backend-$safeMode-$Port.log")
  }

  $args = @(
    (Join-Path $root 'backend\main.py'),
    '--mode', $Mode,
    '--host', $BindHost,
    '--port', $Port
  )

  Write-Host "Detach: starting backend process" -ForegroundColor Yellow
  $outLog = $LogFile
  $errLog = "$LogFile.err"
  Write-Host "Stdout: $outLog" -ForegroundColor Yellow
  Write-Host "Stderr: $errLog" -ForegroundColor Yellow

  $proc = Start-Process -FilePath $py -ArgumentList $args -WorkingDirectory $root -RedirectStandardOutput $outLog -RedirectStandardError $errLog -NoNewWindow -PassThru

  $pidDir = Join-Path $root 'temp'
  if (-not (Test-Path $pidDir)) {
    New-Item -ItemType Directory -Path $pidDir | Out-Null
  }
  $pidFile = Join-Path $pidDir ("backend-$safeMode-$Port.pid")
  "$($proc.Id)" | Out-File -FilePath $pidFile -Encoding ASCII
  Write-Host "PID: $($proc.Id) (saved to $pidFile)" -ForegroundColor Yellow
  return
}

& $py (Join-Path $root 'backend\main.py') --mode $Mode --host $BindHost --port $Port
