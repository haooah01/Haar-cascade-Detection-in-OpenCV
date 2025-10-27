# Create data/haarcascades and download two Haar cascade XML files from OpenCV repo
$base = Join-Path -Path (Split-Path -Parent $MyInvocation.MyCommand.Definition) -ChildPath "data\haarcascades"
if (-not (Test-Path $base)) { New-Item -ItemType Directory -Path $base -Force | Out-Null }

$files = @(
    @{ url = 'https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_alt.xml'; out = 'haarcascade_frontalface_alt.xml' },
    @{ url = 'https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_eye_tree_eyeglasses.xml'; out = 'haarcascade_eye_tree_eyeglasses.xml' }
)

foreach ($f in $files) {
    $outPath = Join-Path $base $($f.out)
    Write-Host "Downloading $($f.url) -> $outPath"
    try {
        Invoke-WebRequest -Uri $f.url -OutFile $outPath -UseBasicParsing -ErrorAction Stop
    } catch {
        Write-Warning "Failed to download $($f.url): $_"
    }
}
Write-Host "Done. Files should be in: $base"
