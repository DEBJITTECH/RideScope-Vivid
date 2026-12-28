$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$dest=New-Item -ItemType Directory -Force 'RideScope.Report/StaticResources/RegisteredResources'
function Hue($c){[Drawing.ColorTranslator]::FromHtml("#$c")}
function PaintFill($c){[Drawing.SolidBrush]::new((Hue $c))}
function Rounded($x,$y,$w,$h,$r,$c){
 $path=[Drawing.Drawing2D.GraphicsPath]::new()
 $d=2*$r
 $path.AddArc($x,$y,$d,$d,180,90)
 $path.AddArc(($x+$w-$d),$y,$d,$d,270,90)
 $path.AddArc(($x+$w-$d),($y+$h-$d),$d,$d,0,90)
 $path.AddArc($x,($y+$h-$d),$d,$d,90,90)
 $path.CloseFigure()
 $g.FillPath((PaintFill $c),$path);$path.Dispose()
}
function Caption($s,$x,$y,$size,$c,$font='Segoe UI Semibold'){
 $f=[Drawing.Font]::new($font,[single]$size,[Drawing.FontStyle]::Regular,[Drawing.GraphicsUnit]::Pixel)
 $g.DrawString($s,$f,(PaintFill $c),[single]$x,[single]$y);$f.Dispose()
}
$titles='Booking overview','Vehicle performance','Booking value','Cancellations & losses','Rider activity','Demand patterns'
$panels=@(
 'Completed rides by month|Request outcomes|Quarterly booking value|Booking value by vehicle',
 'Requests by vehicle|Share of booking value|Completion rate by vehicle|Distance by vehicle',
 'Monthly booking value|Payment mix|Quarterly booking value|Vehicle contribution',
 'Monthly cancellations|Cancellation reasons|Cancellations by vehicle|Lost requests by outcome',
 'Active riders by month|Active riders by quarter|Completed rides by payment|Completed rides by vehicle',
 'Hourly demand|Requests by weekday|Pickup locations|Destinations')
$icons=@('E8A5 E73E E711 E9D2','E73E E8C7 E707 E81E','E8C7 E73E E735 E77B','E8A5 E711 E7BA E9D2','E716 E77B E8FA E902','E8A5 E707 E81E E73E')
$colors='5354D6','008878','CE4E40','235FC6'
$tints='E9E8FF','D8F7ED','FFE5DB','DFEDFF'
foreach($i in 0..5){
 $bmp=[Drawing.Bitmap]::new(2880,1720)
 $g=[Drawing.Graphics]::FromImage($bmp);$g.ScaleTransform(2,2)
 $g.SmoothingMode='AntiAlias';$g.TextRenderingHint='AntiAliasGridFit';$g.InterpolationMode='HighQualityBicubic'
 $g.Clear((Hue 'EEF2F8'))
 Rounded 16 16 282 828 22 FFFFFF
 Rounded 16 16 282 284 22 '12243D'
 $g.FillEllipse((PaintFill '224161'),58,91,193,193)
 $g.FillEllipse((PaintFill '265675'),104,115,144,144)
 $pen=[Drawing.Pen]::new((Hue '58D5C1'),2);$pen.DashStyle='Dash'
 $g.DrawBezier($pen,31,192,118,198,173,63,278,129)
 foreach($p in @(@(31,192),@(278,129))){$g.FillEllipse((PaintFill '65F0CC'),($p[0]-5),($p[1]-5),10,10)}
 Caption 'Ride' 37 28 32 FFFFFF 'Segoe UI Bold'
 Caption 'Scope' 104 28 32 '61EBCB' 'Segoe UI Bold'
 Caption 'RIDES     /     2025' 41 72 13 B6CDDF
 # Original city taxi
 $g.FillEllipse((PaintFill '0F2036'),44,240,224,21)
 Rounded 84 153 141 64 24 '50E3C2'
 Rounded 94 162 121 47 17 '15304D'
 Rounded 145 158 7 44 2 '50E3C2'
 Rounded 125 144 38 10 4 'FFBE55'
 Rounded 47 190 221 48 16 '50E3C2'
 Rounded 51 209 22 9 4 'FF795B'
 Rounded 240 201 24 11 5 'FFFFFF'
 foreach($wheel in 90,220){
  $g.FillEllipse((PaintFill '091932'),($wheel-22),212,44,44)
  $g.FillEllipse((PaintFill 'DBF5FF'),($wheel-10),224,20,20)
 }
 Caption 'Filter trips' 34 311 20 '172A44'
 Caption ([char]0xE71C) 244 317 18 '5354D6' 'Segoe MDL2 Assets'
 foreach($y in 348,531,665){$g.DrawLine([Drawing.Pen]::new((Hue 'E3EAF1'),1),35,$y,279,$y)}
 Caption $titles[$i] 313 17 32 '13243F' 'Segoe UI Bold'
 Caption 'RIDE ANALYTICS      /      DEBJIT DHAL' 1034 33 14 '526780'
 Rounded 1336 22 86 34 16 '152B49'
 Caption ('0'+($i+1)+' / 06') 1350 29 15 FFFFFF
 foreach($j in 0..3){
  $x=316+$j*280
  Rounded $x 78 266 106 17 $tints[$j]
  Rounded ($x+16) 107 46 46 14 $colors[$j]
  Caption ([char][Convert]::ToInt32($icons[$i].Split(' ')[$j],16)) ($x+24) 117 25 FFFFFF 'Segoe MDL2 Assets'
  $xx=316+($j%2)*560;$yy=201+[math]::Floor($j/2)*329
  Rounded $xx $yy 546 314 18 FFFFFF
  Rounded ($xx+19) ($yy+21) 5 20 2 $colors[$j]
  Caption ($panels[$i].Split('|')[$j]) ($xx+32) ($yy+16) 19 '172A44'
 }
 $bmp.Save("$dest/Scene$i.png",[Drawing.Imaging.ImageFormat]::Png)
 $g.Dispose();$bmp.Dispose()
}
