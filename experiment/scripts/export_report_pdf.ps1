param(
    [Parameter(Mandatory = $true)][string]$Document,
    [Parameter(Mandatory = $true)][string]$Output,
    [int]$TimeoutSeconds = 120
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $Document).Path
$destination = [System.IO.Path]::GetFullPath($Output)
$directory = [System.IO.Path]::GetDirectoryName($destination)
[System.IO.Directory]::CreateDirectory($directory) | Out-Null
$temporary = Join-Path $directory ([System.IO.Path]::GetRandomFileName() + '.pdf')
$exportStarted = Get-Date
$job = $null
try {
    Write-Output "Starting Word PDF export (timeout ${TimeoutSeconds}s)"
    $worker = {
        param($sourcePath, $temporaryPath)
        $word = $null
        $opened = $null
        try {
            $word = New-Object -ComObject Word.Application
            $word.Visible = $false
            $word.DisplayAlerts = 0
            $opened = $word.Documents.Open($sourcePath, $false, $true)
            $opened.ExportAsFixedFormat($temporaryPath, 17, $false, 0, 0, 1, 1, 0, $true, $false, 0, $true, $true, $false)
            'PDF rendered'
        } finally {
            if ($opened -ne $null) { $opened.Close($false); [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($opened) }
            if ($word -ne $null) { $word.Quit(); [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) }
        }
    }
    $job = Start-Job -ScriptBlock $worker -ArgumentList $source, $temporary
    if (-not (Wait-Job -Job $job -Timeout $TimeoutSeconds)) {
        Stop-Job -Job $job -ErrorAction SilentlyContinue
        throw "Word PDF export timed out after $TimeoutSeconds seconds."
    }
    Receive-Job -Job $job -ErrorAction Stop | ForEach-Object { Write-Output $_ }
    if ($job.State -ne 'Completed') { throw "Word PDF export job ended in state $($job.State)." }
    if (-not (Test-Path -LiteralPath $temporary)) {
        throw 'Word did not create the PDF.'
    }
    if (Test-Path -LiteralPath $destination) {
        Write-Output "Replacing existing PDF $destination"
        Remove-Item -LiteralPath $destination -Force
    }
    Move-Item -LiteralPath $temporary -Destination $destination
    $exported = Get-Item -LiteralPath $destination
    if ($exported.LastWriteTime -lt $exportStarted -or $exported.Length -le 0) {
        throw 'PDF output was not refreshed by this export.'
    }
    Write-Output "Exported $destination"
} finally {
    if ($job -ne $null) { Remove-Job -Job $job -Force -ErrorAction SilentlyContinue }
    if (Test-Path -LiteralPath $temporary) {
        Remove-Item -LiteralPath $temporary -Force
    }
}
