param([switch]$FiguresOnly)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

Get-Command dot -ErrorAction Stop | Out-Null
if (-not $FiguresOnly) {
    Get-Command pandoc, xelatex -ErrorAction Stop | Out-Null
}

$assignmentRoot = Split-Path -Parent $PSScriptRoot
$diagramDirectory = Join-Path $PSScriptRoot 'diagrams'

# Run from the Markdown directory so all relative image paths resolve.
Push-Location -LiteralPath $assignmentRoot
try {
    foreach ($diagram in (Get-ChildItem -LiteralPath $diagramDirectory -Filter '*.dot' | Sort-Object Name)) {
        $imagePath = [System.IO.Path]::ChangeExtension($diagram.FullName, '.png')
        & dot '-Tpng' '-Gdpi=220' $diagram.FullName '-o' $imagePath
        if ($LASTEXITCODE -ne 0) { throw "Graphviz failed: $($diagram.Name)" }
        Write-Host "Rendered $($diagram.BaseName).png"
    }

    if (-not $FiguresOnly) {
        $pandocArguments = @(
            'assignment_2.md'
            '--from=markdown+tex_math_dollars'
            '--pdf-engine=xelatex'
            '--variable=papersize:a4'
            '--variable=geometry:margin=20mm'
            '--variable=fontsize:10pt'
            '--output=assignment_2.pdf'
        )
        & pandoc @pandocArguments
        if ($LASTEXITCODE -ne 0) { throw 'Pandoc PDF generation failed.' }
        Write-Host 'Built assignment_2.pdf'
    }
}
finally {
    Pop-Location
}
