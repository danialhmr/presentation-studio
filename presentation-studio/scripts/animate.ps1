# PowerPoint for Windows. Work on a hidden read-only source and save a separate PPTX.
[CmdletBinding(DefaultParameterSetName='Apply')]
param(
 [Parameter(Mandatory)][string]$Source,
 [Parameter(Mandatory,ParameterSetName='Inspect')][switch]$Inspect,
 [Parameter(Mandatory,ParameterSetName='Apply')][string]$Plan,
 [Parameter(Mandatory,ParameterSetName='Apply')][string]$Output
)
Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'
$sourcePath=(Resolve-Path -LiteralPath $Source).ProviderPath
if ([IO.Path]::GetExtension($sourcePath) -ine '.pptx') {throw 'Supply a .pptx source.'}
if (!$Inspect) {
 $dest=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Output)
 if ([IO.Path]::GetExtension($dest) -ine '.pptx' -or (Test-Path -LiteralPath $dest)) {throw 'Choose an unused .pptx destination.'}
 if (!(Test-Path -LiteralPath ([IO.Path]::GetDirectoryName($dest)) -PathType Container)) {throw 'Missing output directory.'}
 $recipe=Get-Content -LiteralPath $Plan -Raw -Encoding UTF8 | ConvertFrom-Json
 if (!$recipe.PSObject.Properties['morph'] -or !$recipe.PSObject.Properties['animations']) {throw 'Plan needs morph and animations arrays.'}
 if (!(@($recipe.morph).Count + @($recipe.animations).Count)) {throw 'Empty plan.'}
}
function Get-PlanShape($Slide,[int]$Id) {
 $index=[int]$Slide.SlideIndex
 if (!$catalog.ContainsKey($index)) {
  $map=@{}; $names=@{}
  foreach ($item in $Slide.Shapes) {
   $oid=[int]$item.Id
   $map[$oid]=$item
   if ($item.Name.StartsWith('!!')) {
    if ($names.ContainsKey($item.Name)) {throw "Ambiguous existing pair on slide $index"}
    $names[$item.Name]=$oid
   }
  }
  $catalog[$index]=$map
  $reserved[$index]=$names
 }
 if ($catalog[$index].ContainsKey($Id)) {return $catalog[$index][$Id]}
 throw "No top-level object $Id on slide $($Slide.SlideIndex)"
}
function Get-PlanSlide([int]$Index) {
 if ($Index -lt 1 -or $Index -gt $deck.Slides.Count) {throw "Invalid slide $Index"}
 return $deck.Slides.Item($Index)
}
function Set-PairName($Slide,$Object,[string]$Name) {
 $key="$($Slide.SlideIndex)/$($Object.Id)"
 if ($bound.ContainsKey($key) -and $bound[$key] -ne $Name) {throw "Ambiguous match on $key"}
 if ($Object.Name.StartsWith('!!') -and $Object.Name -cne $Name) {throw "Existing match on $key"}
 $names=$reserved[[int]$Slide.SlideIndex]
 if ($names.ContainsKey($Name) -and $names[$Name] -ne $Object.Id) {throw "Duplicate $Name on slide $($Slide.SlideIndex)"}
 $names[$Name]=[int]$Object.Id
 $Object.Name=$Name
 $bound[$key]=$Name
}
function Get-Duration([double]$Value) {
 if ($Value -lt 0.05 -or $Value -gt 60) {throw 'Expected a duration in seconds from 0.05 to 60.'}
 return [single]$Value
}
$app=New-Object -ComObject PowerPoint.Application
$deck=$null
try {
 foreach ($openDeck in $app.Presentations) {
  if ($openDeck.FullName -eq $sourcePath) {throw 'Source is open. Use a saved working copy.'}
 }
 $deck=$app.Presentations.Open($sourcePath,-1,0,0)
 if ($Inspect) {
  $rows=foreach ($s in $deck.Slides) {
   $objects=foreach ($o in $s.Shapes) {
    [ordered]@{id=$o.Id;name=$o.Name;type=$o.Type;x=$o.Left;y=$o.Top;w=$o.Width;h=$o.Height}
   }
   [ordered]@{slide=$s.SlideIndex;transition=$s.SlideShowTransition.EntryEffect;effects=$s.TimeLine.MainSequence.Count;objects=@($objects)}
  }
  ConvertTo-Json -InputObject @($rows) -Depth 6
  return
 }
 $bound=@{};$seen=@{};$catalog=@{};$reserved=@{}
 foreach ($m in $recipe.morph) {
  $i=[int]$m.to
  $start=Get-PlanSlide ($i-1)
  $end=Get-PlanSlide $i
  if ($seen.ContainsKey($i) -or !@($m.pairs).Count) {throw "Expected one nonempty pair list per destination $i"}
  $seen[$i]=$true
  $used=@{}
  foreach ($pair in $m.pairs) {
   $tag=[string]$pair.tag
   if ($tag -notmatch '^[a-zA-Z0-9_-]{1,55}$' -or $used.ContainsKey($tag)) {throw "Invalid or repeated tag $tag"}
   $used[$tag]=$true
   $left=Get-PlanShape $start $pair.fromId
   $right=Get-PlanShape $end $pair.toId
   if ($left.Type -ne $right.Type -or $left.Type -in @(3,19,24)) {throw "Use compatible simple shapes for $tag"}
   Set-PairName $start $left "!!$tag"
   Set-PairName $end $right "!!$tag"
  }
  $tr=$end.SlideShowTransition
  $tr.EntryEffect=3954
  if ($tr.EntryEffect -ne 3954) {throw 'Object Morph is unavailable in this PowerPoint build.'}
  $tr.Duration=Get-Duration $m.seconds
 }
 $fx=@{fade=10;appear=1;wipe=22;zoom=23;move=149}
 $triggers=@{click=1;with=2;after=3}
 foreach ($a in $recipe.animations) {
  $s=Get-PlanSlide $a.slide
  $o=Get-PlanShape $s $a.id
  $kind=[string]$a.effect
  $when=[string]$a.trigger
  if (!$fx.ContainsKey($kind) -or !$triggers.ContainsKey($when)) {throw 'Unknown effect or trigger.'}
  $seq=$s.TimeLine.MainSequence
  $e=$seq.AddEffect($o,[int]$fx[$kind],0,[int]$triggers[$when])
  if ($kind -eq 'move') {
   $width=[double]$deck.PageSetup.SlideWidth
   $height=[double]$deck.PageSetup.SlideHeight
   $points=@($a)
   if ($a.PSObject.Properties['points']) { $points=@($a.points) }
   if ($points.Count -eq 0) {throw 'Empty move.'}
   $path='M 0 0'
   $lastX=0;$lastY=0
   foreach ($pt in $points) {
    $dx=[double]$pt.dx;$dy=[double]$pt.dy
    if ([double]::IsNaN($dx) -or [double]::IsNaN($dy) -or [double]::IsInfinity($dx) -or [double]::IsInfinity($dy)) {throw 'Invalid coordinate.'}
    if (($dx -eq $lastX -and $dy -eq $lastY) -or $o.Left+$dx -lt -0.05 -or $o.Top+$dy -lt -0.05 -or $o.Left+$o.Width+$dx -gt ($width+0.05) -or $o.Top+$o.Height+$dy -gt ($height+0.05)) {throw 'Empty or off-slide move.'}
    $path+=[string]::Format([Globalization.CultureInfo]::InvariantCulture,' L {0:0.########} {1:0.########}',($dx/$width),($dy/$height))
    $lastX=$dx;$lastY=$dy
   }
   $path+=' E'
   $motion=$e.Behaviors.Item(1).MotionEffect
   $motion.Path=$path
  }
  if ($kind -ne 'appear') {$e.Timing.Duration=Get-Duration $a.seconds}
  if ($a.PSObject.Properties['delay']) {
   if ($a.delay -lt 0) {throw 'Negative delay.'}
   $e.Timing.TriggerDelayTime=[single]$a.delay
  }
 }
 if (Test-Path -LiteralPath $dest) {throw 'Destination already exists.'}
 $deck.SaveCopyAs($dest,24)
 Write-Output "Wrote $dest"
} finally {
 if ($null -ne $deck) {$deck.Close()}
 [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}
