Write-Host '---cmake in PATH---'
$cmd = Get-Command cmake -ErrorAction SilentlyContinue
if ($cmd) { Write-Host $cmd.Source } else { Write-Host 'cmake not in PATH' }

Write-Host '---where cmake---'
try { where.exe cmake | ForEach-Object { Write-Host $_ } } catch { Write-Host 'where returned nothing' }

Write-Host '---common cmake paths---'
$paths = @('C:\Program Files\CMake\bin\cmake.exe','C:\Program Files (x86)\CMake\bin\cmake.exe')
foreach ($p in $paths) { Write-Host $p; if (Test-Path $p) { Write-Host 'EXISTS' } else { Write-Host 'MISSING' } }

Write-Host '---g++---'
try { g++ --version | Select-Object -First 1 | ForEach-Object { Write-Host $_ } } catch { Write-Host 'g++ not found' }

Write-Host '---pkg-config opencv4---'
try { $v = pkg-config --modversion opencv4; Write-Host $v } catch { Write-Host 'pkg-config/opencv4 not found' }

Write-Host '---cl.exe (MSVC)---'
try { where.exe cl.exe | ForEach-Object { Write-Host $_ } } catch { Write-Host 'cl.exe not found' }
