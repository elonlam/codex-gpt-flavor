param(
  [Parameter(Mandatory=$true)][string]$SpecFile,
  [Parameter(Mandatory=$true)][string]$OutFile
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
if (-not ('AskChoice.UI' -as [type])) {
  $csPath = Join-Path $PSScriptRoot 'ask_choice_ui.cs'
  $dir = Split-Path ([System.Windows.Forms.Form].Assembly.Location)
  $names = 'System.Private.CoreLib.dll','System.Runtime.dll','System.Collections.dll','System.ComponentModel.Primitives.dll','System.Drawing.Common.dll','System.Drawing.Primitives.dll','System.Windows.Forms.dll','System.Windows.Forms.Primitives.dll','System.Runtime.InteropServices.dll','System.Threading.dll','netstandard.dll','System.Private.Windows.Core.dll','System.Private.Windows.GdiPlus.dll','System.ComponentModel.dll'
  $refs = @(); foreach ($n in $names) { $p = Join-Path $dir $n; if (Test-Path -LiteralPath $p) { $refs += $p } }
  Add-Type -TypeDefinition (Get-Content -LiteralPath $csPath -Raw -Encoding UTF8) -ReferencedAssemblies $refs
}
$spec = Get-Content -LiteralPath $SpecFile -Raw -Encoding UTF8 | ConvertFrom-Json
$opts = @($spec.options)
$labels = [string[]]@($opts | ForEach-Object { [string]$_.label })
$descs = [string[]]@($opts | ForEach-Object { if ($_.desc) { [string]$_.desc } else { '' } })
$defIdx = 0
for ($i = 0; $i -lt $opts.Count; $i++) { if ($opts[$i].default -eq $true) { $defIdx = $i; break } }
$timeout = 25
if ($null -ne $spec.timeout) { $timeout = [int]$spec.timeout }
$header = ''
if ($spec.header) { $header = [string]$spec.header }
$tag = '推荐'
if ($spec.tag) { $tag = [string]$spec.tag }
$footer = '{0} 秒后自动按「{1}」继续 · 点一下选项即可 · Esc 跳过'
if ($spec.footer) { $footer = [string]$spec.footer }
$json = [AskChoice.UI]::Run($header, [string]$spec.question, $tag, $footer, $timeout, $labels, $descs, $defIdx)
[System.IO.File]::WriteAllText($OutFile, $json, (New-Object System.Text.UTF8Encoding($false)))