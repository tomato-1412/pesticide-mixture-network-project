param(
    [Parameter(Mandatory = $true)][string]$Document,
    [Parameter(Mandatory = $true)][string]$Output
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $Document).Path
$destination = [System.IO.Path]::GetFullPath($Output)
$directory = [System.IO.Path]::GetDirectoryName($destination)
[System.IO.Directory]::CreateDirectory($directory) | Out-Null
$temporary = Join-Path $directory ([System.IO.Path]::GetRandomFileName() + '.pdf')
$word = $null
$opened = $null
try {
    Write-Output 'Starting Word PDF export'
    $word = New-Object -ComObject Word.Application
    Write-Output 'Word started'
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $opened = $word.Documents.Open($source, $false, $true)
    Write-Output 'DOCX opened'
    # ExportAsFixedFormat is Word's PDF-specific API. SaveAs2 can remain
    # blocked on an interactive conversion dialog in unattended runs.
    $opened.ExportAsFixedFormat($temporary, 17, $false, 0, 0, 1, 1, 0, $true, $false, 0, $true, $true, $false)
    Write-Output 'PDF rendered'
    if (-not (Test-Path -LiteralPath $temporary)) {
        throw 'Word did not create the PDF.'
    }
    $opened.Close($false)
    [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($opened)
    $opened = $null
    $word.Quit()
    [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word)
    $word = $null
    Move-Item -LiteralPath $temporary -Destination $destination -Force
    Write-Output "Exported $destination"
} finally {
    if ($opened -ne $null) {
        $opened.Close($false)
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($opened)
    }
    if ($word -ne $null) {
        $word.Quit()
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word)
    }
    if (Test-Path -LiteralPath $temporary) {
        Remove-Item -LiteralPath $temporary -Force
    }
}
