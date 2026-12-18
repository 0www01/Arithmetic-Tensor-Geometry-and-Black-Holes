$ErrorActionPreference='Stop'
$edge=Join-Path ([Environment]::GetEnvironmentVariable('ProgramFiles(x86)')) 'Microsoft\Edge\Application\msedge.exe'
$doc=Join-Path $PSScriptRoot 'report-zh.html'
$pdf=Join-Path $PSScriptRoot 'report-zh.pdf'
$profile=Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$url=([System.Uri]::new($doc)).AbsoluteUri
$flags=@('--headless','--disable-gpu','--disable-extensions','--no-first-run','--no-pdf-header-footer','--disable-background-networking',("--user-data-dir=""$profile"""),("--print-to-pdf=""$pdf"""),$url)
$p=Start-Process -FilePath $edge -ArgumentList $flags -WindowStyle Hidden -Wait -PassThru
if($p.ExitCode -ne 0 -or !(Test-Path -LiteralPath $pdf)){throw 'PDF rendering failed'}
Get-Item -LiteralPath $pdf | Select-Object Name, Length
