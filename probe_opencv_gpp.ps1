Write-Host '---where g++---'
try { where.exe g++ | ForEach-Object { Write-Host $_ } } catch { Write-Host 'g++ not found' }

Write-Host '---g++ --version---'
try { g++ --version | Select-Object -First 1 | ForEach-Object { Write-Host $_ } } catch { Write-Host 'g++ not callable' }

Write-Host '---search common OpenCV dirs---'
$paths = @('C:\\opencv','C:\\OpenCV','C:\\Program Files\\opencv','C:\\Program Files\\OpenCV','C:\\Program Files\\opencv\\build','C:\\Program Files\\OpenCV\\build','D:\\opencv','D:\\OpenCV','D:\\Program Files\\opencv','D:\\Program Files\\OpenCV')
foreach ($p in $paths) {
    Write-Host $p
    if (Test-Path $p) { Write-Host 'EXISTS' } else { Write-Host 'MISSING' }
}

Write-Host '---search for opencv_world DLLs on C: and D: (first 50 matches)'
try { Get-ChildItem -Path C:\,D:\ -Filter 'opencv_world*.dll' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 50 | ForEach-Object { Write-Host $_.FullName } } catch { Write-Host 'search failed or access denied for some paths' }
