# Declock
Martin Laptev
2026+285

- [Declock](#declock)
- [Annual day aggregate (ada)](#sec-ada)
- [Epochal day aggregate (eda)](#sec-eda)
  - [Julian date equation](#sec-jde)
  - [Julian date equation](#sec-jde)
  - [Julian date equation](#sec-jde)
  - [UNIX time equation](#sec-ute)
- [Hour minute second (hms)](#sec-hms)
  - [Hour of day (hod)](#sec-hod)
  - [Hour of day (hod)](#sec-hod)
  - [Hour of day (hod)](#sec-hod)
- [Universal time offset (uto)](#sec-uto)
- [Second interval difference (sid)](#sec-sid)
  - [Base24](#sec-b24)
  - [Base9](#sec-b9)
  - [Base25 and base6](#sec-b25)
- [Coordinated Universal Time](#sec-utc)
  - [Longitudinal hemisphere zones](#sec-lhz)
- [Day of week (doW)](#sec-dow)
- [Time zone offset (tzo)](#sec-tzo)
- [Daylight saving time](#sec-dst)
- [Solar time offset (sto)](#sec-sto)
- [Cent mil](#sec-dcm)
- [Mean solar time](#sec-mst)
- [Apparent solar time (ast)](#sec-ast)
- [Apparent solar time (ast)](#sec-ast)
  - [Harmonic model coefficients](#sec-hmc)
- [Cambridge and Cambridge](#sec-cac)
- [Light arc whole (law)](#sec-law)
  - [Night arc whole (naw)](#sec-naw)
- [Solar azimuth angle (saa)](#sec-saa)
- [Solar elevation angle (sea)](#sec-sea)
- [Inverse trigonometric functions](#sec-itf)
- [Equinoxes and solstices](#sec-eas)
- [Equinoxes and solstices](#sec-eas)
- [Equinoxes and solstices](#sec-eas)
  - [Latitudinal hemisphere populations](#sec-lhp)
  - [Latitudinal hemisphere populations](#sec-lhp)
  - [Latitudinal hemisphere populations](#sec-lhp)
- [Current elapsed remaining](#sec-cer)
- [Webpage load time](#sec-wlt)
- [Positive interval tod (pit)](#sec-pit)
- [Positive integer doy (pid)](#sec-pid)
- [Year of era (yoe)](#sec-yoe)
- [Time of milliday (tom)](#sec-tom)
- [Simulated watch face](#sec-swf)
- [French decimal time](#sec-fdt)
- [Next](#next)
- [Cite](#cite)
- [Glossary](#glos)

<div class="timenav">

<svg width="829.6875" xmlns="http://www.w3.org/2000/svg" xlink="http://www.w3.org/1999/xlink" class="flowchart decnav-svg" viewbox="0 0 829.6875 94" role="graphics-document document" aria-roledescription="flowchart-v2" height="94">

<style>.decnav-svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;fill:#333;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}.decnav-svg .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}.decnav-svg .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}.decnav-svg .error-icon{fill:#552222;}.decnav-svg .error-text{fill:#552222;stroke:#552222;}.decnav-svg .edge-thickness-normal{stroke-width:1px;}.decnav-svg .edge-thickness-thick{stroke-width:3.5px;}.decnav-svg .edge-pattern-solid{stroke-dasharray:0;}.decnav-svg .edge-thickness-invisible{stroke-width:0;fill:none;}.decnav-svg .edge-pattern-dashed{stroke-dasharray:3;}.decnav-svg .edge-pattern-dotted{stroke-dasharray:2;}.decnav-svg .marker{fill:#333333;stroke:#333333;}.decnav-svg .marker.cross{stroke:#333333;}.decnav-svg svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;}.decnav-svg p{margin:0;}.decnav-svg .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#333;}.decnav-svg .cluster-label text{fill:#333;}.decnav-svg .cluster-label span{color:#333;}.decnav-svg .cluster-label span p{background-color:transparent;}.decnav-svg .label text,.decnav-svg span{fill:#333;color:#333;}.decnav-svg .node rect,.decnav-svg .node circle,.decnav-svg .node ellipse,.decnav-svg .node polygon,.decnav-svg .node path{fill:#ECECFF;stroke:#9370DB;stroke-width:1px;}.decnav-svg .rough-node .label text,.decnav-svg .node .label text,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-anchor:middle;}.decnav-svg .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}.decnav-svg .rough-node .label,.decnav-svg .node .label,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-align:center;}.decnav-svg .node.clickable{cursor:pointer;}.decnav-svg .root .anchor path{fill:#333333!important;stroke-width:0;stroke:#333333;}.decnav-svg .arrowheadPath{fill:#333333;}.decnav-svg .edgePath .path{stroke:#333333;stroke-width:2.0px;}.decnav-svg .flowchart-link{stroke:#333333;fill:none;}.decnav-svg .edgeLabel{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .edgeLabel p{background-color:rgba(232,232,232, 0.8);}.decnav-svg .edgeLabel rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .labelBkg{background-color:rgba(232, 232, 232, 0.5);}.decnav-svg .cluster rect{fill:#ffffde;stroke:#aaaa33;stroke-width:1px;}.decnav-svg .cluster text{fill:#333;}.decnav-svg .cluster span{color:#333;}.decnav-svg div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(80, 100%, 96.2745098039%);border:1px solid #aaaa33;border-radius:2px;pointer-events:none;z-index:100;}.decnav-svg .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#333;}.decnav-svg rect.text{fill:none;stroke-width:0;}.decnav-svg .icon-shape,.decnav-svg .image-shape{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .icon-shape p,.decnav-svg .image-shape p{background-color:rgba(232,232,232, 0.8);padding:2px;}.decnav-svg .icon-shape rect,.decnav-svg .image-shape rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}.decnav-svg .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}.decnav-svg :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style>

<g><marker id="mermaid-1789795887597_flowchart-v2-pointEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-pointStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="4.5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 5 L 10 10 L 10 0 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-circleEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="11" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789795887597_flowchart-v2-circleStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="-1" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789795887597_flowchart-v2-crossEnd" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="12" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-crossStart" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="-1" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path d="M120.922,47L125.089,47C129.255,47,137.589,47,145.255,47C152.922,47,159.922,47,163.422,47L166.922,47" id="L_A_B_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_B_0" data-points="W3sieCI6MTIwLjkyMTg3NSwieSI6NDd9LHsieCI6MTQ1LjkyMTg3NSwieSI6NDd9LHsieCI6MTcwLjkyMTg3NSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M295.703,47L299.87,47C304.036,47,312.37,47,320.036,47C327.703,47,334.703,47,338.203,47L341.703,47" id="L_B_C_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_C_0" data-points="W3sieCI6Mjk1LjcwMzEyNSwieSI6NDd9LHsieCI6MzIwLjcwMzEyNSwieSI6NDd9LHsieCI6MzQ1LjcwMzEyNSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M471.531,47L475.698,47C479.865,47,488.198,47,495.865,47C503.531,47,510.531,47,514.031,47L517.531,47" id="L_C_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_C_D_0" data-points="W3sieCI6NDcxLjUzMTI1LCJ5Ijo0N30seyJ4Ijo0OTYuNTMxMjUsInkiOjQ3fSx7IngiOjUyMS41MzEyNSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M646.609,47L650.776,47C654.943,47,663.276,47,670.943,47C678.609,47,685.609,47,689.109,47L692.609,47" id="L_D_E_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_D_E_0" data-points="W3sieCI6NjQ2LjYwOTM3NSwieSI6NDd9LHsieCI6NjcxLjYwOTM3NSwieSI6NDd9LHsieCI6Njk2LjYwOTM3NSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path></g><g class="edgeLabels"><g class="edgeLabel"><g class="label" data-id="L_A_B_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_B_C_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_C_D_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_D_E_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g></g><g class="nodes"><a href="/dec" class="decnav-link no-external"><g class="node default" id="flowchart-A-0" transform="translate(64.4609375, 47)"><rect class="basic label-container" style="" x="-56.4609375" y="-39" width="112.921875" height="78"></rect><g class="label" style="" transform="translate(-26.4609375, -24)"><rect></rect><foreignobject width="52.921875" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

Dec
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/date" class="decnav-link no-external"><g class="node default" id="flowchart-B-1" transform="translate(233.3125, 47)"><rect class="basic label-container" style="" x="-62.390625" y="-39" width="124.78125" height="78"></rect><g class="label" style="" transform="translate(-32.390625, -24)"><rect></rect><foreignobject width="64.78125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

date
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/time" class="decnav-link no-external"><g class="node default" id="flowchart-C-2" transform="translate(408.6171875, 47)"><rect class="basic label-container" style="" x="-62.9140625" y="-39" width="125.828125" height="78"></rect><g class="label" style="" transform="translate(-32.9140625, -24)"><rect></rect><foreignobject width="65.828125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

time
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/snap" class="decnav-link no-external"><g class="node default" id="flowchart-D-3" transform="translate(584.0703125, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

snap
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/span" class="decnav-link no-external"><g class="node default" id="flowchart-E-4" transform="translate(759.1484375, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

span
</p>

</span>

</div>

</foreignobject></g></g></a></g></g></g>
</svg>

</div>

# Declock

My website provides many examples of the [Quarto](https://quarto.org)
publishing and the [Dec](../../dec)
(<a href="#dec" id="decmeasurementsystem" class="tool"
data-bs-toggle="tooltip" data-bs-title="Dec measurement system">Đ</a>)
measurement systems in action. I leverage Quarto support for the
[Observable](https://observablehq.com/) data analysis and visualization
system to create animated and interactive graphics like the
[bar📊charts](https://en.wikipedia.org/wiki/Bar_chart) clocks🕓,
[solar☀️terminator](https://en.wikipedia.org/wiki/Terminator_%28solar%29#:~:text=a%20moving%20line%20that%20divides%20the%20daylit%20side%20and%20the%20dark%20night%20side%20of%20a%20planetary%20body)
map🗺, [Earth🌍orbit](https://en.wikipedia.org/wiki/Earth%27s_orbit)
diagram, and
[daylight](https://en.wikipedia.org/wiki/Daylight#:~:text=the%20combination%20of%20all%20direct%20and%20indirect%20sunlight%20during%20the%20daytime)
[area
chart](https://en.wikipedia.org/wiki/Area_chart#:~:text=The%20area%20between%20axis%20and%20line%20are%20commonly%20emphasized%20with%20colors)
below.

This article focuses on the Dec clock (Declock)
[metric](https://en.wikipedia.org/wiki/Metric_time#:~:text=the%20measure%20of%20time%20intervals%20using%20the%20metric%20system)
[decimal](https://en.wikipedia.org/wiki/Decimal_time#:~:text=the%20representation%20of%20the%20time%20of%20day%20using%20units%20which%20are%20decimally%20related)
[time
standard](https://en.wikipedia.org/wiki/Time_standard#:~:text=a%20specification%20for%20measuring%20time),
but also builds on the Dec
[calendar](https://en.wikipedia.org/wiki/Calendar#:~:text=a%20system%20of%20organizing%20days)
(Decalendar) described in [the previous article](../../dec/date) in my
series on the Dec measurement system. While Decalendar counts whole days
and groups them into years and
[multiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=the%20product%20of%20any%20quantity%20and%20an%20integer)
of days, Declock measures [fractional
days](https://en.wikipedia.org/wiki/Decimal_time#Fractional_days:~:text=a%20decimal%20fraction%20of%20a%20day)
and
[submultiples](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#:~:text=of%20%22a%20being-,a%20unit%20fraction,-of%20b%22%20%28a)
of days.

<div id="onlymargin" class="column-margin clocks posneg">

${posclock}${negclock}

</div>

Unlike Decalendar, Declock often uses [metric
prefixes](https://en.wikipedia.org/wiki/Metric_prefix#:~:text=a%20unit%20prefix%20that%20precedes%20a%20basic%20unit%20of%20measure%20to%20indicate%20a%20multiple%20or%20submultiple%20of%20the%20unit)
like
[centi](https://en.wikipedia.org/wiki/Centi-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20hundredth)
or
[milli](https://en.wikipedia.org/wiki/Milli-#:~:text=a%20unit%20prefix%20in%20the%20metric%20system%20denoting%20a%20factor%20of%20one%20thousandth).
The two bar chart clocks each show <a
href="https://en.wikipedia.org/wiki/Decimal_time#:~:text=dividing%20the%20day%20into%2010%20decidays"
class="tool" data-bs-toggle="tooltip"
data-bs-title="tenths of a day">10<sup>-1</sup> days</a> at the top, <a
href="https://en.wikipedia.org/wiki/Unit_of_time#:~:text=1.44%20minutes%2C%20or%2086.4%20seconds"
class="tool" data-bs-toggle="tooltip"
data-bs-title="thousandths of a day">millidays</a> in the middle, and <a
href="https://en.wikipedia.org/wiki/Decimal_time#:~:text=which%20would%20be-,1/100%2C000%20day,-%2C%20or%20864%20milliseconds"
class="tool" data-bs-toggle="tooltip"
data-bs-title="hundred thousandths of a day">beats</a> at the bottom.
Together, they display the time since the start, ${decPosHsl()}, and
until the end, ${decNegHsl()}, of the day in Zone ${decZoneHsl}, the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> [time
zone](https://en.wikipedia.org/wiki/Time_zone#:~:text=an%20area%20which%20observes%20a%20uniform%20standard%20time)
chosen by the red⭕️circle on the map.

To rotate the globe🌐in the Earth🌏orbit diagram, drag the red circle
horizontally↔️or slide the red🔴dot on the daylight area chart
vertically↕. The red circle’s vertical position determines the yearly
daylight pattern visualized by the area chart. Shift the vertical
red<font color=red>—</font>line on the area chart horizontally to move
the globe along the ellipse of the Earth🌎orbit.

# Bar chart clocks

``` {ojs}
//| echo: false
// https://observablehq.com/@fheyen/barchart-clock
barChart = {
  const W = 800;
  const H = 88;
  const barX = 1;
  const firstBarY = 1;
  const svg = d3
    .create("svg")
    .attr("width", W)
    .attr("viewBox", [0, 0, W / 1.14, H]);
  const xRange = [0, W - 100];
  const scaleDD = d3.scaleLinear()
    .domain([0, 10])
    .range(xRange);
  const scaleMandB = d3.scaleLinear()
    .domain([0, 100])
    .range(xRange);
  // Background bars to show where 100% lies
  svg.selectAll('.background')
    .data([
      'dd', "mils", 'beats'])
    .enter()
    .append('rect')
    .attr('class', 'background timeBar')
    .attr('width', W-100)
    .attr('y', (d,i)=>i*30+firstBarY)
  // Beats
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY+60)
    .attr('width', d => scaleMandB(Number(barBeats)))
  svg
    .append('rect')
    .attr('class', 'timeBarFull')
    .attr('y', firstBarY+60)
    .style('fill', barFill(Number(barBeats), 100))
    .attr('width', d => scaleMandB(barBeats))
  // Cents/Mils
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY)
    .attr('width', d => scaleDD(Number(barDD)+Number(barMils)/100+Number(barBeats)/10000))
  svg
    .append('rect')
    .attr('class', 'timeBarFull')
    .attr('y', firstBarY)
    .style('fill', barFill(Number(barDD), 10))
    .attr('width', d => scaleDD(barDD))
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY+30)
    .attr('width', d => scaleMandB(Number(barMils)+Number(barBeats)/100))
  svg
    .append('rect')
    .attr('class', 'timeBarFull')
    .attr('y', firstBarY+30)
    .style('fill', barFill(Number(barMils), 100))
    .attr('width', d => scaleMandB(barMils))
  // Cent ticks
  svg.selectAll('.tickC')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+30)
    .attr('height', d=>d%2===0? 8:5)
  svg.selectAll('.tickB1')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickB1')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', d=>d%2===0? firstBarY+77:firstBarY+80)
    .attr('height', d=>d%2===0? 8:5)
  svg.selectAll('.tickC1')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC1')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', d=>d%2===0? firstBarY+47:firstBarY+50)
    .attr('height', d=>d%2===0? 8:5)
  // Mil ticks
  svg.selectAll('.tickM')
    .data(d3.range(width > 500 ? 1 : 1, 10))
    .enter()
    .append('rect')
    .attr('class', 'tickM')
    .attr('x', d=>scaleDD(d)+barX)
    .attr('y', firstBarY+20)
    .attr('height', 6)
  svg.selectAll('.tickLabel1')
    .data(d3.range(width > 500 ? 1 : 1, 10))
    .enter()
    .append('text')
    .attr('class', 'tickLabel1')
    .attr('x', d=>scaleDD(d)+barX+.5)
    .attr('y', firstBarY+18)
    //.style("font-size", `{W < 550 ? 12 : W < 650 ? 14 : W < 750 ? 16 : W < 850 ? 18 : 20}px`)
    .text(d=>d)
  // Cent ticks
  svg.selectAll('.tickC2')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC2')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+10)
    .attr('height', d=>d%2===0? 9:6)
  // Beat ticks
  svg.selectAll('.tickB')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickB')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+60)
    .attr('height', d=>d%2===0? 9:6)
  // Labels
  svg.selectAll('.timeLabel')
    .data([`+${barDD}`, `${barMils}`, `${barBeats}`])
    .enter()
    .append('text')
    .attr('class', 'timeLabel')
    .attr('x', barX+2)
    .attr('y', (d,i)=>i*30+firstBarY+20)
    .style("font-size", `${W < 300 ? 14 : W < 400 ? 16 : W < 500 ? 18 : W < 600 ? 20 : 22}px`)
    .text(d=>d);
  svg.attr("id", "topbar");
  svg.attr('class', 'barclock')
  return svg.node();
}
barChart1 = {
  const W = 800;
  const H = 88;
  const barX = 1;
  const firstBarY = 1;
  const svg = d3
    .create("svg")
    .attr("width", W)
    .attr("viewBox", [0, 0, W / 1.14, H]);
  const xRange = [0, W - 100];
  const scaleDD = d3.scaleLinear()
    .domain([0, 10])
    .range(xRange);
  const scaleMandB = d3.scaleLinear()
    .domain([0, 100])
    .range(xRange);
  // const scaleDek = d3.scaleLinear()
  //  .domain([0, 37])
  //  .range(xRange);
  // Background bars to show where 100% lies
  svg.selectAll('.background')
    .data([
      // 'dek', 'dotd',
      'dd', "mils", 'beats'])
    .enter()
    .append('rect')
    .attr('class', 'background timeBar')
    .attr('width', W-100)
    .attr('y', (d,i)=>i*30+firstBarY)
  // Beats
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY+60)
    .attr('width', d => scaleMandB(Number(barBeatsN)))
  svg
    .append('rect')
    .attr('class', 'timeBarFullN')
    .attr('y', firstBarY+60)
    .style('fill', barFill(-Number(barBeatsN), 100))
    .attr('width', d => scaleMandB(barBeatsN))
  // Cents/Mils
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY)
    .attr('width', d => scaleDD(Number(barDDN)+Number(barMilsN)/100+Number(barBeatsN)/10000))
  svg
    .append('rect')
    .attr('class', 'timeBarFullN')
    .attr('y', firstBarY)
    .style('fill', barFill(-Number(barDDN), 10))
    .attr('width', d => scaleDD(barDDN))
  svg
    .append('rect')
    .attr('class', 'timeBar')
    .attr('y', firstBarY+30)
    .attr('width', d => scaleMandB(Number(barMilsN)+Number(barBeatsN)/100))
  svg
    .append('rect')
    .attr('class', 'timeBarFullN')
    .attr('y', firstBarY+30)
    .style('fill', barFill(-Number(barMilsN), 100))
    .attr('width', d => scaleMandB(barMilsN))
  // Cent ticks
  svg.selectAll('.tickC')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+30)
    .attr('height', d=>d%2===0? 8:5)
  svg.selectAll('.tickB1')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickB1')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', d=>d%2===0? firstBarY+77:firstBarY+80)
    .attr('height', d=>d%2===0? 8:5)
  svg.selectAll('.tickC1')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC1')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', d=>d%2===0? firstBarY+47:firstBarY+50)
    .attr('height', d=>d%2===0? 8:5)
  // Mil ticks
  svg.selectAll('.tickM')
    .data(d3.range(width > 500 ? 1 : 1, 10))
    .enter()
    .append('rect')
    .attr('class', 'tickM')
    .attr('x', d=>scaleDD(d)+barX)
    .attr('y', firstBarY+20)
    .attr('height', 6)
  svg.selectAll('.tickLabel1')
    .data(d3.range(width > 500 ? 1 : 1, 10))
    .enter()
    .append('text')
    .attr('class', 'tickLabel1')
    .attr('x', d=>scaleDD(d)+barX+.5)
    .attr('y', firstBarY+18)
    //.style("font-size", `{W < 350 ? 12 : W < 450 ? 14 : W < 550 ? 16 : W < 650 ? 18 : 20}px`)
    .text(d=>d)
  // Cent ticks
  svg.selectAll('.tickC2')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickC2')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+10)
    .attr('height', d=>d%2===0? 9:6)
  // Beat ticks
  svg.selectAll('.tickB')
    .data(d3.range(width > 500 ? 10 : 10, 100))
    .enter()
    .append('rect')
    .attr('class', 'tickB')
    .attr('x', d=>scaleDD(d/10)+barX)
    .attr('y', firstBarY+60)
    .attr('height', d=>d%2===0? 9:6)
  // Labels
  svg.selectAll('.timeLabel')
    .data([`-${barDDN}`, `${barMilsN}`, `${barBeatsN}`])
    .enter()
    .append('text')
    .attr('class', 'timeLabel')
    .attr('x', barX+2)
    .attr('y', (d,i)=>i*30+firstBarY+20)
    .style("font-size", `${W < 300 ? 14 : W < 400 ? 16 : W < 500 ? 18 : W < 600 ? 20 : 22}px`)
    .text(d=>d);
  svg.attr("id", "btmbar");
  svg.attr('class', 'barclock')
  return svg.node();
}
```

# Longitude latitude map

<div class="marginInputs">

``` {ojs}
//| echo: false
//| label: yawinput
//| column: margin
viewof yaw = Inputs.range([0, 1000], {label: "Yaw", value: 500, step: 1})
```

``` {ojs}
//| echo: false
//| label: pitchinput
//| column: margin
viewof pitch = Inputs.range([-500, 500], {label: "Pitch", value: 0, step: 1})
```

``` {ojs}
//| echo: false
//| label: rollinput
//| column: margin
viewof roll = Inputs.range([-500, 500], {label: "Roll", value: 0, step: 1})
```

``` {ojs}
//| echo: false
//| label: sizeinput
//| column: margin
viewof mapsize = Inputs.range([0, 100], {label: "Size", value: 100, step: 1})
```

``` {ojs}
//| echo: false
//| label: projselect
//| column: margin
viewof select = Inputs.select(
  projections, {format: x => x.name, value: projections.find(t => t.name === "Equirectangular (plate carrée)")})
```

</div>

``` {ojs}
//| echo: false
//| label: toggles
viewof bordertoggle = labelToggle(Inputs.toggle, "Border", false, "bordertoggle")
viewof gridtoggle = labelToggle(Inputs.toggle, "Grid", false, "gridtoggle")
viewof utctoggle = labelToggle(Inputs.toggle, "UTC", false, "utctoggle")
viewof suntoggle = labelToggle(Inputs.toggle, "Sun", false, "suntoggle")
rstbtn.node();
```

``` {ojs}
//| echo: false
//| label: maptable
table = createTable([
  { Milliwěi: 500, Millijīng: 0 },
], { headerEditable: false, appendRows: false })
//   {Point: 0, Milliwěi: `${Math.floor(long2turn(Place_A[0], 3))}`, Millijīng: `${Math.floor(lati2turn(Place_A[1], 3))}`, Milliwindrose: `${Math.floor(lati2turn(coor2bear(Place_A, Place_B)))}`},
//   {Point: 1, Milliwěi: `${Math.floor(long2turn(Place_B[0], 3))}`, Millijīng: `${Math.floor(lati2turn(Place_B[1], 3))}`, Milliwindrose: `${Math.floor(lati2turn(coor2bear(Place_B, Place_A)))}`},
// ], {headerEditable: false, appendRows: false})
```

<div class="column-screen">

``` {ojs}
//| echo: false
//| label: distmap
viewof location = worldMapCoordinates([[turn2long(table.rows[1].cells[0].childNodes[0].innerText), turn2lati(table.rows[1].cells[1].childNodes[0].innerText)], projection], [width, height * mapsize / 100])
```

</div>

<div id="onlymargin" class="column-margin clocks sundot">

${sunclock}${dotclock}

</div>

# Daylight area chart

<div class="column-page-left">

``` {ojs}
//| echo: false
// https://observablehq.com/@dbridges/visualizing-seasonal-daylight
app = {
  const svg = d3.select(DOM.svg(majwid, majwid / 1000 * (width < 300 ? 286 : width < 310 ? 292 : width < 320 ? 298 : width < 330 ? 304 : width < 340 ? 310 : width < 350 ? 316 : width < 360 ? 322 : width < 370 ? 328 : width < 380 ? 334 : width < 390 ? 340 : width < 400 ? 346 : width < 410 ? 362 : width < 420 ? 374 : width < 430 ? 382 : width < 440 ? 386 : width < 450 ? 390 : width < 460 ? 394 : width < 470 ? 398 : width < 480 ? 402 : width < 490 ? 406 : width < 500 ? 418 : width < 510 ? 422 : width < 520 ? 426 : width < 530 ? 430 : width < 540 ? 434 : width < 550 ? 438 : width < 560 ? 442 : width < 570 ? 446 : width < 580 ? 456 : width < 590 ? 460 : width < 600 ? 470 : width < 610 ? 480 : width < 650 ? 490 : width < 700 ? 490 : width < 734 ? 490 : width < 768 ? 490 : width < 769 ? 320 : width < 800 ? 340 : width < 900 ? 350 : width < 1000 ? 360 : width < 1050 ? 420 : width < 1100 ? 415 : width < 1150 ? 413 : width < 1200 ? 410 : width < 1300 ? 380 : width < 1400 ? 360 : width < 1450 ? 340 : width < 1500 ? 320 : width < 1550 ? 300 : width < 1575 ? 290 : width < 1600 ? 280 : width < 1650 ? 270 : width < 1700 ? 260 : width < 1750 ? 258 : width < 1800 ? 254 : width < 1850 ? 250 : width < 1800 ? 248 : width < 1900 ? 246 : width < 1950 ? 244 : width < 2000 ? 242 : width < 2050 ? 240 : width < 2100 ? 230 : width < 2150 ? 225 : width < 2200 ? 220 : width < 2250 ? 215 : width < 2300 ? 210 : width < 2350 ? 205 : width < 2400 ? 200 : width < 2450 ? 195 : width < 2500 ? 189 : width < 2550 ? 190 : width < 2600 ? 186 : width < 2650 ? 184 : width < 2700 ? 182 : width < 2750 ? 180 : width < 2800 ? 178 : width < 2850 ? 174 : width < 2900 ? 170 : width < 3000 ? 166 : width < 3100 ? 162 : width < 3200 ? 156 : width < 3300 ? 152 : width < 3400 ? 146 : width < 3500 ? 140 : width < 3600 ? 134 : width < 3700 ? 130 : width < 3800 ? 126 : width < 3800 ? 122 : width < 3900 ? 118 : width < 4000 ? 114 : width < 4100 ? 110 : width < 4200 ? 106 : width < 4300 ? 104 : width < 4400 ? 102 : width < 4500 ? 100 : width < 4600 ? 98 : width < 4700 ? 96 : width < 4800 ? 94 : width < 4800 ? 92 : width < 4900 ? 90 : width < 5100 ? 88 : width < 5200 ? 86 : width < 5300 ? 84 : width < 5450 ? 82 : 84)));
  svg.style("user-select", "none").style("-webkit-user-select", "none").attr("id", "daylightapp");
  const margin = {top: 0, left: 16, right: 16, bottom: 0, inner: 32};
  const contentWidth = majwid - margin.left - margin.right - margin.inner;
  const columnWidth = contentWidth / 2;
  let selection = {
    date: this.value != null ? this.value.date : new Date(2022, new Date().getMonth(), new Date().getDate(), new Date().getHours()),
    hour: this.value != null ? this.value.hour : new Date(2022, new Date().getMonth(), new Date().getDate(), new Date().getHours()).getHours()
  }
  const renderPlot = () => {
    svg.selectAll("#plot *").remove();
    svg.select("#plot").call(daylightPlot, {
    vizwidth: columnWidth / (width < 300 ? 1.07 : width < 325 ? 1.08 : width < 350 ? 1.09 : width < 400 ? 1.1 : width < 450 ? 1.09 : width < 500 ? 1.08 : width < 540 ? 1.07 : width < 550 ? 1.06 : width < 560 ? 1.05 : width < 580 ? 1.04 : width < 590 ? 1.03 : width < 600 ? 1.02 : width < 610 ? 1.01 : width < 625 ? 1 : width < 650 ? 1 : width < 675 ? 1 : width < 700 ? 1 : width < 725 ? 1 : width < 750 ? 1 : width < 768 ? 1 : width < 769 ? 1 : width < 800 ? .96 : width < 825 ? .96 : width < 850 ? .94 : width < 875 ? .96 : width < 900 ? .98 : width < 925 ? 1 : width < 950 ? 1.02 : width < 975 ? 1.04 : width < 1000 ? 1.06 : width < 1025 ? .95 : width < 1050 ? .95 : width < 1100 ? .975 : width < 1150 ? 1 : width < 1200 ? 1.05 : width < 1225 ? 1.1 : width < 1250 ? 1.15 : width < 1275 ? 1.2 : width < 1300 ? 1.25 : width < 1350 ? 1.3 : width < 1400 ? 1.35 : width < 1450 ? 1.4 : width < 1500 ? 1.45 : width < 1600 ? 1.5 : width < 1650 ? 1.55 : width < 1700 ? 1.5 : width < 1800 ? 1.5 : width < 1900 ? 1.45 : width < 2000 ? 1.45 : width < 2200 ? 1.45 : width < 2400 ? 1.45 : width < 2600 ? 1.45 : width < 2800 ? 1.45 : width < 3000 ? 1.45 : width < 3200 ? 1.45 : width < 3400 ? 1.45 : width < 3600 ? 1.5 : width < 3800 ? 1.55 : width < 4000 ? 1.6 : width < 4700 ? 1.6 : width < 4800 ? 1.6 : width < 4900 ? 1.6 : width < 5000 ? 1.6 : width < 5600 ? 1.6 : 1.6),
    height: majwid * (width < 300 ? 1.12 : width < 340 ? 1.11 : width < 350 ? 1.1 : width < 360 ? 1.09 : width < 370 ? 1.08 : width < 380 ? 1.07 : width < 390 ? 1.06 : width < 400 ? 1.05 : width < 425 ? 1.04 : width < 450 ? 1.03 : width < 475 ? 1.02 : width < 500 ? 1.01 : width < 550 ? 1 : width < 600 ? 1 : width < 650 ? 1 : width < 700 ? 1 : width < 750 ? 1 : width < 769 ? 1 : width < 800 ? .93 : width < 850 ? .91 : width < 900 ? .92 : width < 950 ? .9 : width < 1000 ? .9 : width < 1050 ? .9 : width < 1100 ? .9 : width < 1200 ? 0.91 : width < 1300 ? 0.92 : width < 1400 ? .93 : width < 1500 ? .95 : width < 1600 ? .97 : width < 1700 ? .98 : width < 1800 ? .99 : width < 4800 ? 1 : width < 5600 ? 1 : 1),
      year: 2022,
      latitude: location[1],
      defaultDate: selection.date,
      defaultHour: selection.hour
    })
  }
  const renderSolarSystem = () => {
    svg.selectAll("#solar-system *").remove();
    svg.selectAll("#solar-system").call(solarSystem,
                                        majwid * (width < 350 ? .922 : width < 350 ? .92 : width < 450 ? .89 : width < 532 ? .89 : width < 769 ? .94 : width < 1000 ? .9 : width < 1100 ? .91 : width < 1200 ? .92 : width < 1300 ? .92 : width < 1400 ? .92 : width < 1500 ? .93 : width < 1600 ? .94 : .96),
                                        location,
                                        selection.date,
                                        selection.hour,
                                        darkmode);
  }
  // const renderGlobe = () => {
  //   svg.selectAll("#globe *").remove();
  //   svg.selectAll("#globe").call(globe, { vizwidth: columnWidth / 1.28, location, ...selection });
  // }
  const setSelection = (newSelection, forceRender = false) => {
    const prev = {...selection};
    selection = newSelection;
    svg.node().value = selection;
    this.value = selection;
    set(viewof selectedDate, selection.date);
    set(viewof selectedHour, selection.hour);
    if (forceRender) {
      renderPlot();
      renderSolarSystem();
  //    renderGlobe();
    } else if (prev.hour !== selection.hour || prev.date !== selection.date) {
      renderSolarSystem();
  //    renderGlobe();
}
  }
  const plot = svg.append("g")
    .attr("id", "plot")
    .attr("transform", `translate(
    ${margin.left + (width < 275 ? -16 : width < 300 ? -14 : width < 325 ? -12 : width < 350 ? -9 : width < 375 ? -8 : width < 400 ? -4 : width < 425 ? 2 : width < 450 ? 4 : width < 475 ? 6 : width < 500 ? 11 : width < 550 ? 16 : width < 600 ? 18 : width < 650 ? 20 : width < 700 ? 20 : width < 769 ? 21 : width < 800 ? 63 : width < 900 ? 83 : width < 1000 ? 100 : width < 1100 ? 140 : width < 1200 ? 135 : width < 1300 ? 130 : width < 1400 ? 124 : width < 1500 ? 112 : width < 1600 ? 90 : width < 1700 ? 80 : width < 1800 ? 30 : width < 1900 ? 20 : width < 2000 ? 10 : width < 2100 ? 5 : 0)},
    ${width < 300 ? -90 : width < 325 ? -90 : width < 350 ? -90 : width < 375 ? -90 : width < 400 ? -90 : width < 425 ? -90 : width < 450 ? -90 : width < 500 ? -91 : width < 550 ? -92 : width < 600 ? -92 : width < 650 ? -91 : width < 675 ? -91 : width < 700 ? -91 : width < 750 ? -91 : width < 760 ? -91 : width < 768 ? -91 : width < 769 ? -170 : width < 780 ? -170 : width < 790 ? -170 : width < 800 ? -174 : width < 825 ? -178 : width < 850 ? -184 : width < 900 ? -186 : width < 950 ? -186 : width < 975 ? -186 : width < 992 ? -186 : width < 1000 ? -180 : width < 1025 ? -190 : width < 1050 ? -192 : width < 1075 ? -196 : width < 1100 ? -200 : width < 1150 ? -200 : width < 1200 ? -200 : width < 1250 ? -190 : width < 1300 ? -190 : width < 1320 ? -180 : width < 1340 ? -180 : width < 1360 ? -180 : width < 1380 ? -185 : width < 1400 ? -185 : width < 1420 ? -185 : width < 1450 ? -200 : width < 1480 ? -205 : width < 1500 ? -210 : width < 1520 ? -210 : width < 1540 ? -220 : width < 1560 ? -224 : width < 1580 ? -228 : width < 1600 ? -235 : width < 1620 ? -235 : width < 1640 ? -235 : width < 1660 ? -245 : width < 1680 ? -250 : width < 1700 ? -255 : width < 1720 ? -265 : width < 1740 ? -270 : width < 1760 ? -280 : width < 1780 ? -285 : width < 1800 ? -290 : width < 1820 ? -295 : width < 1840 ? -305 : width < 1860 ? -310 : width < 1880 ? -315 : width < 1900 ? -320 : width < 1925 ? -330 : width < 1950 ? -335 : width < 1975 ? -340 : width < 2000 ? -350 : width < 2025 ? -360 : width < 2050 ? -365 : width < 2075 ? -370 : width < 2100 ? -380 : width < 2125 ? -380 : width < 2150 ? -385 : width < 2175 ? -395 : width < 2200 ? -410 : width < 2225 ? -400 : width < 2250 ? -415 : width < 2275 ? -420 : width < 2300 ? -430 : width < 2325 ? -430 : width < 2350 ? -440 : width < 2375 ? -450 : width < 2400 ? -460 : width < 2425 ? -450 : width < 2450 ? -465 : width < 2475 ? -470 : width < 2500 ? -482 : width < 2525 ? -485 : width < 2550 ? -500 : width < 2575 ? -510 : width < 2600 ? -520 : width < 2625 ? -520 : width < 2650 ? -530 : width < 2675 ? -545 : width < 2700 ? -555 : width < 2725 ? -555 : width < 2750 ? -565 : width < 2775 ? -575 : width < 2800 ? -585 : width < 2825 ? -590 : width < 2850 ? -595 : width < 2875 ? -600 : width < 2900 ? -610 : width < 2925 ? -610 : width < 2950 ? -620 : width < 2975 ? -630 : width < 3000 ? -645 : width < 3025 ? -640 : width < 3050 ? -660 : width < 3075 ? -670 : width < 3100 ? -680 : width < 3125 ? -670 : width < 3150 ? -685 : width < 3175 ? -695 : width < 3200 ? -705 : width < 3225 ? -705 : width < 3250 ? -720 : width < 3275 ? -730 : width < 3300 ? -740 : width < 3325 ? -730 : width < 3350 ? -740 : width < 3375 ? -750 : width < 3400 ? -760 : width < 3425 ? -750 : width < 3450 ? -760 : width < 3475 ? -770 : width < 3500 ? -780 : width < 3525 ? -770 : width < 3550 ? -780 : width < 3575 ? -790 : width < 3600 ? -800 : width < 3625 ? -800 : width < 3650 ? -810 : width < 3675 ? -815 : width < 3700 ? -825 : width < 3725 ? -825 : width < 3750 ? -840 : width < 3775 ? -850 : width < 3800 ? -860 : width < 3825 ? -830 : width < 3850 ? -840 : width < 3875 ? -850 : width < 3900 ? -855 : width < 3925 ? -850 : width < 3950 ? -860 : width < 3975 ? -870 : width < 4000 ? -875 : width < 4025 ? -865 : width < 4050 ? -875 : width < 4075 ? -890 : width < 4100 ? -900 : width < 4125 ? -880 : width < 4150 ? -890 : width < 4175 ? -895 : width < 4200 ? -905 : width < 4225 ? -910 : width < 4250 ? -920 : width < 4275 ? -930 : width < 4300 ? -940 : width < 4325 ? -950 : width < 4350 ? -960 : width < 4400 ? -970 : width < 4425 ? -975 : width < 4450 ? -980 : width < 4475 ? -985 : width < 4500 ? -990 : width < 4525 ? -1000 : width < 4550 ? -1005 : width < 4575 ? -1020 : width < 4600 ? -1030 : width < 4650 ? -1030 : width < 4700 ? -1055 : width < 4750 ? -1060 : width < 4800 ? -1080 : width < 4850 ? -1070 : width < 4900 ? -1085 : width < 4950 ? -1095 : width < 5000 ? -1115 : width < 5025 ? -1130 : width < 5050 ? -1140 : width < 5075 ? -1150 : width < 5100 ? -1160 : width < 5125 ? -1155 : width < 5150 ? -1160 : width < 5200 ? -1180 : width < 5225 ? -1175 : width < 5250 ? -1185 : width < 5275 ? -1195 : width < 5300 ? -1210 : width < 5325 ? -1205 : width < 5350 ? -1210 : width < 5375 ? -1220 : width < 5400 ? -1235 : width < 5420 ? -1245 : width < 5440 ? -1255 : width < 5450 ? -1265 : width < 5460 ? -1280 : width < 5480 ? -1295 : width < 5500 ? -1310 : width < 5525 ? -1315 : width < 5550 ? -1325 : width < 5575 ? -1335 : width < 5600 ? -1345 : width < 5625 ? -1360 : width < 5650 ? -1370 : width < 5675 ? -1380 : width < 5700 ? -1390 : width < 5720 ? -1400 : width < 5740 ? -1410 : width < 5760 ? -1415 : width < 5780 ? -1430 : width < 5800 ? -1440 : width < 5825 ? -1460 : width < 5850 ? -1470 : width < 5875 ? -1480 : -1495})`);
  svg.append("g")
    .attr("id", "solar-system")
    .attr("transform", `translate(
    ${margin.left + (width < 300 ? -1 : width < 350 ? 0 : width < 400 ? 3 : width < 425 ? 4 : width < 450 ? 5 : width < 475 ? 6 : width < 500 ? 7 : width < 516 ? 8 : width < 532 ? 9 : width < 600 ? -3 : width < 650 ? -2 : width < 700 ? -1 : width < 750 ? 0 : width < 769 ? 0 : width < 800 ? 30 : width < 900 ? 32 : width < 1000 ? 36 : width < 1100 ? 80 : width < 1200 ? 74 : width < 1225 ? 74 : width < 1250 ? 72 : width < 1275 ? 68 : width < 1300 ? 66 : width < 1400 ? 58 : width < 1450 ? 40 : width < 1500 ? 45 : width < 1600 ? 25 : width < 1700 ? 0 : width < 1750 ? -54 : width < 1800 ? -52 : width < 1900 ? -60 : width < 2000 ? -70 : width < 2100 ? -75 : width < 2200 ? -80 : width < 2300 ? -84 : width < 2400 ? -88 : width < 2500 ? -98 : width < 2600 ? -108 : width < 2700 ? -118 : width < 2800 ? -120 : width < 2900 ? -122 : width < 3000 ? -124 : width < 3100 ? -126 : width < 3200 ? -128 : width < 3300 ? -130 : width < 3400 ? -132 : width < 3500 ? -134 : width < 3600 ? -136 : width < 3700 ? -138 : width < 3800 ? -140 : width < 3900 ? -142 : width < 4000 ? -144 : width < 4100 ? -146 : width < 4200 ? -148 : width < 4300 ? -150 : width < 4400 ? -155 : width < 4500 ? -160 : width < 4600 ? -165 : width < 4700 ? -170 : width < 4800 ? -175 : width < 4900 ? -180 : width < 5000 ? -185 : width < 5200 ? -190 : width < 5400 ? -190 : width < 5600 ? -190 : width < 5800 ? -190 : -200)},
    ${width < 280 ? 66 : width < 290 ? 70 : width < 300 ? 74 : width < 310 ? 80 : width < 320 ? 86 : width < 330 ? 92 : width < 340 ? 98 : width < 350 ? 104 : width < 360 ? 110 : width < 370 ? 114 : width < 380 ? 118 : width < 390 ? 122 : width < 400 ? 126 : width < 410 ? 134 : width < 420 ? 142 : width < 425 ? 146 : width < 430 ? 150 : width < 440 ? 158 : width < 450 ? 162 : width < 460 ? 164 : width < 470 ? 170 : width < 480 ? 176 : width < 490 ? 180 : width < 500 ? 192 : width < 510 ? 200 : width < 520 ? 206 : width < 530 ? 212 : width < 540 ? 218 : width < 550 ? 224 : width < 560 ? 230 : width < 570 ? 236 : width < 580 ? 240 : width < 590 ? 250 : width < 600 ? 260 : width < 610 ? 265 : width < 620 ? 270 : width < 630 ? 275 : width < 640 ? 280 : width < 650 ? 290 : width < 660 ? 295 : width < 670 ? 300 : width < 680 ? 305 : width < 690 ? 310 : width < 700 ? 315 : width < 710 ? 320 : width < 720 ? 325 : width < 730 ? 330 : width < 740 ? 335 : width < 760 ? 340 : width < 768 ? 350 : width < 769 ? 270 : width < 770 ? 290 : width < 780 ? 290 : width < 800 ? 290 : width < 825 ? 310 : width < 850 ? 325 : width < 875 ? 335 : width < 900 ? 340 : width < 950 ? 360 : width < 975 ? 370 : width < 1000 ? 380 : width < 1050 ? 450 : width < 1100 ? 470 : width < 1150 ? 485 : width < 1200 ? 490 : width < 1250 ? 470 : width < 1300 ? 480 : width < 1350 ? 475 : width < 1400 ? 480 : width < 1440 ? 470 : width < 1450 ? 470 : width < 1480 ? 470 : width < 1500 ? 470 : width < 1520 ? 470 : width < 1540 ? 475 : width < 1550 ? 470 : width < 1560 ? 465 : width < 1600 ? 460 : width < 1620 ? 450 : width < 1640 ? 460 : width < 1660 ? 460 : width < 1680 ? 460 : width < 1700 ? 470 : width < 1720 ? 480 : width < 1780 ? 490 : width < 1800 ? 500 : width < 1820 ? 520 : width < 1880 ? 530 : width < 1920 ? 550 : width < 1970 ? 560 : width < 2000 ? 570 : width < 2100 ? 580 : width < 2200 ? 590 : width < 2300 ? 600 : width < 2400 ? 610 : width < 2500 ? 635 : width < 2600 ? 670 : width < 2700 ? 690 : width < 2800 ? 710 : width < 2900 ? 720 : width < 2950 ? 730 : width < 3000 ? 750 : width < 3100 ? 775 : width < 3200 ? 790 : width < 3250 ? 790 : width < 3300 ? 805 : width < 3400 ? 810 : width < 3450 ? 815 : width < 3500 ? 820 : width < 3550 ? 815 : width < 3600 ? 825 : width < 3700 ? 835 : width < 3750 ? 830 : width < 3800 ? 835 : width < 3850 ? 830 : width < 3900 ? 840 : width < 4000 ? 840 : width < 4100 ? 850 : width < 4200 ? 860 : width < 4250 ? 870 : width < 4300 ? 880 : width < 4325 ? 890 : width < 4350 ? 900 : width < 4400 ? 905 : width < 4500 ? 910 : width < 4550 ? 925 : width < 4600 ? 930 : width < 4650 ? 935 : width < 4700 ? 940 : width < 4800 ? 950 : width < 4850 ? 950 : width < 4900 ? 960 : width < 4950 ? 970 : width < 5000 ? 980 : width < 5050 ? 985 : width < 5100 ? 990 : width < 5150 ? 1005 : width < 5250 ? 1035 : width < 5300 ? 1010 : width < 5325 ? 1035 : width < 5350 ? 1060 : width < 5450 ? 1075 : width < 5500 ? 1080 : width < 5550 ? 1095 : width < 5600 ? 1110 : 1200})`);
  // svg.append("g")
  //   .attr("id", "globe")
  //   .attr("transform", `translate(${margin.left + margin.inner + columnWidth / 2 + 20}, ${margin.top + height / 1.2 + 4})`);
  setSelection(selection, true);
  const handleDateHourChange = ({ target, detail: { date, hour }}) => {
    if (date != null && hour != null) setSelection({...selection, date, hour});
  }
  svg.node().addEventListener(EventType.DateHourChange, handleDateHourChange, false);
  return svg.node();
}
```

</div>

# Annual day aggregate (ada)

The red line indicates a “day of year”
(<a href="#doy" id="dayofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>): ${selDateHsl()}, which identifies
a day in a year like a [Gregorian
calendar](https://en.wikipedia.org/wiki/Gregorian_calendar#:~:text=the%20calendar%20used%20in%20most%20parts%20of%20the%20world)
month and “day of month”
(<a href="#dom" id="dayofmonth" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>). The red dot denotes a “time of
day”
(<a href="#tod" id="timeofday" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>): ${selTimeDay()}, which specifies a
point in a day like an “hour minute second”
(<a href="#hms" id="hourminutesecond" class="tool"
data-bs-toggle="tooltip" data-bs-title="hour minute second">hms</a>)
triplet. Together, a
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> and
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> can form an “annual day aggregate”
(<a href="#ada" id="annualdayaggregate" class="tool"
data-bs-toggle="tooltip" data-bs-title="annual day aggregate">ada</a>):
${selDateHsl()} + ${selTimeDay()} / 1000 =
${selDatePadHsl()}.${selTimeMilDay()}.

<div id="equationgroup00" class="equationgroup">

<span id="eq-ada">
$$
\begin{split}
\text{doy} &= \lfloor\text{ada}\rfloor \\
&= \text{ada} - \text{tod}
\end{split}
 \qquad(1)$$
</span>

</div>

As their names suggest,
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> and
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregates">ada</a> are measured in days. The
[measurement
unit](https://en.wikipedia.org/wiki/Unit_of_measurement#:~:text=a%20definite%20magnitude%20of%20a%20quantity)
of a <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> can be a day or a
[submultiple](https://en.wikipedia.org/wiki/Multiple_%28mathematics%29#Submultiple:~:text=of%20%22a%20being-,a%20unit%20fraction,-of%20b%22%20)
of a day with a metric prefix. By changing how a decimal
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> is measured, we can shift its
[decimal
separator](https://en.wikipedia.org/wiki/Decimal_separator#:~:text=a%20symbol%20that%20separates%20the%20integer%20part%20from%20the%20fractional%20part%20of%20a%20number)
or turn it into an
[integer](https://en.wikipedia.org/wiki/Integer#:~:text=the%20number%20zero%20(0)%2C%20a%20positive%20natural%20number%20%281%2C%202%2C%203%2C%20...%29%2C%20or%20the%20negation%20of%20a%20positive%20natural%20number%20%28%E2%88%921%2C%20%E2%88%922%2C%20%E2%88%923%2C%20...%29).
The <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> along the y-axis of the area chart
are integers because they have three digits and are measured in
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="thousandths of a day">millidays</span>.

# Epochal day aggregate (eda)

To obtain a <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a>, we can [keep the remainder
after
dividing](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
by one to isolate the [decimal
part](https://en.wikipedia.org/wiki/Fractional_part#:~:text=the%20excess%20beyond%20that%20number%27s%20integer%20part)
of the
[quotient](https://en.wikipedia.org/wiki/Quotient#:~:text=a%20quantity%20produced%20by%20the%20division%20of%20two%20numbers):
${zeroDotyHsl()}.${zeroTpadHsl()}
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
1 = 0.${zeroTpadHsl()}. We can use this same approach to separate a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from an “epochal day aggregate”
(<a href="#eda" id="epochaldayaggregate" class="tool"
data-bs-toggle="tooltip" data-bs-title="epochal day aggregate">eda</a>):
${zeroDoteHsl}.${zeroTpadHsl()} <span class="hyphen">−⌊</span> 1 =
0.${zeroTpadHsl()}. The current
<a href="#eda" class="tool" data-bs-toggle="tooltip"
data-bs-title="epochal day aggregate">eda</a> tells us how many days
have passed since the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[epoch](https://en.wikipedia.org/wiki/Epoch#:~:text=an%20instant%20in%20time%20chosen%20as%20the%20origin%20of%20a%20particular%20calendar%20era):
Year <span class="color0">0</span> Day <span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">Tod</a> <span class="color0">0</span>.

<div id="equationgroup01" class="equationgroup">

<span id="eq-modulus">
$$\text{dividend} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} \text{modulus} = \text{dividend} - \text{modulus} \times \left\lfloor\dfrac{\text{dividend}}{\text{modulus}}\right\rfloor \qquad(2)$$
</span>

<span id="eq-tod">
$$\begin{split}
\text{tod} &= \text{ada} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \\
&= \text{eda} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1
\end{split} \qquad(3)$$
</span>

</div>

## Julian date equation

Similarly, [Julian
dates](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
track the number of days that have gone by since the beginning of the
[Julian
period](https://en.wikipedia.org/wiki/Julian_day#:~:text=a%20chronological%20interval%20of%207980%C2%A0years%2C%20derived%20from%20three%20multi%2Dyear%20cycles:%20the%20Indiction%2C%20Solar%2C%20and%20Lunar%20cycles).
We can produce a Zone <span class="color5">5</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from a [Julian
date](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
simply by keeping the remainder after dividing by one. If we want a Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> instead, we should add
<span class="color5">5</span> <span class="tool"
data-bs-toggle="tooltip" data-bs-title="tenths of a day">decidays</span>
to the Julian date, divide the sum by one, and then keep the remainder,
as in <a href="#eq-juliantod" class="quarto-xref">Equation 6</a> below.

<div id="equationgroup02" class="equationgroup">

<span id="eq-juliantod">
$$\text{tod} = (\text{julian} + 0.5) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(4)$$
</span>

</div>

## Julian date equation

Similarly, [Julian
dates](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
track the number of days that have gone by since the beginning of the
[Julian
period](https://en.wikipedia.org/wiki/Julian_day#:~:text=a%20chronological%20interval%20of%207980%C2%A0years%2C%20derived%20from%20three%20multi%2Dyear%20cycles:%20the%20Indiction%2C%20Solar%2C%20and%20Lunar%20cycles).
We can produce a Zone <span class="color5">5</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from a [Julian
date](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
simply by keeping the remainder after dividing by one. If we want a Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> instead, we should add
<span class="color5">5</span> <span class="tool"
data-bs-toggle="tooltip" data-bs-title="tenths of a day">decidays</span>
to the Julian date, divide the sum by one, and then keep the remainder,
as in <a href="#eq-juliantod" class="quarto-xref">Equation 6</a> below.

<div id="equationgroup02" class="equationgroup">

<span id="eq-juliantod">
$$\text{tod} = (\text{julian} + 0.5) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(5)$$
</span>

</div>

## Julian date equation

Similarly, [Julian
dates](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
track the number of days that have gone by since the beginning of the
[Julian
period](https://en.wikipedia.org/wiki/Julian_day#:~:text=a%20chronological%20interval%20of%207980%C2%A0years%2C%20derived%20from%20three%20multi%2Dyear%20cycles:%20the%20Indiction%2C%20Solar%2C%20and%20Lunar%20cycles).
We can produce a Zone <span class="color5">5</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from a [Julian
date](https://en.wikipedia.org/wiki/Julian_day#:~:text=the%20Julian%20day%20number%20plus%20the%20fraction%20of%20a%20day%20since%20the%20preceding%20noon)
simply by keeping the remainder after dividing by one. If we want a Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> instead, we should add
<span class="color5">5</span> <span class="tool"
data-bs-toggle="tooltip" data-bs-title="tenths of a day">decidays</span>
to the Julian date, divide the sum by one, and then keep the remainder,
as in <a href="#eq-juliantod" class="quarto-xref">Equation 6</a> below.

<div id="equationgroup02" class="equationgroup">

<span id="eq-juliantod">
$$\text{tod} = (\text{julian} + 0.5) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(6)$$
</span>

</div>

## UNIX time equation

[UNIX
time](https://en.wikipedia.org/wiki/Unix_time#:~:text=the%20number%20of%20non%2Dleap%20seconds%20that%20have%20elapsed%20since%2000%3A00%3A00%20UTC%20on%201%C2%A0January%201970%2C%20the%20Unix%20epoch)
counts [International System of
Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement)
([SI](https://maptv.github.io/dec/time/#si)) seconds
(<a href="#sis" id="sisecond" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a>) since the [UNIX
epoch](https://en.wikipedia.org/wiki/Unix_time#:~:text=00%3A00%3A00%20UTC%20on%201%C2%A0January%201970).
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[seconds](https://en.wikipedia.org/wiki/Second#:~:text=a%20unit%20of%20time%20derived%20from%20the%20division%20of%20the%20day)
(<a href="#s" id="second" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="sixtieths of a minute">s</a>) are 4% shorter than
<a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> and the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> epoch is exactly
[719468](https://howardhinnant.github.io/date_algorithms.html#civil_from_days:~:text=I%27ve%20also%20subtracted-,719468,-from%20this%20final)
days before the UNIX epoch. To get the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> in Zone
<span class="color0">0</span>, we can divide UNIX time by the [number of
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</span> in one
day](https://en.wikipedia.org/wiki/Day#:~:text=average%2C%20this%20is-,24%20hours%20(86%2C400%20seconds),-.%20As%20a%20day)
to convert from <span class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</span> to days, divide by one, and then
keep the remainder, as in
<a href="#eq-unixtod" class="quarto-xref">Equation 7</a> below.

<div id="equationgroup03" class="equationgroup">

<span id="eq-unixtod">
$$\text{tod} = \text{unix} / 86400 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(7)$$
</span>

</div>

# Hour minute second (hms)

According to <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, there are 10
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tenths of a day">10<sup>-1</sup> days</span>
(<a href="#dd" id="deciday" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a>), 25
[hours](https://en.wikipedia.org/wiki/Hour#:~:text=contemporarily%20as%20exactly-,3%2C600%20seconds,-.%20There%20are%2060)
(<a href="#h" id="dechour" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a 25th of a turn">🝮</a>), 100 <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="hundredths of a day">centidays</span>
(<a href="#cd" id="centiday" class="tool" data-bs-toggle="tooltip"
data-bs-title="centidays">cd</a>), 1000 <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="thousandths of a day">millidays</span>
(<a href="#md" id="milliday" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a>), 1500
[minutes](https://en.wikipedia.org/wiki/Minute#:~:text=a%20unit%20of%20time%20defined%20as%20equal%20to%2060%20seconds)
(<a href="#m" id="decminute" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="sixtieths of an hour">′</a>), 90000
[seconds](https://en.wikipedia.org/wiki/Second#:~:text=a%20unit%20of%20time%20derived%20from%20the%20division%20of%20the%20day)
(<a href="#s" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="sixtieths of a minute">s</a>), 10000 ayut
(<a href="#dmd" id="decimilliday" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">ad</a>), or 100000 beats
(<a href="#cmd" id="centimilliday" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">bd</a>) in 1 day
(<a href="#d" id="day" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>). Whereas
<a href="#eda" class="tool" data-bs-toggle="tooltip"
data-bs-title="epochal day aggregate">eda</a>, UNIX times, and Julian
dates are each like a date and a time combined into one number, an
[hms](https://maptv.github.io/dec/time/#hms) triplet is like a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> that is split into three numbers.

A six-digit <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> can summarized as
<a href="#dt" id="deciturn" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a tenth of a turn">ӿ</a><a href="#ct" id="centiturn" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a hundredth of a turn">ȼ</a><a href="#mt" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a thousandth of a turn">₥</a><a href="#l" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a ten-thousandth of a turn">ⱥ</a><a href="#b" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a hundred-thousandth of a turn">ƀ</a>, where .

<a href="#eq-dechms" class="quarto-xref">Equation 8</a> below combines
<a href="#h" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a twenty-fifth of a turn">🝮</a>,
<a href="#m" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="two-thirds of a thousandth of a turn">′</a>, and
<a href="#s" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="a ninth of a ten-thousandth of a turn">s</a> into a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>.

<div id="equationgroup04" class="equationgroup">

<span id="eq-dechms">
$$\text{tod} = \dfrac{\text{hod}}{25} + \dfrac{\text{moh}}{1500} + \dfrac{\text{som}}{90000} \qquad(8)$$
</span>

</div>

Equations <a href="#eq-dechms" class="quarto-xref">8</a> and
<a href="#eq-utchms" class="quarto-xref">9</a> below both create a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> by summing the three components of
an <a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet after transforming
them into fractional days.
<a href="#eq-dechms" class="quarto-xref">Equation 8</a> is for
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplets and
<a href="#eq-utchms" class="quarto-xref">Equation 9</a> is for
[Coordinated Universal
Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time)
(<a href="#utc" id="coordinateduniversaltime" class="tool"
data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a>)
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplets. The [computer
programming](https://en.wikipedia.org/wiki/Computer_programming#:~:text=the%20composition%20of%20sequences%20of%20instructions%2C%20called%20programs%2C%20that%20computers%20can%20follow%20to%20perform%20tasks)
[code](https://en.wikipedia.org/wiki/Source_code#:~:text=human%20readable%20plain%20text%20that%20eventually%20results%20in%20controlling%20the%20behavior%20of%20a%20computer)
in the [tabset
panel](https://quarto.org/docs/interactive/layout.html#tabset-panel)
below obtains <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> using Equations
<a href="#eq-unixtod" class="quarto-xref">7</a> and
<a href="#eq-utchms" class="quarto-xref">9</a>.

<div id="equationgroup06" class="equationgroup">

<span id="eq-utchms">
$$\text{tod} = \dfrac{\text{heh}}{24} + \dfrac{\text{bem}}{1440} + \dfrac{\text{sis}}{86400} \qquad(9)$$
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
using Dates
hms = now(UTC)
```

    2026-10-30T14:47:39.205

``` julia
hour(hms) / 24 +
minute(hms) / 1440 +
second(hms) / 86400 +
millisecond(hms) / 864e5
```

    0.6164259837962963

``` julia
datetime2unix(hms) / 86400 % 1
```

    0.6164259837969439

### Observable JavaScript

``` {ojs}
hms = new Date();
hms.getUTCHours() / 24 +
hms.getUTCMinutes() / 1440 +
hms.getUTCSeconds() / 86400 +
hms.getUTCMilliseconds() / 864e5;
hms.getTime() / 864e5 % 1;
```

### Python

``` python
from datetime import datetime, timezone
hms = datetime.now(timezone.utc)
hms.hour / 24 + \
hms.minute / 1440 + \
hms.second / 86400 + \
hms.microsecond / 864e8
```

    0.6164336705439815

``` python
hms.timestamp() / 86400 % 1
```

    0.616433670544211

### R

``` r
hms <- as.POSIXlt(Sys.time(), tz = "UTC")
hms$hour / 24 +
hms$min / 1440 +
hms$sec / 86400
```

    [1] 0.6164338

``` r
(as.numeric(as.POSIXct(hms)) / 86400) %% 1
```

    [1] 0.6164338

</div>

## Hour of day (hod)

## Hour of day (hod)

## Hour of day (hod)

Equations <a href="#eq-dsisa" class="quarto-xref">10</a> to
<a href="#eq-sisom" class="quarto-xref">14</a> below convert UNIX time
or a Zone <span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> into the three components of an
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet: the “hour of day”
(<a href="#hod" id="hourofday" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour of day">hod</a>), “minute of hour”
(<a href="#moh" id="minuteofhour" class="tool" data-bs-toggle="tooltip"
data-bs-title="minute of hour">moh</a>), and “SI second of minute”
(<a href="#sisom" id="sisecondofminute" class="tool"
data-bs-toggle="tooltip" data-bs-title="SI second of minute">sisom</a>),
using a “daily SI second aggregate”
(<a href="#dsisa" id="dailysisecondaggregate" class="tool"
data-bs-toggle="tooltip"
data-bs-title="daily SI second aggregate">dsisa</a>) and “hourly SI
second aggregate”
(<a href="#hsisa" id="hourlysisecondaggregate" class="tool"
data-bs-toggle="tooltip"
data-bs-title="hourly SI second aggregate">hsisa</a>). While both count
seconds, <a href="#dsisa" class="tool" data-bs-toggle="tooltip"
data-bs-title="daily SI second aggregates">dsisa</a> start at midnight
(<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">Tod</a> <span class="color0">0</span>) and
<a href="#hsisa" class="tool" data-bs-toggle="tooltip"
data-bs-title="hourly SI second aggregates">hsisa</a> begin at the [top
of the hour](https://en.wiktionary.org/wiki/top_of_the_hour).

<div id="equationgroup06" class="equationgroup">

<span id="eq-dsisa">
$$\begin{split}
\text{dsisa} & = \text{tod} \times 86400 \\
& = \text{unix} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  86400
\end{split}
 \qquad(10)$$
</span> <span id="eq-hsisa">
$$
\text{hsisa} = \text{dsisa} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  3600
 \qquad(11)$$
</span> <span id="eq-hod">
hod = ⌊dsisa/3600⌋   (12)
</span> <span id="eq-moh">
moh = ⌊hsisa/60⌋   (13)
</span> <span id="eq-sisom">
$$
\text{sisom} = \lfloor \text{hsisa} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}  60 \rfloor
 \qquad(14)$$
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
using Dates
dsisa = datetime2unix(now(UTC)) / 86400 % 1 * 86400
```

    14490.509000164457

``` julia
hsisa = dsisa % 3600
```

    90.50900016445667

``` julia
map(x -> floor(Int, x), (dsisa / 3600, hsisa / 60, hsisa % 60))
```

    (4, 1, 30)

### Observable JavaScript

``` {ojs}
dsisa = Date.now() / 864e5 % 1 * 86400;
hsisa = dsisa % 3600;
[dsisa / 3600, hsisa / 60, hsisa % 60].map(Math.floor)
```

### Python

``` python
from datetime import datetime, timezone
dsisa = datetime.now(timezone.utc).timestamp() / 86400 % 1 * 86400
hsisa = dsisa % 3600
tuple(map(int, [dsisa // 3600, hsisa // 60, hsisa % 60 // 1]))
```

    (4, 1, 30)

### R

``` r
dsisa <- (as.numeric(as.POSIXct(Sys.time())) / 86400) %% 1 * 86400
hsisa <- dsisa %% 3600
sapply(c(dsisa %/% 3600, hsisa %/% 60, hsisa %% 60), as.integer)
```

    [1]  4  1 30

</div>

# Universal time offset (uto)

The [Global Positioning
System](https://en.wikipedia.org/wiki/Global_Positioning_System#:~:text=a%20satellite%2Dbased%20hyperbolic%20navigation%20system),
[BeiDou](https://en.wikipedia.org/wiki/BeiDou#:~:text=a%20satellite%2Dbased%20radio%20navigation%20system),
and
[Galileo](https://en.wikipedia.org/wiki/Galileo_(satellite_navigation)#:~:text=a%20global%20navigation%20satellite%20system%20(GNSS)%20created%20by%20the%20European%20Union)
[global navigation satellite
systems](https://en.wikipedia.org/wiki/Satellite_navigation#:~:text=a%20satellite%20navigation%20system%20with%20global%20coverage)
along with most — if not all — [programming
languages](https://en.wikipedia.org/wiki/Programming_language#:~:text=a%20system%20of%20notation%20for%20writing%20source%20code%20such%20as%20used%20to%20produce%20a%20computer%20program)
do not account for [leap
seconds](https://en.wikipedia.org/wiki/Leap_second#:~:text=one%2Dsecond%20adjustment),
which appears to be for the best given that leap seconds [can cause
problems](https://www.nist.gov/pml/time-and-frequency-division/leap-seconds-faqs#:~:text=detriments%20to%20adding%20leap%20seconds)
and will be abolished no later than
[<span class="color27by100">2027</span>+<span class="color080by366">080</span>](https://www.bipm.org/en/cgpm-2026/resolution-5#:~:text=become%20effective%20on-,20%C2%A0May%C2%A02027,-%2C)
according to the [International Bureau of Weights and
Measures](https://en.wikipedia.org/wiki/International_Bureau_of_Weights_and_Measures#:~:text=an%20intergovernmental%20organisation%20(IGO)%2C%20through%20which%20its%2067%20member%2Dstates%20act%20on%20measurement%20standards).

On or before the deadline to abolish leap seconds, the tolerance for
disagreement between
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> and [Universal
Time](https://en.wikipedia.org/wiki/Universal_Time#Versions:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation)
(<a href="#ut" id="universaltime" class="tool" data-bs-toggle="tooltip"
data-bs-title="Universal Time">UT</a>) will increase from [0.9375
seconds](https://en.wikipedia.org/wiki/Leap_second#:~:text=a%20maximum%20permitted%20variance%20of%20%C2%B10.9%20seconds)
(<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>) to
[3750](https://www.bipm.org/en/cgpm-2026/resolution-5#:~:text=UTC%7C%20will%20be-,3%C2%A0600%C2%A0seconds,-(1%C2%A0hour)%2C%20ensuring)
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>. Since
<span class="color72by100">1972</span>+<span class="color122by365">122</span>,
only
[27](https://en.wikipedia.org/wiki/Leap_second#:~:text=27%20leap%20seconds%20have%20been%20added%20to%20UTC)
leap seconds have been inserted, which is 0.75% of 3750
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>, and at this rate it will take over five
millennia for the disparity between
<a href="#ut" class="tool" data-bs-toggle="tooltip"
data-bs-title="Universal Time">UT</a> and
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> to reach 3750
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>.

Instead of leap seconds,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> matches
<a href="#ut" class="tool" data-bs-toggle="tooltip"
data-bs-title="Universal Time">UT</a> using a “[universal
time](https://en.wikipedia.org/wiki/Universal_Time#:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation)
[offset](https://en.wikipedia.org/wiki/UTC_offset#:~:text=the%20difference%20in%20hours%20and%20minutes%20between%20Coordinated%20Universal%20Time%20(UTC)%20and%20the%20standard%20time%20at%20a%20particular%20place)”
(<a href="#uto" id="universaltimeoffset" class="tool"
data-bs-toggle="tooltip" data-bs-title="universal time offset">uto</a>).
With the [leap second insertion
dates](https://en.wikipedia.org/wiki/Leap_second#:~:text=Announced%20leap%20seconds%20to%20date)
provided by the [International Earth Rotation and Reference Systems
Service](https://en.wikipedia.org/wiki/International_Earth_Rotation_and_Reference_Systems_Service#:~:text=the%20body%20responsible%20for%20maintaining%20global%20time%20and%20reference%20frame%20standards),
we can approximate the
<a href="#uto" class="tool" data-bs-toggle="tooltip"
data-bs-title="universal time offset">uto</a> that yields
<a href="#ut" class="tool" data-bs-toggle="tooltip"
data-bs-title="Universal Time">UT</a> when added to the Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> on the [Dec date](../../dec/date)
chosen by the
[range](https://observablehq.com/framework/inputs/range)🎚️inputs below:
${leapCountHsl} / 8640 = ${leapSdecHsl()}${leapSb24hsl()} / 90000 =
${leapTzoHsl()}.

``` {ojs}
//| echo: false
//| label: dateinput
//| class: slider
viewof leapSecondYear = Inputs.range([1970, 2020], {label: "Year", value: 1995, step: 1})
viewof leapSecondDate = Inputs.range([0, 365], {label: "Day", value: 182, step: 1})
```

# Second interval difference (sid)

The equation above divides leap seconds by the number of
<a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> or <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="tenths of a second">10<sup>-1</sup> seconds</span>
(<a href="#ds" id="decisecond" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ seconds">xs</a>) in a <span class="tool"
data-bs-toggle="tooltip" data-bs-title="tenth of a day">10<sup>-1</sup>
day</span> (<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ day">xd</a>): 8640
<a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> = 90000
<a href="#ds" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ seconds">xs</a> = 1
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ day">xd</a>. To avoid [repeating
decimals](https://en.wikipedia.org/wiki/Repeating_decimal#:~:text=the%20same%20sequence%20of%20digits%20is%20repeated%20forever)
when turning <a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> into
<a href="#ds" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ seconds">xs</a>, we can display the result as a
fraction such as ${leapTzoHsl()} or put a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[quadravigesimal](https://en.wikipedia.org/wiki/List_of_numeral_systems#:~:text=24-,Quadravigesimal,-%5B48%5D)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadravigesimal">base24</span>) digit in place of the
ones digit and decimal part of the
<a href="#ds" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ seconds">xs</a>: ${leapSdecHsl()}${leapSb24hsl()} =
${leapSdecHsl()} × 10 + ${leapSsidHsl} / 2.4.

Known as a “second interval difference”
(<a href="#sid" id="secondintervaldifference" class="tool"
data-bs-toggle="tooltip"
data-bs-title="second interval difference">sid</a>), the
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadravigesimal">base24</span>
(<a href="#b24" id="base24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a>) character at the end of
${leapSdecHsl()}${leapSb24hsl()} is a letter of the [Greek
alphabet](https://en.wikipedia.org/wiki/Greek_alphabet#:~:text=the%20writing%20system%20used%20for%20the%20Greek%20language).
To display <a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> in
<a href="#ds" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ seconds">xs</a>, we can concatenate the integer part
of the <a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> we obtain from
<a href="#eq-sis" class="quarto-xref">Equation 15</a> with the
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> representation of the
<a href="#sid" class="tool" data-bs-toggle="tooltip"
data-bs-title="second interval difference">sid</a> we get from
<a href="#eq-sid" class="quarto-xref">Equation 16</a>. The table beneath
these equations lists
[base10](https://en.wikipedia.org/wiki/Decimal#:~:text=a%20numeral%20system%20that%20uses%20ten%20as%20its%20radix%20%28base%29)
(<a href="#b10" id="base10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>) and
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> equivalents.

<div id="equationgroup08" class="equationgroup">

<span id="eq-sis">
$$
\text{s} = \dfrac{\text{xs}}{10} = \dfrac{\text{sis}}{0.96}
 \qquad(15)$$
</span> <span id="eq-sid">
$$
\begin{split}
\text{sid} &= \text{sis} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 24\\
&= (\text{s} - \text{sis}) \times 24 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 24
\end{split}
 \qquad(16)$$
</span>

</div>

## Base24

<div class="d-none d-lg-block">

<table>
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 mono">α</span></td>
<td><span class="color6by24 mono">6</span></td>
<td><span class="color6by24 mono">η</span></td>
<td><span class="color12by24 mono">12</span></td>
<td><span class="color12by24 mono">ν</span></td>
<td><span class="color18by24 mono">18</span></td>
<td><span class="color18by24 mono">τ</span></td>
</tr>
<tr>
<td><span class="color1by24 mono">1</span></td>
<td><span class="color1by24 mono">β</span></td>
<td><span class="color7by24 mono">7</span></td>
<td><span class="color7by24 mono">θ</span></td>
<td><span class="color13by24 mono">13</span></td>
<td><span class="color13by24 mono">ξ</span></td>
<td><span class="color19by24 mono">19</span></td>
<td><span class="color19by24 mono">υ</span></td>
</tr>
<tr>
<td><span class="color2by24 mono">2</span></td>
<td><span class="color2by24 mono">γ</span></td>
<td><span class="color8by24 mono">8</span></td>
<td><span class="color8by24 mono">ι</span></td>
<td><span class="color14by24 mono">14</span></td>
<td><span class="color14by24 mono">ο</span></td>
<td><span class="color20by24 mono">20</span></td>
<td><span class="color20by24 mono">φ</span></td>
</tr>
<tr>
<td><span class="color3by24 mono">3</span></td>
<td><span class="color3by24 mono">δ</span></td>
<td><span class="color9by24 mono">9</span></td>
<td><span class="color9by24 mono">κ</span></td>
<td><span class="color15by24 mono">15</span></td>
<td><span class="color15by24 mono">π</span></td>
<td><span class="color21by24 mono">21</span></td>
<td><span class="color21by24 mono">χ</span></td>
</tr>
<tr>
<td><span class="color4by24 mono">4</span></td>
<td><span class="color4by24 mono">ε</span></td>
<td><span class="color10by24 mono">10</span></td>
<td><span class="color10by24 mono">λ</span></td>
<td><span class="color16by24 mono">16</span></td>
<td><span class="color16by24 mono">ρ</span></td>
<td><span class="color22by24 mono">22</span></td>
<td><span class="color22by24 mono">ψ</span></td>
</tr>
<tr>
<td><span class="color5by24 mono">5</span></td>
<td><span class="color5by24 mono">ζ</span></td>
<td><span class="color11by24 mono">11</span></td>
<td><span class="color11by24 mono">μ</span></td>
<td><span class="color17by24 mono">17</span></td>
<td><span class="color17by24 mono">σ</span></td>
<td><span class="color23by24 mono">23</span></td>
<td><span class="color23by24 mono">ω</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-none d-md-block d-lg-none">

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 mono">α</span></td>
<td><span class="color12by24 mono">12</span></td>
<td><span class="color12by24 mono">ν</span></td>
</tr>
<tr>
<td><span class="color1by24 mono">1</span></td>
<td><span class="color1by24 mono">β</span></td>
<td><span class="color13by24 mono">13</span></td>
<td><span class="color13by24 mono">ξ</span></td>
</tr>
<tr>
<td><span class="color2by24 mono">2</span></td>
<td><span class="color2by24 mono">γ</span></td>
<td><span class="color14by24 mono">14</span></td>
<td><span class="color14by24 mono">ο</span></td>
</tr>
<tr>
<td><span class="color3by24 mono">3</span></td>
<td><span class="color3by24 mono">δ</span></td>
<td><span class="color15by24 mono">15</span></td>
<td><span class="color15by24 mono">π</span></td>
</tr>
<tr>
<td><span class="color4by24 mono">4</span></td>
<td><span class="color4by24 mono">ε</span></td>
<td><span class="color16by24 mono">16</span></td>
<td><span class="color16by24 mono">ρ</span></td>
</tr>
<tr>
<td><span class="color5by24 mono">5</span></td>
<td><span class="color5by24 mono">ζ</span></td>
<td><span class="color17by24 mono">17</span></td>
<td><span class="color17by24 mono">σ</span></td>
</tr>
<tr>
<td><span class="color6by24 mono">6</span></td>
<td><span class="color6by24 mono">η</span></td>
<td><span class="color18by24 mono">18</span></td>
<td><span class="color18by24 mono">τ</span></td>
</tr>
<tr>
<td><span class="color7by24 mono">7</span></td>
<td><span class="color7by24 mono">θ</span></td>
<td><span class="color19by24 mono">19</span></td>
<td><span class="color19by24 mono">υ</span></td>
</tr>
<tr>
<td><span class="color8by24 mono">8</span></td>
<td><span class="color8by24 mono">ι</span></td>
<td><span class="color20by24 mono">20</span></td>
<td><span class="color20by24 mono">φ</span></td>
</tr>
<tr>
<td><span class="color9by24 mono">9</span></td>
<td><span class="color9by24 mono">κ</span></td>
<td><span class="color21by24 mono">21</span></td>
<td><span class="color21by24 mono">χ</span></td>
</tr>
<tr>
<td><span class="color10by24 mono">10</span></td>
<td><span class="color10by24 mono">λ</span></td>
<td><span class="color22by24 mono">22</span></td>
<td><span class="color22by24 mono">ψ</span></td>
</tr>
<tr>
<td><span class="color11by24 mono">11</span></td>
<td><span class="color11by24 mono">μ</span></td>
<td><span class="color23by24 mono">23</span></td>
<td><span class="color23by24 mono">ω</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-md-none">

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 mono">α</span></td>
</tr>
<tr>
<td><span class="color1by24 mono">1</span></td>
<td><span class="color1by24 mono">β</span></td>
</tr>
<tr>
<td><span class="color2by24 mono">2</span></td>
<td><span class="color2by24 mono">γ</span></td>
</tr>
<tr>
<td><span class="color3by24 mono">3</span></td>
<td><span class="color3by24 mono">δ</span></td>
</tr>
<tr>
<td><span class="color4by24 mono">4</span></td>
<td><span class="color4by24 mono">ε</span></td>
</tr>
<tr>
<td><span class="color5by24 mono">5</span></td>
<td><span class="color5by24 mono">ζ</span></td>
</tr>
<tr>
<td><span class="color6by24 mono">6</span></td>
<td><span class="color6by24 mono">η</span></td>
</tr>
<tr>
<td><span class="color7by24 mono">7</span></td>
<td><span class="color7by24 mono">θ</span></td>
</tr>
<tr>
<td><span class="color8by24 mono">8</span></td>
<td><span class="color8by24 mono">ι</span></td>
</tr>
<tr>
<td><span class="color9by24 mono">9</span></td>
<td><span class="color9by24 mono">κ</span></td>
</tr>
<tr>
<td><span class="color10by24 mono">10</span></td>
<td><span class="color10by24 mono">λ</span></td>
</tr>
<tr>
<td><span class="color11by24 mono">11</span></td>
<td><span class="color11by24 mono">μ</span></td>
</tr>
<tr>
<td><span class="color12by24 mono">12</span></td>
<td><span class="color12by24 mono">ν</span></td>
</tr>
<tr>
<td><span class="color13by24 mono">13</span></td>
<td><span class="color13by24 mono">ξ</span></td>
</tr>
<tr>
<td><span class="color14by24 mono">14</span></td>
<td><span class="color14by24 mono">ο</span></td>
</tr>
<tr>
<td><span class="color15by24 mono">15</span></td>
<td><span class="color15by24 mono">π</span></td>
</tr>
<tr>
<td><span class="color16by24 mono">16</span></td>
<td><span class="color16by24 mono">ρ</span></td>
</tr>
<tr>
<td><span class="color17by24 mono">17</span></td>
<td><span class="color17by24 mono">σ</span></td>
</tr>
<tr>
<td><span class="color18by24 mono">18</span></td>
<td><span class="color18by24 mono">τ</span></td>
</tr>
<tr>
<td><span class="color19by24 mono">19</span></td>
<td><span class="color19by24 mono">υ</span></td>
</tr>
<tr>
<td><span class="color20by24 mono">20</span></td>
<td><span class="color20by24 mono">φ</span></td>
</tr>
<tr>
<td><span class="color21by24 mono">21</span></td>
<td><span class="color21by24 mono">χ</span></td>
</tr>
<tr>
<td><span class="color22by24 mono">22</span></td>
<td><span class="color22by24 mono">ψ</span></td>
</tr>
<tr>
<td><span class="color23by24 mono">23</span></td>
<td><span class="color23by24 mono">ω</span></td>
</tr>
</tbody>
</table>

</div>

## Base9

Whereas <a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> is like glue that allows us to combine
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> and
<a href="#sid" class="tool" data-bs-toggle="tooltip"
data-bs-title="second interval differences">sid</a>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[nonary](https://en.wikipedia.org/wiki/Ternary_numeral_system#Compact_ternary_representation:_base_9_and_27:~:text=base%209%2C%20each%20digit%20is%20two%20ternary%20digits)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="nonary">base9</span>) enables us to append
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> to a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>. The table below shows the
[astronomical
symbols](https://en.wikipedia.org/wiki/Astronomical_symbol#:~:text=symbols%20used%20to%20represent%20astronomical%20objects)
used by <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> for <span class="tool"
data-bs-toggle="tooltip" data-bs-title="nonary">base9</span>
(<a href="#b9" id="base9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a>). When we replace the ayut
(<a href="#dmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">ad</a>) digit in a
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> with a
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a> digit, the
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a> digit counts tens of
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> instead of
<a href="#dmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">ad</a> and the next digit tracks
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> instead of beats
(<a href="#cmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">bd</a>).

<div class="d-none d-md-block">

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0 mono">☉</span></td>
<td><span class="color3by9">3</span></td>
<td><span class="color3by9 mono">♁</span></td>
<td><span class="color6by9">6</span></td>
<td><span class="color6by9 mono">♄</span></td>
</tr>
<tr>
<td><span class="color1by9">1</span></td>
<td><span class="color1by9 mono">☿</span></td>
<td><span class="color4by9">4</span></td>
<td><span class="color4by9 mono">♂</span></td>
<td><span class="color7by9">7</span></td>
<td><span class="color7by9 mono">♅</span></td>
</tr>
<tr>
<td><span class="color2by9">2</span></td>
<td><span class="color2by9 mono">♀</span></td>
<td><span class="color5by9">5</span></td>
<td><span class="color5by9 mono">♃</span></td>
<td><span class="color8by9">8</span></td>
<td><span class="color8by9 mono">♆</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-md-none">

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0 mono">☉</span></td>
</tr>
<tr>
<td><span class="color1by9">1</span></td>
<td><span class="color1by9 mono">☿</span></td>
</tr>
<tr>
<td><span class="color2by9">2</span></td>
<td><span class="color2by9 mono">♀</span></td>
</tr>
<tr>
<td><span class="color3by9">3</span></td>
<td><span class="color3by9 mono">♁</span></td>
</tr>
<tr>
<td><span class="color4by9">4</span></td>
<td><span class="color4by9 mono">♂</span></td>
</tr>
<tr>
<td><span class="color5by9">5</span></td>
<td><span class="color5by9 mono">♃</span></td>
</tr>
<tr>
<td><span class="color6by9">6</span></td>
<td><span class="color6by9 mono">♄</span></td>
</tr>
<tr>
<td><span class="color7by9">7</span></td>
<td><span class="color7by9 mono">♅</span></td>
</tr>
<tr>
<td><span class="color8by9">8</span></td>
<td><span class="color8by9 mono">♆</span></td>
</tr>
</tbody>
</table>

</div>

A <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> with four
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a> digits, one
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a>, and one
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digit can match the time represented by
any <a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet, because the product
of the bases of its digits is evenly divisible by the number of
<a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> in a day: 10000 × 9 × 24 / 86400 =
2160000 / 86400 = 25. For
<a href="#hod" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour of day">hod</a>, one
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digit is sufficient. The
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet selected by the range
inputs below corresponds to
<a href="#hod" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour of day">Hod</a> ${b24hodHsl} and
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">Tod</a>
${hmsTodHsl}${hmsSecHsl}${hmsSidHsl}.

``` {ojs}
//| echo: false
//| label: hmsinput
//| class: slider
viewof hmsinput = Inputs.form([
  Inputs.range([0, 23], {label: "Hour (heh)", value: 11, step: 1}),
  Inputs.range([0, 59], {label: "Min (bem)", value: 0, step: 1}),
  Inputs.range([0, 59], {label: "Sec (sis)", value: 0, step: 1}),
])
```

In <a href="#tbl-time" class="quarto-xref">Table 3</a> below, the
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="daily">quotidie</span>
(<a href="#q" id="quotidie" class="tool" data-bs-toggle="tooltip"
data-bs-title="quotidie">q</a>) column shows how many multiples of the
unit in each row can fit into one day and the
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a> column uses endings called
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> terminators to transform
the fraction of a day that each unit represents from a repeating decimal
into a [terminating
decimal](https://en.wikipedia.org/wiki/Repeating_decimal#:~:text=a%20finite%20number%20of%20nonzero%20digits).
The <a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a> digit in the terminators in
<a href="#tbl-time" class="quarto-xref">Table 3</a> represents 6
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tens of seconds">10<sup>1</sup> seconds</span>
(<a href="#decasec" id="decasecond" class="tool" data-bs-toggle="tooltip"
data-bs-title="tens of seconds">Xs</a>): 6 / 9 =
0.<span class="color6by9 mono">♄</span>.

<table>
<colgroup>
<col style="width: 34%" />
<col style="width: 33%" />
<col style="width: 32%" />
</colgroup>
<thead>
<tr>
<th>Time units</th>
<th style="text-align: right;"><a href="#q" class="bold tool"
data-bs-toggle="tooltip" data-bs-title="quotidie">q</a></th>
<th style="text-align: left;"><a href="#md" class="tool"
data-bs-toggle="tooltip" data-bs-title="millidays">md</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="#heh" id="hehour" class="tool" data-bs-toggle="tooltip"
data-bs-title="Hipparchian equinoctial hours">heh</a></td>
<td style="text-align: right;"><span class="mono">24</span></td>
<td style="text-align: left;"><span class="mono">41.<span
class="color6by9">♄</span></span></td>
</tr>
<tr>
<td><a href="#h" class="tool" data-bs-toggle="tooltip"
data-bs-title="hours">🝮</a></td>
<td style="text-align: right;"><span class="mono">25</span></td>
<td style="text-align: left;"><span class="mono">40</span></td>
</tr>
<tr>
<td><a href="#bem" class="tool" data-bs-toggle="tooltip"
data-bs-title="Birunian equinoctial minutes">bem</a></td>
<td style="text-align: right;"><span class="mono">1440</span></td>
<td style="text-align: left;"><span class="mono"> 0.<span
class="color6by9">♄</span><span class="color6by24">η</span></span></td>
</tr>
<tr>
<td><a href="#m" class="tool" data-bs-toggle="tooltip"
data-bs-title="minutes">′</a></td>
<td style="text-align: right;"><span class="mono">1500</span></td>
<td style="text-align: left;"><span class="mono"> 0.<span
class="color6by9">♄</span></span></td>
</tr>
<tr>
<td><a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a></td>
<td style="text-align: right;"><span class="mono">86400</span></td>
<td style="text-align: left;"><span class="mono"> 0.0<span
class="color1by9">☿</span><span class="color1by24">β</span></span></td>
</tr>
<tr>
<td><a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a></td>
<td style="text-align: right;"><span class="mono">90000</span></td>
<td style="text-align: left;"><span class="mono"> 0.0<span
class="color1by9">☿</span></span></td>
</tr>
</tbody>
</table>

## Base25 and base6

Whereas <a href="#heh" class="tool" data-bs-toggle="tooltip"
data-bs-title="Hipparchian equinoctial hours">heh</a>, “Birunian
equinoctial minutes”
(<a href="#bem" id="birunianequinoctialminute" class="tool"
data-bs-toggle="tooltip"
data-bs-title="Birunian equinoctial minutes">bem</a>), and
<a href="#sis" class="tool" data-bs-toggle="tooltip"
data-bs-title="SI seconds">sis</a> divide a day into 24, 1440, and 86400
parts, hours (<a href="#h" class="tool" data-bs-toggle="tooltip"
data-bs-title="hours">🝮</a>), minutes
(<a href="#m" class="tool" data-bs-toggle="tooltip"
data-bs-title="minutes">′</a>), and
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> divide a day into 25, 1500, and 90000
parts, as described in the [Dec article](../../dec#sec-hms). One
<a href="#h" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour">🝮</a> is 40
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a>, 60
<a href="#m" class="tool" data-bs-toggle="tooltip"
data-bs-title="minutes">′</a>, or 3600
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>, one
<a href="#m" class="tool" data-bs-toggle="tooltip"
data-bs-title="minute">′</a> is 60
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>, and one
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a> is 90
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> writes the hour as one
[pentavigesimal](https://en.wikipedia.org/wiki/List_of_numeral_systems#Standard_positional_numeral_systems)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="pentavigesimal">base25</span>) digit, which is a letter
of the [Ogham](https://en.wikipedia.org/wiki/Ogham) alphabet, as shown
in <a href="#tbl-b25" class="quarto-xref">Table 4</a> below. Zero-based
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="pentavigesimal">base25</span>
(<a href="#b25" id="base25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a>) digits use the Ogham space mark
(<span class="ogham"> </span>) for 0, whereas one-based
<a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a> digits use ᚙ for 25 instead, like a
12-hour clock that shows 12 instead of 0.

<div class="d-none d-md-block">

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 ogham"> </span></td>
<td><span class="color9by25 mono">9</span></td>
<td><span class="color9by25 ogham">ᚉ</span></td>
<td><span class="color18by25 mono">18</span></td>
<td><span class="color18by25 ogham">ᚒ</span></td>
</tr>
<tr>
<td><span class="color1by25 mono">1</span></td>
<td><span class="color1by25 ogham">ᚁ</span></td>
<td><span class="color10by25 mono">10</span></td>
<td><span class="color10by25 ogham">ᚊ</span></td>
<td><span class="color19by25 mono">19</span></td>
<td><span class="color19by25 ogham">ᚓ</span></td>
</tr>
<tr>
<td><span class="color2by25 mono">2</span></td>
<td><span class="color2by25 ogham">ᚂ</span></td>
<td><span class="color11by25 mono">11</span></td>
<td><span class="color11by25 ogham">ᚋ</span></td>
<td><span class="color20by25 mono">20</span></td>
<td><span class="color20by25 ogham">ᚔ</span></td>
</tr>
<tr>
<td><span class="color3by25 mono">3</span></td>
<td><span class="color3by25 ogham">ᚃ</span></td>
<td><span class="color12by25 mono">12</span></td>
<td><span class="color12by25 ogham">ᚌ</span></td>
<td><span class="color21by25 mono">21</span></td>
<td><span class="color21by25 ogham">ᚕ</span></td>
</tr>
<tr>
<td><span class="color4by25 mono">4</span></td>
<td><span class="color4by25 ogham">ᚄ</span></td>
<td><span class="color13by25 mono">13</span></td>
<td><span class="color13by25 ogham">ᚍ</span></td>
<td><span class="color22by25 mono">22</span></td>
<td><span class="color22by25 ogham">ᚖ</span></td>
</tr>
<tr>
<td><span class="color5by25 mono">5</span></td>
<td><span class="color5by25 ogham">ᚅ</span></td>
<td><span class="color14by25 mono">14</span></td>
<td><span class="color14by25 ogham">ᚎ</span></td>
<td><span class="color23by25 mono">23</span></td>
<td><span class="color23by25 ogham">ᚗ</span></td>
</tr>
<tr>
<td><span class="color6by25 mono">6</span></td>
<td><span class="color6by25 ogham">ᚆ</span></td>
<td><span class="color15by25 mono">15</span></td>
<td><span class="color15by25 ogham">ᚏ</span></td>
<td><span class="color24by25 mono">24</span></td>
<td><span class="color24by25 ogham">ᚘ</span></td>
</tr>
<tr>
<td><span class="color7by25 mono">7</span></td>
<td><span class="color7by25 ogham">ᚇ</span></td>
<td><span class="color16by25 mono">16</span></td>
<td><span class="color16by25 ogham">ᚐ</span></td>
<td><span class="color0 mono">25</span></td>
<td><span class="color0 ogham">ᚙ</span></td>
</tr>
<tr>
<td><span class="color8by25 mono">8</span></td>
<td><span class="color8by25 ogham">ᚈ</span></td>
<td><span class="color17by25 mono">17</span></td>
<td><span class="color17by25 ogham">ᚑ</span></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

</div>

<div class="d-md-none">

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 ogham"> </span></td>
<td><span class="color13by25 mono">13</span></td>
<td><span class="color13by25 ogham">ᚍ</span></td>
</tr>
<tr>
<td><span class="color1by25 mono">1</span></td>
<td><span class="color1by25 ogham">ᚁ</span></td>
<td><span class="color14by25 mono">14</span></td>
<td><span class="color14by25 ogham">ᚎ</span></td>
</tr>
<tr>
<td><span class="color2by25 mono">2</span></td>
<td><span class="color2by25 ogham">ᚂ</span></td>
<td><span class="color15by25 mono">15</span></td>
<td><span class="color15by25 ogham">ᚏ</span></td>
</tr>
<tr>
<td><span class="color3by25 mono">3</span></td>
<td><span class="color3by25 ogham">ᚃ</span></td>
<td><span class="color16by25 mono">16</span></td>
<td><span class="color16by25 ogham">ᚐ</span></td>
</tr>
<tr>
<td><span class="color4by25 mono">4</span></td>
<td><span class="color4by25 ogham">ᚄ</span></td>
<td><span class="color17by25 mono">17</span></td>
<td><span class="color17by25 ogham">ᚑ</span></td>
</tr>
<tr>
<td><span class="color5by25 mono">5</span></td>
<td><span class="color5by25 ogham">ᚅ</span></td>
<td><span class="color18by25 mono">18</span></td>
<td><span class="color18by25 ogham">ᚒ</span></td>
</tr>
<tr>
<td><span class="color6by25 mono">6</span></td>
<td><span class="color6by25 ogham">ᚆ</span></td>
<td><span class="color19by25 mono">19</span></td>
<td><span class="color19by25 ogham">ᚓ</span></td>
</tr>
<tr>
<td><span class="color7by25 mono">7</span></td>
<td><span class="color7by25 ogham">ᚇ</span></td>
<td><span class="color20by25 mono">20</span></td>
<td><span class="color20by25 ogham">ᚔ</span></td>
</tr>
<tr>
<td><span class="color8by25 mono">8</span></td>
<td><span class="color8by25 ogham">ᚈ</span></td>
<td><span class="color21by25 mono">21</span></td>
<td><span class="color21by25 ogham">ᚕ</span></td>
</tr>
<tr>
<td><span class="color9by25 mono">9</span></td>
<td><span class="color9by25 ogham">ᚉ</span></td>
<td><span class="color22by25 mono">22</span></td>
<td><span class="color22by25 ogham">ᚖ</span></td>
</tr>
<tr>
<td><span class="color10by25 mono">10</span></td>
<td><span class="color10by25 ogham">ᚊ</span></td>
<td><span class="color23by25 mono">23</span></td>
<td><span class="color23by25 ogham">ᚗ</span></td>
</tr>
<tr>
<td><span class="color11by25 mono">11</span></td>
<td><span class="color11by25 ogham">ᚋ</span></td>
<td><span class="color24by25 mono">24</span></td>
<td><span class="color24by25 ogham">ᚘ</span></td>
</tr>
<tr>
<td><span class="color12by25 mono">12</span></td>
<td><span class="color12by25 ogham">ᚌ</span></td>
<td><span class="color0 mono">25</span></td>
<td><span class="color0 ogham">ᚙ</span></td>
</tr>
</tbody>
</table>

</div>

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> writes the minute and
second as one [senary](https://en.wikipedia.org/wiki/Senary)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="senary">base6</span>) digit followed by one
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a> digit. The <span class="tool"
data-bs-toggle="tooltip" data-bs-title="senary">base6</span>
(<a href="#b6" id="base6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a>) digits are [counting
rods](https://en.wikipedia.org/wiki/Counting_rods), and the number of
horizontal strokes in each rod is its value, as shown in
<a href="#tbl-b6" class="quarto-xref">Table 5</a> below.

<div class="d-none d-md-block">

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a></th>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 countingrod">𝍠</span></td>
<td><span class="color2by6 mono">2</span></td>
<td><span class="color2by6 countingrod">𝍯</span></td>
<td><span class="color4by6 mono">4</span></td>
<td><span class="color4by6 countingrod">𝍱</span></td>
</tr>
<tr>
<td><span class="color1by6 mono">1</span></td>
<td><span class="color1by6 countingrod">𝍮</span></td>
<td><span class="color3by6 mono">3</span></td>
<td><span class="color3by6 countingrod">𝍰</span></td>
<td><span class="color5by6 mono">5</span></td>
<td><span class="color5by6 countingrod">𝍭</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-md-none">

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a></th>
<th><a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 mono">0</span></td>
<td><span class="color0 countingrod">𝍠</span></td>
</tr>
<tr>
<td><span class="color1by6 mono">1</span></td>
<td><span class="color1by6 countingrod">𝍮</span></td>
</tr>
<tr>
<td><span class="color2by6 mono">2</span></td>
<td><span class="color2by6 countingrod">𝍯</span></td>
</tr>
<tr>
<td><span class="color3by6 mono">3</span></td>
<td><span class="color3by6 countingrod">𝍰</span></td>
</tr>
<tr>
<td><span class="color4by6 mono">4</span></td>
<td><span class="color4by6 countingrod">𝍱</span></td>
</tr>
<tr>
<td><span class="color5by6 mono">5</span></td>
<td><span class="color5by6 countingrod">𝍭</span></td>
</tr>
</tbody>
</table>

</div>

Since the place value of each digit is the place value of the digit to
its left divided by its own base, a hour minute second is a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> written with one
<a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a>, two
<a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a>, and two
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a> digits, plus one
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a>
<a href="#sid" class="tool" data-bs-toggle="tooltip"
data-bs-title="second interval difference">sid</a> digit when it does
not land on a whole <a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="second">s</a>. When expressed as a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet, the current
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> in the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time zone selected by the
“Offset” range input below is ${decHmsHsl()} or
${hmsHourHsl()}+${hmsMinuteHsl()}+${hmsSecondHsl()}.

``` {ojs}
//| echo: false
//| label: hmstzoinput
//| class: slider
viewof hmsTzo = Inputs.range([0, 9], {label: "Offset", value: 0, step: 1})
```

Rather than use a terminator as in
<a href="#tbl-time" class="quarto-xref">Table 3</a>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> expresses one
<a href="#heh" class="tool" data-bs-toggle="tooltip"
data-bs-title="Hipparchian equinoctial hour">heh</a> in
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a> as a single
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digit:
0.41<span class="color6by9 mono">♄</span> =
<span class="color1by24 mono">β</span>. If we add
<span class="color1by24 mono">β</span>
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ day">xd</a> to the Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>, we get the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> associated with the [UTC+1
offset](https://en.wikipedia.org/wiki/UTC%2B01:00#:~:text=a%20time%20offset%20from%20UTC%20of%20%2B01%3A00):
0.${zeroTpadHsl()} + <span class="color1by24 mono">β</span> / 10 =
0.${utc1tintHsl()}. Currently, the Zone <span class="color0">0</span>
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time is
${zeroTpadHsl()}−<span class="color0">0</span> and the UTC+1
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time is
${utc1tpadHsl()}−<span class="color1by24 mono">β</span>.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> times consist of a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>, a minus sign (−), and an offset.

# Coordinated Universal Time

There are 12 <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets that become
terminating decimals after being converted from hours to days and
therefore could be displayed in either
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a> or
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a>. Although it has only ten time zones,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> can express any
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offset using one or
two non-negative <a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digits. There are 27
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets that require
only one <a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digit and 11 that need two
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> digits.

## Longitudinal hemisphere zones

Out of the [38](https://en.wikipedia.org/wiki/List_of_UTC_offsets)
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets, 14 are
negative (\<<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a>) and 24 are
non-negative (≥<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a>). The
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> time zone with [the
most negative
offset](https://en.wikipedia.org/wiki/UTC%E2%88%9212:00#:~:text=a%20nautical%20time%20zone%20comprising%20the%20high%20seas%20between%20180%C2%B0%20and%20172%C2%B030%E2%80%B2W%20longitude)
is completely uninhabited. The bar chart below visualizes the population
of each <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> time zone based on
2020 [Socioeconomic Data and Applications
Center](https://www.earthdata.nasa.gov/centers/sedac-daac) data. The
vast majority of all people live in
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> time zones with
≥<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets.

``` {ojs}
//| echo: false
//| label: timezonepoptoggles
//| class: togs
// https://observablehq.com/@mattdzugan/population-by-time-zone-creating-a-dataset
viewof sortParams = Inputs.form([
  Inputs.toggle({ label: "Sort ascending" }),
  Inputs.toggle({ label: "Sort by offset" }),
  ])
```

``` {ojs}
//| echo: false
//| label: timezonepopstackedbar
//| class: stackedbar
// https://observablehq.com/@mattdzugan/population-by-time-zone-creating-a-dataset
{
  await whenVisible("timezonepopstackedbar");
  return Plot.plot({
    ariaDescription: "Stacked bar chart of world population by UTC offset, with one bar for negative offsets and one for non-negative offsets",
    width: Math.min(width, 1000),
    height: 86 + Math.min(width / 25, 20),
    marginTop: 6,
    marginBottom: 50,
    style: `overflow: visible;font-size:${15 + Math.min(width / 90, 11)}px;`,
    color: {scheme: "RdBu", className: "barPlotLegend"},
    marginLeft: 80 + Math.min(width / 100, 20),
    y: { label: null },
    x: { grid: true, label: "Population (billions)", labelOffset: 45 + Math.min(width / 90, 22), transform: d => d / 1e9 },
    marks: [
      Plot.barX(sortedPop, {x: "pop", y: "Sign", fill: "Offset", stroke: "black", tip: true }),
    ]
  });
}
```

Negative <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets only exist in
[the
Americas](https://en.wikipedia.org/wiki/Americas#:~:text=a%20landmass%20comprising%20the%20totality%20of%20North%20America%20and%20South%20America)
and islands in the
[Atlantic](https://en.wikipedia.org/wiki/List_of_islands_in_the_Atlantic_Ocean)
and
[Pacific](https://en.wikipedia.org/wiki/List_of_islands_in_the_Pacific_Ocean)
Oceans. Therefore, the bar chart above is essentially comparing the
populations of the Americas and the rest of the world. According to 2021
[United Nations Department of Economic and Social
Affairs](https://en.wikipedia.org/wiki/United_Nations_Department_of_Economic_and_Social_Affairs#:~:text=part%20of%20the%20United%20Nations%20Secretariat)
data, roughly 1 billion out of a total of almost 8 billion people live
in the Americas.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> forbids the association of
dates with negative offsets. Therefore,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> will add 10
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a> to any negative offset and add one day
to the date associated with that offset. Negative offset handling has no
effect on the <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> or the conversion of an
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet to a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> and is typically only necessary
after a “year month day”
(<a href="#ymd" id="yearmonthday" class="tool" data-bs-toggle="tooltip"
data-bs-title="year month day">y🝱d</a>) triplet is converted into a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date.

If we do not know whether Day <span class="color364by365">364</span>
belongs to a common or leap year, adding one day to it yields either Day
<span class="color0">0</span> or Day
<span class="color365by366">365</span> and this uncertainty is expressed
as a [multiplication
sign](https://en.wikipedia.org/wiki/Multiplication_sign) over the last
digit of
<span class="color0">36<span class="acutegrave">5̽</span></span>. The
sign hints that
<span class="color0">36<span class="acutegrave">5̽</span></span> is
short for <span class="color0">365</span>×`leap`, where
<span class="color0">36<span class="acutegrave">5̽</span></span> is
either <span class="color365by366">365</span> if `leap` is 1 or
<span class="color0">0</span> if `leap` is 0. We can find `leap` by
passing any year
(<a href="#y" id="year" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a>) to
<a href="#eq-leap" class="quarto-xref">Equation 17</a> below.

<div id="equationgroup08" class="equationgroup">

<span id="eq-leap">
$$
\text{leap}=\begin{cases}
  1&{\begin{aligned}
    &\text{ if } (\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} \\\\\\\\4=0\\
    &\href{https://en.wikipedia.org/wiki/Logical_conjunction}{\land}(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 100\neq0\\
    &\href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor}(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 400=0\end{aligned}}\\\\
  0&{\text{ otherwise}}\end{cases}
 \qquad(17)$$
</span>

</div>

# Day of week (doW)

Adding one day to the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> has no effect on the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>, but it increments the
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> and “day of week”
(<a href="#dow" id="dayofweek" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>).
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> meets the expectations of
[Gregorian
calendar](https://en.wikipedia.org/wiki/Gregorian_calendar#:~:text=the%20calendar%20currently%20used%20in%20most%20parts%20of%20the%20world)
users who live in <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> time zones with
negative offsets by essentially deriving the previous
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a> or
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> from the current
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> if a location in the Americas is
provided without an offset or with a negative offset.

# Time zone offset (tzo)

In <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, “time zone offsets”
(<a href="#tzo" id="timezoneoffset" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offsets">tzo</a>) are derived solely from
longitude. <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> measures
[longitude](https://en.wikipedia.org/wiki/Longitude#:~:text=denoted%20by%20the%20Greek%20letter%20lambda)
in
[wěi](https://en.wiktionary.org/wiki/%E7%B7%AF#:~:text=(geography)-,latitude,-coordinate%20terms%C2%A0%E2%96%B2)
(<a href="#w" id="wei" class="tool" data-bs-toggle="tooltip"
data-bs-title="wěi">w</a>), or submultiples thereof, such as
10<sup>-5</sup> wěi
(<a href="#b" id="arcbeat" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻⁵ wěi">bw</a>). If we travel East or West until we
reach our starting point, we will cover 1
<a href="#w" class="tool" data-bs-toggle="tooltip"
data-bs-title="wěi">w</a> or <span class="tool" data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span>
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻⁵ wěi">bw</a>. A
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offsets">tzo</a> is essentially a
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tenth of a wěi">10<sup>-1</sup> wěi</span>
(<a href="#dw" id="deciwei" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ wěi">xw</a>) longitude that became a single-digit
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a> integer via
[truncation](https://en.wikipedia.org/wiki/Truncation#Truncation_and_floor_function:~:text=truncation%20is%20limiting%20the%20number%20of%20digits%20right%20of%20the%20decimal%20point)
or
[flooring](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions#:~:text=takes%20as%20input%20a%20real%20number%20x%2C%20and%20gives%20as%20output%20the%20greatest%20integer%20less%20than%20or%20equal%20to%20x):
⌊${longInputHsl} / 100⌋ = ${longFloorHsl()}.

``` {ojs}
//| echo: false
//| label: loninput
//| class: slider
viewof lonInput = Inputs.range([0, 999], {label: "Longitude", value: 500, step: 1})
```

``` {ojs}
//| echo: false
//| label: dstinput
//| class: slider
// https://observablehq.com/@mootari/range-slider
viewof dstspan = interval([0, 366], {
  step: 1,
  value: [7, 246],
  label: "Span",
})
```

The range input above selects a milliwěi
(<a href="#mw" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliwěi">mw</a>) longitude and the
[interval](https://observablehq.com/@mootari/range-slider) input beneath
it determines the start and end of “[daylight saving
time](https://en.wikipedia.org/wiki/Daylight_saving_time#:~:text=the%20practice%20of%20advancing%20clocks)”
(<a href="#dst" id="daylightsavingtime" class="tool"
data-bs-toggle="tooltip" data-bs-title="daylight saving time">dst</a>)
by selecting the “<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a> initiation
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>”
(<a href="#did" id="dstinitdoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time initiation day of year">did</a>),
which is the last <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> before
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a>, and the
“<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a> expiration
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a>”
(<a href="#ded" id="dstexpdoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time expiration day of year">ded</a>),
which is the first <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> after
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a>.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> represents
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a> by appending a minus sign,
and [square
brackets](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise)
that contain an
[inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions)
to an a <a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>, :
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>−\[<a href="#did" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time initiation day of year">did</a>\<<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>\<<a href="#ded" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time expiration day of year">ded</a>\].

where <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> is the current
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> associated with the
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> to which we are applying
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a>:
${longFloorHsl()}−${dstBracketHsl()}.

When we combine with the current tod-tzo
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time with the is
${longTimeHsl()}−${longFloorHsl()} if the inequality is true or
${saveTimeHsl()}−${saveFloorHsl()} if the inequality is false, based on
the selections above:
${currTimeHsl()}−${longFloorHsl()}−${dstBracketHsl()}.

fall back doy (fbd)

<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> selected above: , the
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> adjusted by :
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a>, and the unadjusted
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> and the
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="daylight saving time">dst</a> expression:
${currTimeHsl()}−${longFloorHsl()}−${dstBracketHsl()}.

Together, the square brackets and the inequality represent either zero
if the inequality is false or one if the inequality is true: 1 =
\[true\]; 0 = \[false\].

with is based ${currTimeHsl()}−${currFloorHsl()} , on the selections
above either with the adjusted
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>:
${currTimeHsl()}−${currFloorHsl()}, or with the unadjusted
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> and the
<a href="#dst" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">dst</a>:

<span class="color1by9 mono">☿</span> in
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a>, <span class="color0">1</span> in
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>, <span class="color1by24 mono">β</span>
in <a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a> true bracket is
<span class="color1by24 mono">β</span> and a false one is
<span class="color0 mono">α</span>. In general, the Iverson bracket
always matches the base of the offset that it adjusts. refers to
intervals as spans and the terms minuend and subtrahend instead of start
and end.

For example, if we want our
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> to change from
<span class="color008by365">8</span> gains 1
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ day">xd</a> from Day
<span class="color008by365">8</span> to Day
<span class="color245by365">245</span> can be written as
<span class="color8">8</span>−\[<span class="color007by365">7</span>${lt}${zeroDotyHsl()}${lt}<span class="color246by365">246</span>\],
which currently . Hour offsets work the same way:
500−<span class="color19by24 mono">υ</span>−\[7\<257\<245\] is
500−<span class="color19by24 mono">υ</span> when the inequality is false
and
541−<span class="color19by24 mono">υ</span>−<span class="color1by24 mono">β</span>
= 541−<span class="color20by24 mono">φ</span> when it is true, which
matches the shift from UTC−5 to UTC−4 in the eastern United States.

If we want the <a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> selected above to change from
${longFloorHsl()} to ${saveFloorHsl()} in between Day
<span class="color007by365">7</span> and Day
<span class="color245by365">245</span>, we can express it as
${longFloorHsl()}−\[<span class="color007by365">7</span>${lt}${zeroDotyHsl()}${lt}<span class="color245by365">245</span>\].
If the
[inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions)
is true, inside the [Iverson
bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=1%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise)
The current using this adjusted
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> is
${currTimeHsl()}−${currFloorHsl()}, because the
[inequality](https://en.wikipedia.org/wiki/Inequality_%28mathematics%29#:~:text=a%20non%2Dequal%20comparison%20between%20two%20numbers%20or%20other%20mathematical%20expressions)
inside the [Iverson
bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=1%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise)
is ${longTest}. Instead of a
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>, we can use a different offset
500−<span class="color19by24 mono">υ</span>−\[7\<257\<245\] is
500−<span class="color19by24 mono">υ</span> when the inequality is false
and
541−<span class="color19by24 mono">υ</span>−<span class="color1by24 mono">β</span>
= 541−<span class="color20by24 mono">φ</span> when it is true, which
matches the shift from UTC−5 to UTC−4 in the eastern United States.

# Daylight saving time

Although <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time zones never change
their respective <a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> can express [daylight
saving
time](https://en.wikipedia.org/wiki/Daylight_saving_time#:~:text=the%20practice%20of%20advancing%20clocks)
using the [Iverson
bracket](https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise).
In <a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>, an Iverson bracket evaluates to one if
the inequality inside it is true and zero otherwise. In
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a>, a true bracket is
<span class="color1by24 mono">β</span> and a false one is
<span class="color0 mono">α</span>. In general, the Iverson bracket
always matches the base of the offset that it adjusts.

The
[Equator](https://en.wikipedia.org/wiki/Equator#:~:text=the%20circle%20of%20latitude%20that%20divides%20Earth%20into%20the%20Northern%20and%20Southern%20Hemispheres)
is approximately (<span class="tool" data-bs-toggle="tooltip"
data-bs-title="approximately">~</span>) 1 <span class="tool"
data-bs-toggle="tooltip" data-bs-title="circumference = 𝜏r">taur</span>
(<a href="#c" id="taur" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a>) or <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="approximately">~</span><span class="tool"
data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span>
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="thousands of zone equatorial meters">10<sup>3</sup>
zem</span>
(<a href="#kz" id="kilozem" class="tool" data-bs-toggle="tooltip"
data-bs-title="thousands of zone equatorial meters">Mz</a>) long. Near
the Equator, a longitude that has a
[precision](https://en.wikipedia.org/wiki/Decimal_degrees#Precision) of
0.1 <span class="tool" data-bs-toggle="tooltip"
data-bs-title="millionths of wěi">10<sup>-6</sup> wěi</span>
(<a href="#uw" id="microwei" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻⁶ wěi">hw</a>) is accurate to within
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="approximately">~</span>0.1 <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="millionths of taur">10<sup>-6</sup> taur</span>
(<a href="#uc" id="microtaur" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻⁶ taur">ho</a>), <span class="tool"
data-bs-toggle="tooltip" data-bs-title="approximately">~</span>10 “zone
equatorial meters” (<span class="tool" data-bs-toggle="tooltip"
data-bs-title="zone equatorial meters">zem</span>), or 4
[meters](https://en.wikipedia.org/wiki/Metre#Definition:~:text=the%20base%20unit%20of%20length%20in%20the%20International%20System%20of%20Units),
which is about the width of a [U-shaped living room
layout](https://www.dimensions.com/collection/living-room-layouts) or
the length of a typical [subcompact
car](https://www.dimensions.com/collection/subcompact-cars-b-segment).

For precise
[geopositioning](https://en.wikipedia.org/wiki/Geopositioning#:~:text=estimating%20the%20geographic%20position%20of%20an%20object%20or%20a%20person),
we may want to express [geographic
coordinates](https://en.wikipedia.org/wiki/Geographic_coordinate_system#:~:text=for%20measuring%20and%20communicating%20positions%20directly%20on%20Earth%20as%20latitude%20and%20longitude)
in <a href="#ma" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliarcbeats">ma</a>, but we are unlikely to need
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> or
<a href="#cmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">bd</a> when displaying the [solar
time](https://en.wikipedia.org/wiki/Solar_time#:~:text=a%20calculation%20of%20the%20passage%20of%20time%20based%20on%20the%20position%20of%20the%20Sun%20in%20the%20sky)
or estimates of what the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> will be when the Sun rises, reaches
its [highest point of the
day](https://en.m.wikipedia.org/wiki/Noon#:~:text=highest%20position%20above%20the%20horizon),
or sets. By default,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> uses
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a> precision to display a solar time and
the “solar time offset”
(<a href="#sto" id="solartimeoffset" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar time offset">sto</a>) used
to produce it.

# Solar time offset (sto)

In <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, any offset can be called a
<a href="#sto" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar time offset">sto</a> or a
<a href="#uto" class="tool" data-bs-toggle="tooltip"
data-bs-title="universal time offset">uto</a>, because there will always
be a longitude at which the sum of the given offset and the Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> will yield solar time or
<a href="#ut" class="tool" data-bs-toggle="tooltip"
data-bs-title="Universal Time">UT</a>. In contrast,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> has only ten
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offsets">tzo</a>, one for each of its ten time
zones. <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> translates
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> to Zone
<span class="color0">0</span> and UTC−12 or UTC+12 to Zone
<span class="color5">5</span>, but does not categorize any other UTC
offset as a <a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> permits any non-negative
offset that is less than one day and can be written with a finite number
of <a href="#b6" class="tool" data-bs-toggle="tooltip"
data-bs-title="base6">b6</a>,
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a>,
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>,
<a href="#b24" class="tool" data-bs-toggle="tooltip"
data-bs-title="base24">b24</a>, and
<a href="#b25" class="tool" data-bs-toggle="tooltip"
data-bs-title="base25">b25</a> digits. When a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> or an offset does not have a decimal
separator, its measurement unit is a submultiple of a day equal to
10<sup>-<a href="#til" id="timeintegerlength" class="tool"
data-bs-toggle="tooltip" data-bs-title="time integer length">til</a></sup>
days, where <a href="#til" class="tool" data-bs-toggle="tooltip"
data-bs-title="time integer length">til</a> is its “time integer
length”, its [level of
precision](https://simple.wikipedia.org/wiki/Precision_(numbers)#:~:text=level%20of%20exactness%20in%20a%20number%27s%20digits),
or its digit count including any [leading
zeros](https://en.wikipedia.org/wiki/Leading_zero#:~:text=any%200%20digit%20that%20comes%20before%20the%20first%20nonzero%20digit).

[Stockholm](https://en.wikipedia.org/wiki/Stockholm#:~:text=the%20capital%20and%20most%20populous%20city%20of%20Sweden),
the capital city of
[Sweden](https://en.wikipedia.org/wiki/Sweden#:~:text=a%20Nordic%20country%20located%20on%20the%20Scandinavian%20Peninsula%20in%20Northern%20Europe)🇸🇪,
is located at <span class="tool" data-bs-toggle="tooltip"
data-bs-title="approximately">~</span><span class="color1">1</span>
<a href="#dw" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ wěi">xw</a>, almost exactly on the border between
Zones <span class="color0">0</span> and <span class="color1">1</span>. A
longitude of <span class="color1">1</span>
<a href="#dw" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ wěi">xw</a> corresponds to a
<a href="#sto" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar time offset">sto</a> of
<span class="color05">05</span>. The
<a href="#til" class="tool" data-bs-toggle="tooltip"
data-bs-title="time integer length">til</a> of
<span class="color05">05</span> is 2 and therefore its measurement unit
is the centiday (<a href="#cd" class="tool" data-bs-toggle="tooltip"
data-bs-title="centiday">cd</a>), which is 10<sup>-2</sup> days. We can
use a multiplicative [conversion
factor](https://en.wikipedia.org/wiki/Conversion_of_units#:~:text=changes%20the%20unit%20without%20changing%20the%20quantity)
of 10<sup>-2</sup> to convert
<a href="#cd" class="tool" data-bs-toggle="tooltip"
data-bs-title="centiday">cd</a> to
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>: 5 × 10<sup>-2</sup> =
0.<span class="color05">05</span>.

# Cent mil

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> uses
[currency](https://en.wikipedia.org/wiki/Currency#:~:text=a%20standardized%20form%20of%20money%20used%20as%20a%20medium%20of%20exchange)
names for <a href="#cd" class="tool" data-bs-toggle="tooltip"
data-bs-title="centiday">cd</a>:
[cent](https://en.wikipedia.org/wiki/Cent#Currency:~:text=a%20one%2Dhundredth%20subdivision%20of%20several%20units%20of%20currency)
(<span class="mono">ȼ</span>), and
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a>:
\[mil\](https://en.wikipedia.org/wiki/Mill\_(currency)
(<span class="mono">₥</span>). It refers to
<a href="#dmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">ad</a> as “ayut”
(<a href="#l" id="line" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">a</a>), after ayuta, the Sanskrit word for
10<sup>4</sup>, and to
<a href="#cmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">bd</a> as “beats”
(<a href="#b" id="beat" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>), after heartbeats and musical beats: 1
<a href="#l" class="tool" data-bs-toggle="tooltip"
data-bs-title="ayut">a</a> = 10
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>.

<div>

> **Bad Pun Alert**
>
> It took me forever and a **tenth of a day** to come up with a pun for
> Declock⏰. I kept **second**-guessing myself and got really **wound**
> up, so I decided to take a **beat**. Then, I **zoned** out until it
> finally **struck** me: it’s about **time**!

</div>

# Mean solar time

Outside of <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, longitudes are often
provided in
[Greenwich](https://en.wikipedia.org/wiki/Prime_meridian_&28Greenwich&29#:~:text=a%20geographical%20reference%20line%20that%20passes%20through%20the%20Royal%20Observatory%2C%20Greenwich%2C%20in%20London%2C%20England)
[degrees](https://en.wikipedia.org/wiki/Degree_%28angle%29#:~:text=a%20unit%20of%20measurement%20of%20a%20plane%20angle%20in%20which%20one%20full%20rotation%20is%20assigned%20the%20value%20of%20360%20degrees)
(<a href="#gdeg" id="greenwichdegrees" class="tool"
data-bs-toggle="tooltip" data-bs-title="Greenwich degrees">g°</a>).
<a href="#eq-deg2wei" class="quarto-xref">Equation 18</a> converts
<a href="#gdeg" class="tool" data-bs-toggle="tooltip"
data-bs-title="Greenwich degrees">g°</a> to
<a href="#w" class="tool" data-bs-toggle="tooltip"
data-bs-title="wěi">w</a> and
<a href="#eq-wei2deg" class="quarto-xref">Equation 19</a> does the
opposite. To obtain a
<a href="#sto" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar time offset">sto</a>, we can pass
<a href="#w" class="tool" data-bs-toggle="tooltip"
data-bs-title="wěi">w</a> to
<a href="#eq-wei2sto" class="quarto-xref">Equation 20</a> or
<a href="#gdeg" class="tool" data-bs-toggle="tooltip"
data-bs-title="Greenwich degrees">g°</a> to
<a href="#eq-deg2sto" class="quarto-xref">Equation 21</a> below. As
shown in <a href="#eq-mst" class="quarto-xref">Equation 22</a> below, we
can sum an <a href="#sto" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar time offset">sto</a> with the Zone
<span class="color0">0</span>
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> to get a yearly average of solar
time called “[mean solar
time](https://en.wikipedia.org/wiki/Solar_time#Mean_solar_time:~:text=it%20follows%20an%20imaginary%20%22mean%20Sun%22%20that%20moves%20along%20the%20celestial%20equator%20at%20a%20constant%20rate%20that%20matches%20the%20real%20Sun%27s%20average%20rate%20over%20the%20year)”
(<a href="#mst" id="meansolartime" class="tool" data-bs-toggle="tooltip"
data-bs-title="mean solar time">mst</a>).

To obtain a <a href="#toy" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a>, we divide an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> by a “solar year length”
(<a href="#syl" id="solaryearlength" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar year length">syl</a>),
which is the number of days in the year.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> passes the
<a href="#toy" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a> directly from
<a href="#eq-toy" class="quarto-xref">Equation 24</a> to the
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> function in
<a href="#eq-eot" class="quarto-xref">Equation 26</a> without first
multiplying it by 2𝜋 or 𝜏 to convert it from
[turns](https://en.wikipedia.org/wiki/Turn_%28angle%29#:~:text=a%20unit%20of%20plane%20angle%20measurement%20equal%20to%202%CF%80%C2%A0radians%2C%20360%C2%A0degrees)
(<a href="#t" id="turn" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a>) to
[radians](https://en.wikipedia.org/wiki/Radian#:~:text=the%20unit%20of%20angle%20in%20the%20International%20System%20of%20Units)
(<a href="#rad" id="radian" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a>) because the
[sin](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20side%20opposite%20that%20angle%20to%20the%20length%20of%20the%20longest%20side%20of%20the%20triangle)
and
[cos](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20adjacent%20leg%20to%20that%20of%20the%20hypotenuse)
[trigonometric
functions](https://en.wikipedia.org/wiki/Trigonometric_functions#:~:text=functions%20which%20relate%20an%20angle%20of%20a%20right%2Dangled%20triangle%20to%20ratios%20of%20two%20side%20lengths)
used by <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> are designed for
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> instead of
<a href="#rad" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a>.

<div id="equationgroup11" class="equationgroup">

<span id="eq-deg2wei">
$$\text{w} = (\text{g}^\circ + 378) / 360 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(18)$$
</span>

<span id="eq-wei2deg">
$$\text{g}^\circ = (\text{w} + 0.45) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 360 - 180 \qquad(19)$$
</span>

<span id="eq-wei2sto">
$$\text{sto} = (0.95 + \text{w}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(20)$$
</span>

<span id="eq-deg2sto">
$$\text{sto} = (\text{g}^\circ + 360) / 360 \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(21)$$
</span>

<span id="eq-mst">
$$\text{mst} = (\text{tod} + \text{sto}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(22)$$
</span>

</div>

# Apparent solar time (ast)

If we want to tailor our solar time calculations to a specific
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> instead of an average for
the entire year, we can calculate “[apparent solar
time](https://en.wikipedia.org/wiki/Solar_time#Apparent_solar_time:~:text=the%20apparent%20motion%20of%20the%20actual%20Sun)”
(<a href="#ast" id="apparentsolartime" class="tool"
data-bs-toggle="tooltip" data-bs-title="apparent solar time">ast</a>) by
summing <a href="#mst" class="tool" data-bs-toggle="tooltip"
data-bs-title="mean solar time">mst</a> with the “[equation of
time](https://en.wikipedia.org/wiki/Equation_of_time#:~:text=the%20discrepancy%20between%20two%20kinds%20of%20solar%20time)”
(<a href="#eot" id="equationoftime" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a>), as shown in
<a href="#eq-ast" class="quarto-xref">Equation 23</a>. Obtaining the
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> requires a “time of year”
(<a href="#toy" id="timeofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a>), which is an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> that was converted from
days to years as displayed in
<a href="#eq-toy" class="quarto-xref">Equation 24</a>.

# Apparent solar time (ast)

To obtain a <a href="#toy" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a>, we divide an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> by a “solar year length”
(<a href="#syl" id="solaryearlength" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar year length">syl</a>),
which is the number of days in the year.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> passes the
<a href="#toy" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a> directly from
<a href="#eq-toy" class="quarto-xref">Equation 24</a> to the
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> function in
<a href="#eq-eot" class="quarto-xref">Equation 26</a> without first
multiplying it by 2𝜋 or 𝜏 to convert it from
[turns](https://en.wikipedia.org/wiki/Turn_%28angle%29#:~:text=a%20unit%20of%20plane%20angle%20measurement%20equal%20to%202%CF%80%C2%A0radians%2C%20360%C2%A0degrees)
(<a href="#t" id="turn" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a>) to
[radians](https://en.wikipedia.org/wiki/Radian#:~:text=the%20unit%20of%20angle%20in%20the%20International%20System%20of%20Units)
(<a href="#rad" id="radian" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a>) because the
[sin](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20side%20opposite%20that%20angle%20to%20the%20length%20of%20the%20longest%20side%20of%20the%20triangle)
and
[cos](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=the%20ratio%20of%20the%20length%20of%20the%20adjacent%20leg%20to%20that%20of%20the%20hypotenuse)
[trigonometric
functions](https://en.wikipedia.org/wiki/Trigonometric_functions#:~:text=functions%20which%20relate%20an%20angle%20of%20a%20right%2Dangled%20triangle%20to%20ratios%20of%20two%20side%20lengths)
used by <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> are designed for
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> instead of
<a href="#rad" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a>.

<div id="equationgroup11" class="equationgroup">

<span id="eq-ast">
$$\text{ast} = (0.95 + \text{tod} + \text{w} +  \text{eot}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(23)$$
</span>

<span id="eq-toy">
toy = ada/syl   (24)
</span>

<span id="eq-syl">
syl = leap + 365   (25)
</span>

<span id="eq-eot">
$$\begin{split}
\text{eot} & = \text{a}\_0 \\
& + \text{a}\_1 \times \text{cos(toy)} \\
& + \text{a}\_2 \times \text{sin(toy)} \\
& + \text{a}\_3 \times \text{cos(2} \times \text{toy)} \\
& + \text{a}\_4 \times \text{sin(2} \times \text{toy)}
\end{split} \qquad(26)$$
</span>

</div>

By comparing the `sincost` and `sincos` functions, the code below
demonstrates that using
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> rather than
<a href="#rad" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a> can [yield more accurate
results](https://en.wikipedia.org/wiki/Sine_and_cosine#:~:text=Representing%20angles%20in%20turns%20or%20half%2Dturns%20has%20accuracy%20advantages).
Whereas `sincost` expects to receive
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> and is always correct, `sincos` assumes that
it will get <a href="#rad" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a> and generates the slightly incorrect [E
notation](https://en.wikipedia.org/wiki/Scientific_notation#E_notation)
values below because it cannot produce zero unless its input is zero.

<div class="panel-tabset" data-group="language">

### Julia

``` julia
sincost(x) = sincospi(2 * x)
```

    sincost (generic function with 1 method)

``` julia
sincost(0.25)
```

    (1.0, 0.0)

``` julia
sincost(0.5)
```

    (0.0, -1.0)

``` julia
sincost(0.75)
```

    (-1.0, 0.0)

``` julia
sincost(1)
```

    (0.0, 1.0)

``` julia
sincos(0.25 * 2 * pi)
```

    (1.0, 6.123233995736766e-17)

``` julia
sincos(0.5 * 2 * pi)
```

    (1.2246467991473532e-16, -1.0)

``` julia
sincos(0.75 * 2 * pi)
```

    (-1.0, -1.8369701987210297e-16)

``` julia
sincos(1 * 2 * pi)
```

    (-2.4492935982947064e-16, 1.0)

### Observable JavaScript

``` {ojs}
sincospi = require(
  'https://cdn.jsdelivr.net/gh/stdlib-js/math-base-special-sincospi@umd/browser.js'
  )
function sincost(x) {
  return sincospi(2 * x);
}
function sincos(x) {
  return [Math.sin(x), Math.cos(x)]
}
sincost(0.25)
sincost(0.5)
sincost(0.75)
sincost(1)
sincos(0.25 * 2 * Math.PI)
sincos(0.5 * 2 * Math.PI)
sincos(0.75 * 2 * Math.PI)
sincos(1 * 2 * Math.PI)
```

### Python

``` python
from math import cos, sin, pi, cospi, sinpi

def sincost(x):
    x *= 2
    return sinpi(x), cospi(x)

def sincos(x):
    return sin(x), cos(x)

sincost(0.25)
```

    (1.0, 0.0)

``` python
sincost(0.5)
```

    (0.0, -1.0)

``` python
sincost(0.75)
```

    (-1.0, 0.0)

``` python
sincost(1)
```

    (0.0, 1.0)

``` python
sincos(0.25 * 2 * pi)
```

    (1.0, 6.123233995736766e-17)

``` python
sincos(0.5 * 2 * pi)
```

    (1.2246467991473532e-16, -1.0)

``` python
sincos(0.75 * 2 * pi)
```

    (-1.0, -1.8369701987210297e-16)

``` python
sincos(1 * 2 * pi)
```

    (-2.4492935982947064e-16, 1.0)

### R

``` r
sincost <- function(x) {
  x <- 2 * x
  c(sinpi(x), cospi(x))
}

sincos <- function(x) {
  c(sin(x), cos(x))
}

sincost(0.25)
```

    [1] 1 0

``` r
sincost(0.5)
```

    [1]  0 -1

``` r
sincost(0.75)
```

    [1] -1  0

``` r
sincost(1)
```

    [1] 0 1

``` r
sincos(0.25 * 2 * pi)
```

    [1] 1.000000e+00 6.123234e-17

``` r
sincos(0.5 * 2 * pi)
```

    [1]  1.224647e-16 -1.000000e+00

``` r
sincos(0.75 * 2 * pi)
```

    [1] -1.00000e+00 -1.83697e-16

``` r
sincos(1 * 2 * pi)
```

    [1] -2.449294e-16  1.000000e+00

</div>

## Harmonic model coefficients

The values below are the coefficients of a
[harmonic](https://en.wikipedia.org/wiki/Harmonic#:~:text=positive%20integer%20multiple%20of%20the%20fundamental%20frequency)
[model](https://en.wikipedia.org/wiki/Statistical_model#:~:text=embodies%20a%20set%20of%20statistical%20assumptions%20concerning%20the%20generation%20of%20sample%20data),
adapted from the [National Oceanic and Atmospheric
Administration](https://www.noaa.gov)
(<a href="#noaa" id="nationaloceanicandatmosphericadministration"
class="tool" data-bs-toggle="tooltip"
data-bs-title="National Oceanic and Atmospheric Administration">NOAA</a>)
[General Solar Position
Calculations](https://gml.noaa.gov/grad/solcalc/solareqns.PDF). Before
[fitting](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html)
the model to <a href="#noaa" class="tool" data-bs-toggle="tooltip"
data-bs-title="National Oceanic and Atmospheric Administration">NOAA</a>
[yearly solar data](https://gml.noaa.gov/grad/solcalc/calcdetails.html),
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> divides
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> values by 1.44 to convert
<a href="#bem" class="tool" data-bs-toggle="tooltip"
data-bs-title="Birunian equinoctial minutes">bem</a> to
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a>, converts
<a href="#ymd" class="tool" data-bs-toggle="tooltip"
data-bs-title="year month day">y🝱d</a> triplet dates and
<a href="#hms" class="tool" data-bs-toggle="tooltip"
data-bs-title="hour minute second">hms</a> triplet times into
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregates">ada</a>, and sorts by
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a>.

<div class="quarto-embed-nb-cell"
data-notebook="/Users/martinlaptev/maptv/maptv.github.io/dec/time/eot.ipynb"
data-notebook-title="Bonus examples"
data-notebook-cellId="cell-eotcoef">

    {0: 0.0011114386869002235,
     1: -4.155124400404918,
     2: -2.9710873225303756,
     3: -4.635570414590801,
     4: 5.116176940364264}

</div>

``` {ojs}
//| echo: false
//| label: eotplot
// https://observablehq.com/@mcmcclur/plot-for-mathematicians
{
  await whenVisible("eotplot");
  let w = 800;
  let h = 0.625 * w;
  let samples = build_samples(
    getEot, -365, 365, { N: 150 }
  );
  let plot = Plot.plot({
    ariaDescription: "Line chart of the equation of time in millidays over a common year followed by a leap year, ranging from about -9.8 to 11.4 millidays",
    marginLeft: 60,
    width: w,
    height: h,
    style: "font-size:19;",
    y: {label: "Equation of time (m)"},
    x: {label: "Day of year"},
    marks: [
      Plot.line(samples, {
        strokeWidth: 4,
        stroke: "steelblue",
        tip: true
      }),
      Plot.ruleX([-365]),
      Plot.ruleY([0]),
      Plot.axisX({ y: 0 }),
      Plot.axisY({ x: -365 })
    ]
  });
  return plot;
}
```

In the
[line📈chart](https://en.wikipedia.org/wiki/Line_chart#:~:text=a%20type%20of%20chart%20that%20displays%20information%20as%20a%20series%20of%20data%20points%20called%20%27markers%27%20connected%20by%20straight%20line%20segments)
above, the <a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> values range from -9.8 to 11.4
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="millidays">md</a> and the range of
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a>, <span class="color0">-365</span>
to <span class="color365by366">365</span>, represents a common year
followed by a leap year. The [absolute
value](https://en.wikipedia.org/wiki/Absolute_value#:~:text=non%2Dnegative%29-,magnitude%20of,measured%20without%20regard%20to%20its%20sign,-.%20Namely%2C)
of the <a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> reaches about one
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundredth of a day">centiday</span>
(<a href="#cd" class="tool" data-bs-toggle="tooltip"
data-bs-title="centiday">cd</a>) on Days
<span class="color245by365">245</span> and
<span class="color349by365">349</span>, but passes through zero on Days
<span class="color045by365">45</span>,
<span class="color103by365">103</span>,
<span class="color184by365">184</span>, and
<span class="color299by365">299</span>. Therefore,
<a href="#mst" class="tool" data-bs-toggle="tooltip"
data-bs-title="mean solar time">mst</a> and
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> are equivalent four times
per year.

Apart from transforming an
<a href="#mst" class="tool" data-bs-toggle="tooltip"
data-bs-title="mean solar time">mst</a> into an
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a>, we can also use
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> values to more accurately
estimate the <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> of [solar
noon](https://en.wikipedia.org/wiki/Noon#:~:text=reaching%20its%20highest%20position%20above%20the%20horizon%20on%20that%20day%20and%20casting%20the%20shortest%20shadow),
sunrise, and sunset.
<a href="#eq-solarnoon" class="quarto-xref">Equation 27</a> below
creates a [solar
noon](https://en.wikipedia.org/wiki/Noon#:~:text=reaching%20its%20highest%20position%20above%20the%20horizon%20on%20that%20day%20and%20casting%20the%20shortest%20shadow)
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> by keeping only the decimal part of
the result of subtracting a
<a href="#w" class="tool" data-bs-toggle="tooltip"
data-bs-title="wěi">w</a> longitude and an
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> value that is measured in days
from the sum of 9.55 and a
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a> that is measured in days.

<div id="equationgroup13" class="equationgroup">

<span id="eq-solarnoon">
$$\text{solarnoon} = \left(9.55 + \text{tzo} - \text{w} - \text{eot}\right) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \qquad(27)$$
</span>

</div>

# Cambridge and Cambridge

To compare the solar noon
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> in two cities, we can plug the
longitude of each city into
<a href="#eq-solarnoon" class="quarto-xref">Equation 27</a> above. If
all of the variables other than longitude in
<a href="#eq-solarnoon" class="quarto-xref">Equation 27</a> are set to
zero, the resulting solar noon
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> is almost 5
<a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a> for [Cambridge,
England](https://en.wikipedia.org/wiki/Cambridge#:~:text=a%20city%20and%20non%2Dmetropolitan%20district%20in%20the%20county%20of%20Cambridgeshire%2C%20England)
in the [United
Kingdom](https://en.wikipedia.org/wiki/United_Kingdom#:~:text=a%20country%20in%20Northwestern%20Europe)
and nearly 7 <a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a> for [Cambridge,
Massachusetts](https://en.wikipedia.org/wiki/Cambridge,_Massachusetts#:~:text=a%20city%20in%20Middlesex%20County%2C%20Massachusetts%2C%20United%20States)
in the [United
States](https://en.wikipedia.org/wiki/United_States#:~:text=a%20country%20primarily%20located%20in%20North%20America).

<div id="equationgroup13" class="equationgroup">

<span id="eq-cambridgeuk">
$$4.99635 = (9.55 - 0.050365) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \qquad(28)$$
</span>

<span id="eq-cambridgema">
$$6.97516 = (9.55 - 0.852484) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \qquad(29)$$
</span>

</div>

The two homonymous cities are about two
<a href="#dw" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ wěi">xw</a> apart and therefore will always differ
by around 2 <a href="#dd" class="tool" data-bs-toggle="tooltip"
data-bs-title="10⁻¹ days">xd</a> in solar time, regardless of what time
zone we use as our frame of reference. England is in Zone
<span class="color0">0</span> and Massachusetts is in Zone
<span class="color8">8</span>. From the perspective of Zone
<span class="color8">8</span>, solar noon is roughly
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">Tod</a> <span class="color5">5</span> in
Cambridge, MA and about
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">Tod</a> <span class="color3">3</span> in
Cambridge, UK.

<div id="equationgroup15" class="equationgroup">

<span id="eq-cambridgeuk8">
$$2.99635 = (9.55 + 0.8 - 0.050365) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \qquad(30)$$
</span>

<span id="eq-cambridgema8">
$$4.97516 = (9.55 + 0.8 - 0.852484) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 \times 10 \qquad(31)$$
</span>

</div>

# Light arc whole (law)

The path in the sky that the Sun appears to follow from a sunrise to a
sunset is a “light
[arc](https://en.wikipedia.org/wiki/Sun_path#:~:text=arc%2Dlike%20path%20that%20the%20Sun%20appears%20to%20follow%20across%20the%20sky)
whole”
(<a href="#law" id="lightarcwhole" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a>). Solar noon, the midpoint of a
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a>, is halfway between sunrise and
sunset. A <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> can be evenly split into two
“light arc halves”
(<a href="#lah" id="lightarchalf" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc half">lah</a>). Whereas
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> are time points,
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc wholes">law</a> and
<a href="#lah" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc halves">lah</a> are durations. The difference
between a solar noon
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> and a
<a href="#lah" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc half">lah</a> is a sunrise
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>.

## Night arc whole (naw)

The Sun continues its path after it disappears below the horizon, moving
from sunset to sunrise along a “night arc whole”
(<a href="#naw" id="nightarcwhole" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc whole">naw</a>). Like [conjugate
angles](https://en.wikipedia.org/wiki/Angle#:~:text=conjugate%20angles%20sum%20to%20a%20full%20angle),
a <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> and a
<a href="#naw" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc whole">naw</a> form a full circle that
represents one day. Likewise, a
<a href="#lah" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc half">lah</a> and a “night arc half”
(<a href="#nah" id="nightarchalf" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc half">nah</a>) are like two [supplementary
angles](https://en.wikipedia.org/wiki/Angle#:~:text=sum%20to%20a%20straight%20angle)
that form a semicircle from solar noon to the
<a href="#naw" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc whole">naw</a> midpoint: [solar
midnight](https://en.wikipedia.org/wiki/Midnight#:~:text=the%20time%20opposite%20to%20solar%20noon%2C%20when%20the%20Sun%20is%20closest%20to%20the%20nadir%2C%20and%20the%20night%20is%20equidistant%20from%20dusk%20and%20dawn).

<div id="equationgroup15" class="equationgroup">

<span id="eq-law">
law = lah × 2   (32)
</span>

<span id="eq-sunrise">
$$\begin{split}
\text{sunrise}
& = \text{solarmidnight} + \text{nah} \\
& = \text{solarnoon} - \text{lah} \\
& = \text{sunset} - \text{law}
\end{split} \qquad(33)$$
</span>

<span id="eq-sunset">
$$\begin{split}
\text{sunset}
& = \text{solarmidnight} + \text{nah} + \text{law} \\
& = \text{sunrise} + \text{law} \\
& = \text{solarnoon} + \text{lah} \\
\end{split} \qquad(34)$$
</span>

<span id="eq-naw">
naw = nah × 2   (35)
</span>

<span id="eq-day">
$$\begin{split}
\text{day}
& = \text{law} + \text{naw} \\
& = (\text{lah} + \text{nah}) \times 2
\end{split} \qquad(36)$$
</span>

<span id="eq-nah">
nah = 0.5 − lah   (37)
</span>

<span id="eq-solarmidnight">
$$\begin{split}
\text{solarmidnight}
&= \text{sunrise} - \text{nah} \\
&= \text{solarnoon} - \text{lah} - \text{nah} \\
&= \text{sunset} - \text{law} - \text{nah}
\end{split} \qquad(38)$$
</span>

</div>

The range input below controls the yellow
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> and the blue
<a href="#naw" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc whole">naw</a> in the diagram beneath it. At
the Equator, the <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> is always roughly half a day.
During an equinox, the Sun rises a quarter turn from North and sets
three quarter turns from North, so its sunrise and sunset azimuths
happen to differ by the same half: 75% − 25% = 50%. On other days,
sunrise and sunset shift toward North or South, but the
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> at the Equator stays about half
a day. If the <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> is zero, a [polar
night](https://en.wikipedia.org/wiki/Polar_night#:~:text=the%20Sun%20remains%20below%20the%20horizon%20for%20more%20than%2024%C2%A0hours)
occurs. A day without a
<a href="#naw" class="tool" data-bs-toggle="tooltip"
data-bs-title="night arc whole">naw</a> is called a [polar
day](https://en.wikipedia.org/wiki/Midnight_sun#:~:text=the%20Sun%20remains%20visible%20at%20the%20local%20midnight).

``` {ojs}
//| echo: false
//| label: dayarcradio
//| className: radiobuttons
viewof dayArcSouth = Inputs.radio(new Map([["Northern", false], ["Southern", true]]), {label: "Hemisphere", value: false})
```

``` {ojs}
//| echo: false
//| label: dayarcinput
//| class: slider
viewof dayArcInput = Inputs.range([0, 1000], {label: "Light arc", value: 375, step: 1})
```

``` {ojs}
//| echo: false
//| label: dayarcdiagram
{
  await whenVisible("dayarcdiagram");
  const svg = d3.create("svg")
      .attr("width", width)
      .attr("height", daheight);
  svg.append("circle")
      .attr("stroke", window.darkmode ? "white" : "black")
      .attr("fill", "none")
      .attr("r", daradius)
      .attr("transform", `translate(${dacenter})`);
  const tick = svg.selectAll(".tick")
      .data([0, 45].map(n => d3.range(n, 360, 90)).flat().sort((a, b) => a - b))
    .enter().append("g")
      .attr("class", "tick");
  tick.append("polyline")
      .attr("points", d => [-3, 3].map(n => geometric.pointTranslate(dacenter, -d, daradius + n)))
      .attr("stroke", window.darkmode ? "white" : "black");
  tick.append("text")
      .attr("dy", d => d === 0 || d === 180 ? 4 : d > 0 && d < 180 ? 0 : 8)
      .attr("text-anchor", d => d < 90 || d > 270 ? "start" : d > 90 && d < 270 ? "end" : "middle")
      .attr("transform", d => `translate(${geometric.pointTranslate(dacenter, -d, daradius + (d === 270 ? 15 : d === 315 ? 14 : d === 225 ? 13 : 12))})`)
      .attr("font-family", "sans-serif")
      .attr("font-size", 16)
      .attr("fill", window.darkmode ? "white" : "black")
      .text(d => `${(1000-((d+270)%360)/.36)%1000}`);
  // flip the law and naw vertically so the law is centered on 0 in the Southern Hemisphere
  const arcs = svg.append("g")
      .attr("transform", dayArcSouth ? `translate(0, ${2 * dacenter[1]}) scale(1, -1)` : null);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "violet" : "darkviolet")
      .attr("points", [dacenter, [daend[0], dacenter[1]]]);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "red" : "darkred")
      .attr("points", [[daend[0], dacenter[1]], daend]);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "slateblue" : "darkslateblue")
      .attr("points", [[dacenter, daend]]);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "violet" : "darkviolet")
      .attr("points", [dacenter, [daend1[0], dacenter[1]]]);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "red" : "darkred")
      .attr("points", [[daend1[0], dacenter[1]], [daend1[0], daend1[1]]]);
  arcs.append("polyline")
      .attr("stroke-width", 2)
      .attr("stroke", window.darkmode ? "slateblue" : "darkslateblue")
      .attr("points", [[dacenter, [daend1[0], daend1[1]]]]);
  arcs.append("path")
    .attr("transform", `translate(${dacenter})`)
    .attr("d", d3.arc()({
      innerRadius: 105,
      outerRadius: 110,
      startAngle: Math.PI - dayArcInput / 1000 * Math.PI,
      endAngle: Math.PI + dayArcInput / 1000 * Math.PI
    }))
    .attr("stroke", window.darkmode ? "white" : "black")
    .attr("fill", "gold");
  arcs.append("path")
    .attr("transform", `translate(${dacenter})`)
    .attr("d", d3.arc()({
      innerRadius: 105,
      outerRadius: 110,
      startAngle: Math.PI - dayArcInput / 1000 * Math.PI,
      endAngle: dayArcInput / 1000 * Math.PI  - Math.PI
    }))
    .attr("stroke", window.darkmode ? "white" : "black")
    .attr("fill", "blue");
  return svg.node();
}
```

# Solar azimuth angle (saa)

The numbers in the diagram above are “[solar azimuth
angle](https://en.wikipedia.org/wiki/Solar_azimuth_angle#:~:text=horizontal%20angle%20with%20respect%20to%20north)”
(<a href="#saa" id="solarazimuthangle" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar azimuth angle">saa</a>)
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="thousandths of a turn">milliturns</span>
(<a href="#mt" id="milliturn" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="milliturns">₥</a>). At solar noon, the
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a> is 0
<a href="#mt" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="milliturns">₥</a> if the latitude is less than the “solar
[declination](https://en.wikipedia.org/wiki/Declination#:~:text=the%20angular%20distance%20from%20the%20celestial%20equator%20on%20the%20celestial%20sphere)
angle” (<a href="#sda" id="solardeclinationangle" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar declination angle">sda</a>),
as it always is outside the
[tropics](https://en.wikipedia.org/wiki/Tropics#:~:text=the%20regions%20of%20Earth%20surrounding%20the%20equator)
in the [Southern
Hemisphere](https://en.wikipedia.org/wiki/Southern_Hemisphere#:~:text=the%20half%20%28hemisphere%29%20of%20Earth%20that%20is%20south%20of%20the%20equator)
and 500 <a href="#mt" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="milliturns">₥</a> if the latitude is greater than the
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a>, as it always is outside
the tropics in the [Northern
Hemisphere](https://en.wikipedia.org/wiki/Northern_Hemisphere#:~:text=the%20half%20of%20Earth%20that%20is%20north%20of%20the%20equator).
The
[radio](https://observablehq.github.io/framework/inputs/radio#:~:text=allows%20the%20user%20to%20choose%20one%20of%20a%20given%20set%20of%20values)📻input
above controls whether the midpoint of the
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> is 0 or 500
<a href="#mt" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="milliturns">₥</a>. To measure the
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a> during the
[daytime](https://en.wikipedia.org/wiki/Daytime#:~:text=the%20period%20of%20the%20day%20in%20which%20the%20Sun%20is%20above%20the%20local%20horizon%20in%20a%20given%20location),
point a compass🧭at the spot on the horizon below the Sun.

# Solar elevation angle (sea)

During an
[equinox](https://en.wikipedia.org/wiki/Equinox#:~:text=a%20moment%20in%20time%20when%20the%20Sun%20appears%20directly%20above%20the%20equator)
at the Equator, the Sun goes from East to West directly overhead, the
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a> flips like a switch from
0.25 <a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> to 0.75
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> at solar noon, the “[solar elevation
angle](https://en.wikipedia.org/wiki/Solar_zenith_angle#Summary_of_special_angles:~:text=For%20example%2C%20the-,solar,-elevation%20angle%20is)”
(<a href="#sea" id="solarelevationangle" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar elevation angle">sea</a>)
peaks at 0.25 <a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a>, and
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> is 0.5 −
sin(<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a>) × (0.25 −
<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a>). To obtain the
<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a>, we can use the height (h)
of a vertical rod on a level surface and the length (L) of its shadow:
<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a> = atan2(h, L).

# Inverse trigonometric functions

In addition to determining the
<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a>, the
[atan2](https://en.wikipedia.org/wiki/Atan2#:~:text=function%20atan2%20is-,the%202%2Dargument%20arctangent,-.%20By%20definition%2C)
function can also be used to calculate
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a>, as shown in
<a href="#eq-astjing" class="quarto-xref">Equation 39</a>, where
<a href="#j" id="jing" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> is a latitude measured in turns called
[jīng](https://en.wikipedia.org/wiki/Meridian_arc#Full_meridian_(polar_perimeter):~:text=The%20polar%20Earth%27s%20circumference%20is%20simply%20four%20times%20quarter%20meridian)
(<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a>). In
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, [inverse
trigonometric](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions#:~:text=obtain%20an%20angle%20from%20any%20of%20the%20angle%27s%20trigonometric%20ratios)
functions like
[atan2](https://en.wikipedia.org/wiki/Atan2#:~:text=function%20atan2%20is-,the%202%2Dargument%20arctangent,-.%20By%20definition%2C)
yield <a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> as opposed to
<a href="#rad" class="tool" data-bs-toggle="tooltip"
data-bs-title="radians">rad</a>. At the Equator
(<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> = 0), the latitude is zero and
<a href="#eq-astjing" class="quarto-xref">Equation 39</a> simplifies to
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> = 0.5 +
atan2(-sin(<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a>)cos(<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a>),
sin(<a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a>)).

<div id="equationgroup15" class="equationgroup">

<span id="eq-astjing">
$$
\text{ast} = 0.5 + \text{atan2}\\\\\left(
\begin{aligned}
& \text{-sin(saa)cos(sea),} \\
& \text{sin(sea)cos(j) } - \\
& \text{cos(saa)cos(sea)sin(j)}
\end{aligned}
\right)
 \qquad(39)$$
</span>

<span id="eq-extremes">
$$
\text{ast} =
\begin{cases}
\text{saa} & \text{j} = 0.25 \\
0.5 + \text{atan2(-sin(saa)cos(sea), sin(sea))} & \text{j} = 0 \\
(1.5 - \text{saa}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 1 & \text{j} = -0.25
\end{cases}
 \qquad(40)$$
</span>

</div>

At the North Pole (<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> = 0.25), the latitude is 0.25
<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> and
<a href="#eq-astjing" class="quarto-xref">Equation 39</a> simplifies to
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> =
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a>. At the South Pole
(<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> = -0.25), the latitude is -0.25
<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> and
<a href="#eq-astjing" class="quarto-xref">Equation 39</a> simplifies to
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> = 0.5 −
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a> before solar noon or
<a href="#ast" class="tool" data-bs-toggle="tooltip"
data-bs-title="apparent solar time">ast</a> = 1.5 −
<a href="#saa" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar azimuth angle">saa</a> after solar noon. In between
the Equator and the South or North Pole (-0.25 \<
<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> \< 0 ∨ 0 \<
<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a> \< 0.25), we should use Equation
<a href="#eq-ast" class="quarto-xref">23</a>,
<a href="#eq-astjing" class="quarto-xref">39</a>, or
<a href="#eq-astsha" class="quarto-xref">41</a>.

Unlike <a href="#eq-astjing" class="quarto-xref">Equation 39</a>,
<a href="#eq-astsha" class="quarto-xref">Equation 41</a> requires a
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a>. Whereas latitude is the
angle from the Equator in the [geographic coordinate
system](https://en.wikipedia.org/wiki/Geographic_coordinate_system#:~:text=a%20spherical%20or%20geodetic%20coordinate%20system%20for%20measuring%20and%20communicating%20positions%20directly%20on%20Earth%20as%20latitude%20and%20longitude),
declination is the angle from the [celestial
equator](https://en.wikipedia.org/wiki/Celestial_equator) in the
[equatorial coordinate
system](https://en.wikipedia.org/wiki/Equatorial_coordinate_system#:~:text=a%20celestial%20coordinate%20system%20widely%20used%20to%20specify%20the%20positions%20of%20celestial%20objects).
For simplicity, we can use the harmonic model in
<a href="#eq-eot" class="quarto-xref">Equation 26</a>, with a separate
set of fitted coefficients, for both the
<a href="#eot" class="tool" data-bs-toggle="tooltip"
data-bs-title="equation of time">eot</a> and
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a>. The line plot below
shows <a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angles">sda</a> over the course of a
year.

<div id="equationgroup18" class="equationgroup">

<span id="eq-astsha">
$$
\text{ast} = 0.5 + \text{arccos}\\\\\left(\dfrac{\text{sin(sea)} - \text{sin(j)sin(sda)}}{\text{cos(j)cos(sda)}}\right) \times
\begin{cases}
\text{-}1 & 0 \le \text{saa} \< 0.5 \\
1 & 0.5 \le \text{saa} \< 1
\end{cases}
 \qquad(41)$$
</span>

<span id="eq-sda">
$$\begin{split}
\text{sda} & = \text{a}\_0 \\
& + \text{a}\_1 \times \text{cos(toy)} \\
& + \text{a}\_2 \times \text{sin(toy)} \\
& + \text{a}\_3 \times \text{cos(2} \times \text{toy)} \\
& + \text{a}\_4 \times \text{sin(2} \times \text{toy)}
\end{split} \qquad(42)$$
</span>

</div>

``` {ojs}
//| echo: false
//| label: sdaplot
// https://observablehq.com/@mcmcclur/plot-for-mathematicians
{
  await whenVisible("sdaplot");
  let w = 800;
  let h = 0.625 * w;
  let sdaMt = (day) => getSda(day) * 1000;
  let samples = build_samples(
    sdaMt, 0, 365, { N: 150 }
  );
  // Locate the equinoxes (zeros) and solstices (max and min) of the fitted model
  let days = d3.range(0, 365, 0.01);
  let north = d3.greatest(days, sdaMt);
  let south = d3.least(days, sdaMt);
  let zeros = days.filter((d) => sdaMt(d) <= 0 && sdaMt(d + 0.01) > 0 ||
    sdaMt(d) >= 0 && sdaMt(d + 0.01) < 0);
  let northward = zeros.find((d) => d < north);
  let southward = zeros.find((d) => d > north && d < south);
  let events = [
    {doy: northward, name: "Northward equinox", dx: 15, dy: -12, anchor: "start"},
    {doy: north, name: "Northern solstice", dx: 36, dy: 0, anchor: "start"},
    {doy: southward, name: "Southward equinox", dx: -15, dy: -12, anchor: "end"},
    {doy: south, name: "Southern solstice", dx: -36, dy: 0, anchor: "end"}
  ].map((e) => ({...e, sda: sdaMt(e.doy)}));
  let plot = Plot.plot({
    ariaDescription: "Line chart of the solar declination angle in milliturns over a year, with dots marking the northward equinox, northern solstice, southward equinox, and southern solstice",
    marginLeft: 60,
    marginTop: 30,
    marginBottom: 30,
    width: w,
    height: h,
    style: "font-size:19;",
    y: {label: "Solar declination angle (mt)"},
    x: {label: "Day of year", ticks: [50, 100, 150, 200, 250, 300, 350]},
    marks: [
      Plot.line(samples, {
        strokeWidth: 4,
        stroke: "steelblue",
        tip: true
      }),
      Plot.ruleX([0]),
      Plot.ruleY([0]),
      Plot.axisX({y: 0, ticks: [50, 100, 150, 200, 250, 300, 350]}),
      Plot.axisY({ x: 0 }),
      Plot.dot(events, {x: "doy", y: "sda", r: 6, fill: "currentColor"}),
      ...events.map((e) => Plot.text([e], {
        x: "doy",
        y: "sda",
        text: (d) => `${d.name}`,
        dx: e.dx,
        dy: e.dy,
        textAnchor: e.anchor,
        fontSize: 16
      }))
    ]
  });
  return plot;
}
```

# Equinoxes and solstices

# Equinoxes and solstices

# Equinoxes and solstices

In the line plot above, [zero
crossings](https://en.wikipedia.org/wiki/Zero_crossing#:~:text=a%20point%20where%20the%20sign%20of%20a%20mathematical%20function%20changes)
are
[equinoxes](https://en.wikipedia.org/wiki/Equinox#:~:text=a%20moment%20in%20time%20when%20the%20Sun%20appears%20directly%20above%20the%20equator%2C%20rather%20than%20to%20its%20north%20or%20south)
and [stationary
points](https://en.wikipedia.org/wiki/Stationary_point#:~:text=a%20point%20on%20the%20graph%20of%20the%20function%20where%20the%20function%27s%20derivative%20is%20zero)
are
[solstices](https://en.wikipedia.org/wiki/Solstice#:~:text=the%20time%20when%20the%20Sun%20reaches%20its%20most%20northerly%20or%20southerly%20sun%20path%20relative%20to%20the%20celestial%20equator%20on%20the%20celestial%20sphere).
From the northward to the southward equinox, the
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a> is positive and every
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> in the Northern Hemisphere is
longer than the <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> at the Equator, which is longer
than every <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> in the Southern Hemisphere. The
opposite is true from the southward to the northward equinox.

## Latitudinal hemisphere populations

## Latitudinal hemisphere populations

## Latitudinal hemisphere populations

The chart below splits the [Socioeconomic Data and Applications
Center](https://www.earthdata.nasa.gov/centers/sedac-daac) population
data into two bars representing the Northern and Southern Hemispheres
and then further divides each bar by
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offset. Nearly 7
billion out of a total of almost 8 billion people live in the Northern
Hemisphere and therefore experience the longest
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> of the year at the [northern
solstice](https://en.wikipedia.org/wiki/June_solstice#:~:text=In%20the%20Northern%20Hemisphere%2C%20the%20June%20solstice%20is%20the%20summer%20solstice%20%28the%20day%20with%20the%20longest%20period%20of%20daylight%29%2C%20while%20in%20the%20Southern%20Hemisphere%20it%20is%20the%20winter%20solstice%20%28the%20day%20with%20the%20shortest%20period%20of%20daylight%29).

``` {ojs}
//| echo: false
//| label: hemipoptoggles
//| class: togs
// https://observablehq.com/@mattdzugan/population-by-time-zone-creating-a-dataset
viewof sortParamsHemi = Inputs.form([
  Inputs.toggle({ label: "Sort ascending" }),
  Inputs.toggle({ label: "Sort by offset" }),
  ])
```

``` {ojs}
//| echo: false
//| label: hemipopstackedbar
//| class: stackedbar
{
  await whenVisible("hemipopstackedbar");
  return Plot.plot({
    ariaDescription: "Stacked bar chart of the populations of the Northern and Southern Hemispheres, each divided by UTC offset",
    width: Math.min(width, 1000),
    height: 86 + Math.min(width / 25, 20),
    marginTop: 6,
    marginBottom: 50,
    style: `overflow: visible;font-size:${15 + Math.min(width / 90, 11)}px;`,
    color: {scheme: "RdBu", className: "barPlotLegend"},
    marginLeft: 90 + Math.min(width / 100, 20),
    y: { label: null },
    x: { grid: true, label: "Population (billions)", labelOffset: 40 + Math.min(width / 90, 22), transform: d => d},
    marks: [
      Plot.barX(sortedPopHemi, {x: "Population", y: "Hemisphere", fill: "Offset", stroke: "black", tip: true }),
    ]
  });
}
```

The top range input below picks the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> that we will turn into a
<a href="#toy" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of year">toy</a> and then pass to our
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a> model. The two range
inputs beneath the <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> input choose the geographic
coordinates needed to find the sunrise and sunset
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a>. While the sunrise and sunset
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a> rely on all three range inputs, the
<a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> depends on the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> and latitude but not on longitude:
${selectedSunset.toFixed(3)} − ${selectedSunrise.toFixed(3)} =
${parseFloat(daytimeDuration.toFixed(3))}.

<div id="equationgroup18" class="equationgroup">

<span id="eq-lawdiff">
sunset − sunrise = law   (43)
</span>

<span id="eq-lah">
lah = arccos(max (-1, min (1, x)))   (44)
</span>

<span id="eq-lahx">
$$\text{x} = \dfrac{\text{sin(-0.002314)} - \text{sin(j)sin(sda)}}{\text{cos(j)cos(sda)}} \qquad(45)$$
</span>

</div>

<a href="#eq-lah" class="quarto-xref">Equation 44</a> computes the
<a href="#lah" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc half">lah</a> from the latitude
(<a href="#j" class="tool" data-bs-toggle="tooltip"
data-bs-title="jīng">j</a>) and the
<a href="#sda" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar declination angle">sda</a>. At sunrise and sunset,
the center of the Sun is about 0.002314
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> (0.833 degrees) below the horizon, because
the atmosphere bends sunlight and the top edge of the Sun appears before
its center, so <a href="#eq-lah" class="quarto-xref">Equation 44</a>
puts a <a href="#sea" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar elevation angle">sea</a> of -0.002314
<a href="#t" class="tool" data-bs-toggle="tooltip"
data-bs-title="turns">t</a> into the arccos part of
<a href="#eq-astsha" class="quarto-xref">Equation 41</a>. Limiting the
fraction to the range from -1 to 1 makes the
<a href="#lah" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc half">lah</a> 0 during a polar night and 0.5
during a polar day.

``` {ojs}
//| echo: false
//| label: doyinput
//| class: slider
viewof doyInput = Inputs.range([0, 365], {label: "Day of year", value: 183, step: 1})
```

``` {ojs}
//| echo: false
//| label: latinput
//| class: slider
viewof latInput = Inputs.range([-250, 250], {label: "Latitude", value: 0, step: 1})
```

``` {ojs}
//| echo: false
//| label: loninput1
//| class: slider
Inputs.bind(Inputs.range([0, 1000], {label: "Longitude", value: 500, step: 1}), viewof lonInput)
```

In the equation above, the sunset
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> is the
[minuend](https://en.wiktionary.org/wiki/minuend#:~:text=A%20number%20or%20quantity%20from%20which%20another%20is%20to%20be%20subtracted),
the sunrise <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> is the
[subtrahend](https://en.wikipedia.org/wiki/Subtraction#:~:text=number%20being%20subtracted),
and the <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> is the
[difference](https://en.wikipedia.org/wiki/Subtraction#Notation_and_terminology:~:text=The%20result%20is%20the%20difference):
sunset − sunrise = <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a>. If we replace the sunset
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> with the current
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> and the sunrise
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> with the sunset
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>, the difference will no longer be
the <a href="#law" class="tool" data-bs-toggle="tooltip"
data-bs-title="light arc whole">law</a> but rather the time until sunset
if it is negative or since sunset if it is positive:
${selectedCurrent.toFixed(3)} = ${selectedSunset.toFixed(3)}
<span class="mono">${selectedDifference \< 0 ? “-” : “+”}</span>
${parseFloat(Math.abs(selectedDifference).toFixed(3))}.

# Current elapsed remaining

In general, the subtrahend is the time of an event such as a
rocket🚀launch and the difference is the negative [remaining
time](https://en.wikipedia.org/wiki/Countdown#:~:text=the%20time%20remaining%20before%20an%20event)
if the minuend is less than the subtrahend or the positive [elapsed
time](https://en.wikipedia.org/wiki/Mission_Elapsed_Time) if the minuend
is greater than the subtrahend. When the minuend is the current time,
the difference acts as a “[T minus (T−)
countdown](https://en.wikipedia.org/wiki/Countdown#:~:text=a%20sequence%20of%20backward%20counting%20to%20indicate%20the%20time%20remaining)”
or “[T plus (T+)
countup](https://en.wikipedia.org/wiki/Countdown#:~:text=After%20a%20launch%2C%20most%20countdown%20clocks%20begin%20to%20show%20Mission%20Elapsed%20Time)”.

<div id="equationgroup19" class="equationgroup">

<span id="eq-difference">
$$\begin{cases}\text{difference}\<0&{\text{if } \text{minuend} \< \text{subtrahend};}\\\text{difference}=0&{\text{if minuend} = \text{subtrahend};}\\\text{difference}\>0&{\text{if minuend}\>\text{subtrahend.}}\end{cases} \qquad(46)$$
</span>

</div>

# Webpage load time

The difference between a minuend and subtrahend is intended to be a
duration, whereas the minuend and subtrahend themselves are supposed to
be <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> that represent [time
points](https://en.wikipedia.org/wiki/Time_point#:~:text=an%20instant%2C%20analogous%20to%20a%20geometrical%20point%20in%20space).
If the minuend is the current
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> and the subtrahend is the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> when this webpage loaded, the
difference will be the duration since this webpage loaded:
${zeroTintHsl()} = ${loadTimeHsl()} + ${elaTimeHsl()}.

# Positive interval tod (pit)

A <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> can be either a “positive interval
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>”
(<a href="#pit" id="positiveintervaltod" class="tool"
data-bs-toggle="tooltip" data-bs-title="positive interval tod">pit</a>)
that counts up the time since the “beginning of day”
(<a href="#bod" id="beginningofday" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of day">bod</a>) or a “negative interval
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a>”
(<a href="#nit" id="negativeintervaltod" class="tool"
data-bs-toggle="tooltip" data-bs-title="negative interval tod">nit</a>)
that counts down the time until the “end of day”
(<a href="#eod" id="endofday" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of day">eod</a>). The difference between a
<a href="#pit" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval tod">pit</a> and an
<a href="#eod" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of day">eod</a> is a
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a>:
<a href="#pit" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval tod">pit</a> −
<a href="#eod" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of day">eod</a> =
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a>. The
<a href="#eod" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of day">eod</a> is equal to one day or
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span>
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>. In
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>, the current Zone
<span class="color0">0</span>
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a> is ${zeroTintHsl()} −
<span class="color0"><span data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span></span> =
${negaTintHsl()}.

# Positive integer doy (pid)

Similarly, a <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> can be either a “positive integer
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>”
(<a href="#pid" id="positiveintegerdoy" class="tool"
data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>) that counts up the
days since the “beginning of year”
(<a href="#boy" id="beginningofyear" class="tool"
data-bs-toggle="tooltip" data-bs-title="beginning of year">boy</a>) or a
“negative integer <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>”
(<a href="#nid" id="negativeintegerdoy" class="tool"
data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>) that counts down
the days until the “end of year”
(<a href="#eoy" id="endofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>) and an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> can be either a “positive
interval <a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a>”
(<a href="#pia" id="positiveintervalada" class="tool"
data-bs-toggle="tooltip" data-bs-title="positive interval ada">pia</a>)
that joins a <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> and
<a href="#pit" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval tod">pit</a> or a “negative interval
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a>”
(<a href="#nia" id="negativeintervalada" class="tool"
data-bs-toggle="tooltip" data-bs-title="negative interval ada">nia</a>)
that links a <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> and
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a>:
<a href="#nia" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval ada">nia</a> =
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> +
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a> =
<a href="#pia" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval ada">pia</a> −
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>.

When a <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> and a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> are in the same equation, we
multiply the <a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> by a conversion factor or divide it
by an inverse conversion factor so that its measurement unit matches
that of the <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>: ${zeroDotyHsl()}.${zeroTpadHsl()} =
${zeroDotyHsl()} + ${zeroTintHsl()} /
<span class="color0"><span data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span></span> =
${nextDotyHsl()} + ${negaTintHsl()} /
<span class="color0"><span data-bs-toggle="tooltip"
data-bs-title="one hundred thousand">10<sup>5</sup></span></span>. If
the subtrahend is an
<a href="#eod" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of day">eod</a>, it disappears after advancing the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> by one day and turning the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> from a
<a href="#pit" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval tod">pit</a> into a
<a href="#nit" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval tod">nit</a>.

# Year of era (yoe)

Likewise, a subtrahend that is an
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> is not displayed as part of a
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> or an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> because it becomes
incorporated into the “year of era”
(<a href="#yoe" id="yearofera" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>): ${zeroYearHsl()} +
${zeroDotyHsl()}.${zeroTpadHsl()} /
<span class="color0">${zeroNdaysInYear}</span> = ${nextYearHsl()} +
${zeroNidHsl()}.${negaTendHsl()} /
<span class="color0">${zeroNdaysInYear}</span>. Essentially, the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> takes up any amount of time that
spills over from the
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> and the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> absorbs any amount of time that does
not fit into the <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>.

The <a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> is like a
[sōzu](https://en.wikipedia.org/wiki/Shishi-odoshi#:~:text=a%20type%20of%20water%20fountain%20used%20in%20Japanese%20gardens),
a Japanese garden fountain that fills until it reaches a tipping point,
empties out, and then begins to fill up again. In this analogy, time
flows like water from the
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregate">ada</a> to the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>, the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> is the total volume of the sōzu, the
<a href="#pia" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval ada">pia</a> is the volume that is
filled with water, and the absolute value of the
<a href="#nia" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval ada">nia</a> is the volume that is
empty: <a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> =
<a href="#pia" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive interval ada">pia</a> −
<a href="#nia" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative interval ada">nia</a>.

<div id="sozu" class="column-margin gif" data-fig-align="center">

<img
src="../../asset/Higashiyama_Botanical_Garden_Shishiodoshi_20170617.gif"
data-fig-alt="A bamboo sōzu at Higashiyama Botanical Garden slowly fills with water, tips forward to empty it, and swings back up to fill again"
loading="lazy" /> <span id="sozulabel"
class="giflabel">[Wikimedia](https://commons.wikimedia.org/wiki/File:Higashiyama_Botanical_Garden_Shishiodoshi_20170617.gif)</span>

</div>

# Time of milliday (tom)

Just as we can divide an
<a href="#ada" class="tool" data-bs-toggle="tooltip"
data-bs-title="annual day aggregates">ada</a> into a
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> and
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="times of day">tod</a>, we can split a
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> into a “milliday of day”
(<a href="#mod" id="millidayofday" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday of day">mod</a>) and a “time of milliday”
(<a href="#tom" id="timeofmilliday" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of milliday">tom</a>):
<a href="#tod" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of day">tod</a> =
<a href="#mod" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday of day">mod</a> × 100 +
<a href="#tom" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of milliday">tom</a>. Multiplying a
<a href="#mod" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday of day">mod</a> by 100 converts it from
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a> to
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>. To distinguish the
<a href="#tom" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of milliday">tom</a> from the
<a href="#mod" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday of day">mod</a>, we can express the first digit
of the <a href="#tom" class="tool" data-bs-toggle="tooltip"
data-bs-title="time of milliday">tom</a> in
<a href="#b9" class="tool" data-bs-toggle="tooltip"
data-bs-title="base9">b9</a> rather than
<a href="#b10" class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</a>: ${zeroTmonHsl()}${zeroTtopHsl()} =
${zeroTmonHsl()} × 100 + ${zeroTtonHsl()} ≈
${zeroTmonHsl()}${decsepHsl()} = ${zeroTmonHsl()} × 100 +
${decsecHsl()}.

# Simulated watch face

The range input below sets the
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offsets">tzo</a> for the watch
[face](https://en.wikipedia.org/wiki/Clock_face#:~:text=displays%20time%20through%20the%20use%20of%20a%20flat%20dial%20with%20reference%20marks)
simulation beneath it. The radio inputs in between the range input and
simulation determine whether the simulated watch face is circular or
rectangular and whether it has 90
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> or 100
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>
[marks](https://en.wikipedia.org/wiki/Hatch_mark#Unit_and_value_marks:~:text=The%20distance%20between%20adjacent%20marks%20is%20one%20unit).
An <a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a> divides evenly into thirds, sixths, or
ninths with <a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>, quarters with
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>, and halves, fifths, or tenths with either
unit.

``` {ojs}
//| echo: false
//| class: slider
//| label: zoneinput
viewof zoneInput = Inputs.range([0, 9], {label: "Zone", value: 5, step: 1})
```

<div class="radiorow">

``` {ojs}
//| echo: false
//| class: radio
//| label: shapeinput
viewof shapeInput = Inputs.radio(new Map([["Circle", true], ["Rectangle", false]]), {label: "Shape", value: true})
```

``` {ojs}
//| echo: false
//| class: radio
//| label: unitinput
viewof unitInput = Inputs.radio(new Map([["90", true], ["100", false]]), {label: "Ticks", value: true})
```

</div>

``` {ojs}
//| echo: false
//| class: watch
//| label: decwatch
// https://observablehq.com/@ldgrp/apple-watch-solar-dial-simulation
decWatch = {
  const circle = shapeInput;                  // true: circle, false: rectangle
  const count = unitInput ? 90 : 100;         // 90 Dec s or 100 cmd per md
  const period = 86400 / count;               // 960 ms per Dec s, 864 ms per cmd
  // long ticks, circle: 0, 15, 30, 45, 60, 75 (90) or 0, 25, 50, 75 (100);
  // rectangle: 15, 30, 60, 75 (90) or 25, 75 (100), skipping each row's start
  const isMajor = d => circle
    ? d % (unitInput ? 15 : 25) === 0
    : d % (unitInput ? 15 : 25) === 0 && d % (count / 2) !== 0;

  const svg = d3.create("svg").style("max-width", "200px");

  let ticks;
  if (circle) {
    const radius = 100;
    svg.attr("viewBox", [-radius, -radius, radius * 2, radius * 2]);

    svg.append("circle")
      .attr("r", radius)
      .style("fill", "rgb(10,34,58)");

    ticks = svg.selectAll(".watch-tick")
      .data(d3.range(0, count))
      .join("line")
        .attr("class", "watch-tick")
        .attr("x1", 0)
        .attr("x2", 0)
        .attr("y1", radius - 5)
        .attr("y2", d => radius - (isMajor(d) ? 16 : 10))
        .attr("stroke-width", 3)
        .attr("stroke-linecap", "round")
        .attr("transform", d => `rotate(${180 + d * 360 / count})`);
  } else {
    const width = 200, height = 125;
    const perRow = count / 2;                 // 45 or 50 ticks per row
    const spacing = 176 / perRow;             // rows ≈ 176 px wide
    const rowY = 50;                          // row centres at y = ±50
    const tickLength = d => isMajor(d) ? 16 : 10;
    const x0 = -((perRow - 1) * spacing) / 2; // centre each row
    svg.attr("viewBox", [-width / 2, -height / 2, width, height]);

    svg.append("rect")
      .attr("x", -width / 2)
      .attr("y", -height / 2)
      .attr("width", width)
      .attr("height", height)
      .style("fill", "rgb(10,34,58)");

    // first half of the ticks above the number, second half below, left to right
    ticks = svg.selectAll(".watch-tick")
      .data(d3.range(0, count))
      .join("line")
        .attr("class", "watch-tick")
        .attr("x1", d => x0 + (d % perRow) * spacing)
        .attr("x2", d => x0 + (d % perRow) * spacing)
        .attr("y1", d => (d < perRow ? -rowY : rowY) - tickLength(d) / 2)
        .attr("y2", d => (d < perRow ? -rowY : rowY) + tickLength(d) / 2)
        .attr("stroke-width", 2)
        .attr("stroke-linecap", "round");
  }

  const label = svg.append("text")
    .attr("y", 32)
    .attr("fill", "white")
    .attr("text-anchor", "middle")
    .attr("font-family", "Helvetica, Arial, sans-serif")
    .attr("font-weight", 600)
    .attr("font-size", "90px")
    .style("font-variant-numeric", "tabular-nums");

  while (true) {
    // ms since midnight in the selected Dec zone (1 zone = 1 dd = 8 640 000 ms)
    const ms = (Date.now() + zoneInput * 8640000) % 86400000;
    const millidays = ms / 86400;                        // 86 400 ms per milliday
    const tick = Math.floor((millidays % 1) * count);    // Dec s 0–89 or cmd 0–99

    label.text(String(Math.floor(millidays)).padStart(3, "0"));
    ticks.attr("stroke", d => (d > tick ? "#555" : "white"));

    yield svg.node();
    await Promises.delay(period - (ms % period));        // next Dec s or cmd
  }
}
```

The “Ticks” radio input above refers to the tick marks on the simulated
watch face above and how many times the simulated watch ticks per
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a>
(<a href="#hq" id="hectoquotidecidie" class="tool"
data-bs-toggle="tooltip" data-bs-title="10³ quotidie">Mq</a>). I used
the [`librosa`](https://librosa.org) [Python](https://www.python.org)
[library](https://en.wikipedia.org/wiki/Library_%28computing%29#:~:text=a%20collection%20of%20resources%20that%20can%20be%20used%20during%20software%20development)
to determine that the
[tempo](https://en.wikipedia.org/wiki/Tempo#:~:text=pace%20of%20a%20given%20composition)
of the <span class="color88by100">1988</span> song “[Don’t Worry, Be
Happy](https://en.wikipedia.org/wiki/Don%27t_Worry,_Be_Happy#:~:text=a%201988%20song%20by%20Bobby%20McFerrin)”
is <span class="tool" data-bs-toggle="tooltip"
data-bs-title="approximately">~</span>100.566
<a href="#hq" class="tool" data-bs-toggle="tooltip"
data-bs-title="10³ quotidie">Mq</a> or <span class="tool"
data-bs-toggle="tooltip" data-bs-title="approximately">~</span>1.00566
per <a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a>
(<a href="#per" id="perbeat" class="tool" data-bs-toggle="tooltip"
data-bs-title="perbeat">p</a>). Whereas
<a href="#hq" class="tool" data-bs-toggle="tooltip"
data-bs-title="10³ quotidie">Mq</a> and
<a href="#per" class="tool" data-bs-toggle="tooltip"
data-bs-title="perbeat">p</a> measure
[rates](https://en.wikipedia.org/wiki/Rate_%28mathematics%29#:~:text=the%20denominator%20is%20a%20time%20duration),
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a> and
<a href="#b" class="tool" data-bs-toggle="tooltip"
data-bs-title="beats">b</a> measure
[durations](https://en.wikipedia.org/wiki/Duration#:~:text=amount%20of%20time%20elapsed%20between%20two%20events).

# French decimal time

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> is not the first system to
use [decimal time](https://en.wikipedia.org/wiki/Decimal_time#France).
During the [French
Revolution](https://en.wikipedia.org/wiki/French_Revolution), decimal
time was mandatory for French public records for 197 days
(<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>), from
<span class="color94by100">1794</span>+<span class="color205by365">205</span>
to
<span class="color95by100">1795</span>+<span class="color037by365">037</span>.
On
<span class="color98by100">1998</span>+<span class="color236by365">236</span>,
the Swatch corporation announced [Swatch Internet
Time](https://en.wikipedia.org/wiki/Swatch_Internet_Time), which divides
the day into 1000 “.beats” (a Swatch .beat is 1
<a href="#md" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday">md</a>, whereas a beat is 1
<a href="#cmd" class="tool" data-bs-toggle="tooltip"
data-bs-title="beat">bd</a>), only has one time zone, and is displayed
by <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> as
<a href="#mod" class="tool" data-bs-toggle="tooltip"
data-bs-title="milliday of day">mod</a>−<span class="color1by24">β</span>.

# Next

The next article in the [Dec section](../../dec) of my [site](../..)
shows how we can combine [Dec dates](../../dec/date) and times into [Dec
snaps](../../dec/snap)🫰, which are analogous to the [combined date and
time
representations](https://en.wikipedia.org/wiki/ISO_8601#Combined_date_and_time_representations)
in the [ISO
8601](https://en.wikipedia.org/wiki/ISO_8601#:~:text=an%20international%20standard%20covering%20the%20worldwide%20exchange%20and%20communication%20of%20date%20and%20time%2Drelated%20data)
international standard for dates and times. The final article in the Dec
section demonstrates how
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates, times, and
snaps🫰can be paired up to express [time
intervals](https://en.wikipedia.org/wiki/ISO_8601#Time_intervals:~:text=the%20intervening%20time%20between%20two%20time%20points)
called <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> [spans](../../dec/span)🌈.

<div class="timenav">

<svg width="829.6875" xmlns="http://www.w3.org/2000/svg" xlink="http://www.w3.org/1999/xlink" class="flowchart decnav-svg" viewbox="0 0 829.6875 94" role="graphics-document document" aria-roledescription="flowchart-v2" height="94">

<style>.decnav-svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;fill:#333;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}.decnav-svg .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}.decnav-svg .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}.decnav-svg .error-icon{fill:#552222;}.decnav-svg .error-text{fill:#552222;stroke:#552222;}.decnav-svg .edge-thickness-normal{stroke-width:1px;}.decnav-svg .edge-thickness-thick{stroke-width:3.5px;}.decnav-svg .edge-pattern-solid{stroke-dasharray:0;}.decnav-svg .edge-thickness-invisible{stroke-width:0;fill:none;}.decnav-svg .edge-pattern-dashed{stroke-dasharray:3;}.decnav-svg .edge-pattern-dotted{stroke-dasharray:2;}.decnav-svg .marker{fill:#333333;stroke:#333333;}.decnav-svg .marker.cross{stroke:#333333;}.decnav-svg svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;}.decnav-svg p{margin:0;}.decnav-svg .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#333;}.decnav-svg .cluster-label text{fill:#333;}.decnav-svg .cluster-label span{color:#333;}.decnav-svg .cluster-label span p{background-color:transparent;}.decnav-svg .label text,.decnav-svg span{fill:#333;color:#333;}.decnav-svg .node rect,.decnav-svg .node circle,.decnav-svg .node ellipse,.decnav-svg .node polygon,.decnav-svg .node path{fill:#ECECFF;stroke:#9370DB;stroke-width:1px;}.decnav-svg .rough-node .label text,.decnav-svg .node .label text,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-anchor:middle;}.decnav-svg .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}.decnav-svg .rough-node .label,.decnav-svg .node .label,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-align:center;}.decnav-svg .node.clickable{cursor:pointer;}.decnav-svg .root .anchor path{fill:#333333!important;stroke-width:0;stroke:#333333;}.decnav-svg .arrowheadPath{fill:#333333;}.decnav-svg .edgePath .path{stroke:#333333;stroke-width:2.0px;}.decnav-svg .flowchart-link{stroke:#333333;fill:none;}.decnav-svg .edgeLabel{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .edgeLabel p{background-color:rgba(232,232,232, 0.8);}.decnav-svg .edgeLabel rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .labelBkg{background-color:rgba(232, 232, 232, 0.5);}.decnav-svg .cluster rect{fill:#ffffde;stroke:#aaaa33;stroke-width:1px;}.decnav-svg .cluster text{fill:#333;}.decnav-svg .cluster span{color:#333;}.decnav-svg div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(80, 100%, 96.2745098039%);border:1px solid #aaaa33;border-radius:2px;pointer-events:none;z-index:100;}.decnav-svg .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#333;}.decnav-svg rect.text{fill:none;stroke-width:0;}.decnav-svg .icon-shape,.decnav-svg .image-shape{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .icon-shape p,.decnav-svg .image-shape p{background-color:rgba(232,232,232, 0.8);padding:2px;}.decnav-svg .icon-shape rect,.decnav-svg .image-shape rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}.decnav-svg .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}.decnav-svg :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style>

<g><marker id="mermaid-1789795887597_flowchart-v2-pointEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-pointStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="4.5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 5 L 10 10 L 10 0 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-circleEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="11" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789795887597_flowchart-v2-circleStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="-1" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789795887597_flowchart-v2-crossEnd" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="12" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789795887597_flowchart-v2-crossStart" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="-1" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path d="M120.922,47L125.089,47C129.255,47,137.589,47,145.255,47C152.922,47,159.922,47,163.422,47L166.922,47" id="L_A_B_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_B_0" data-points="W3sieCI6MTIwLjkyMTg3NSwieSI6NDd9LHsieCI6MTQ1LjkyMTg3NSwieSI6NDd9LHsieCI6MTcwLjkyMTg3NSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M295.703,47L299.87,47C304.036,47,312.37,47,320.036,47C327.703,47,334.703,47,338.203,47L341.703,47" id="L_B_C_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_C_0" data-points="W3sieCI6Mjk1LjcwMzEyNSwieSI6NDd9LHsieCI6MzIwLjcwMzEyNSwieSI6NDd9LHsieCI6MzQ1LjcwMzEyNSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M471.531,47L475.698,47C479.865,47,488.198,47,495.865,47C503.531,47,510.531,47,514.031,47L517.531,47" id="L_C_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_C_D_0" data-points="W3sieCI6NDcxLjUzMTI1LCJ5Ijo0N30seyJ4Ijo0OTYuNTMxMjUsInkiOjQ3fSx7IngiOjUyMS41MzEyNSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path><path d="M646.609,47L650.776,47C654.943,47,663.276,47,670.943,47C678.609,47,685.609,47,689.109,47L692.609,47" id="L_D_E_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_D_E_0" data-points="W3sieCI6NjQ2LjYwOTM3NSwieSI6NDd9LHsieCI6NjcxLjYwOTM3NSwieSI6NDd9LHsieCI6Njk2LjYwOTM3NSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789795887597_flowchart-v2-pointEnd)"></path></g><g class="edgeLabels"><g class="edgeLabel"><g class="label" data-id="L_A_B_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_B_C_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_C_D_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_D_E_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g></g><g class="nodes"><a href="/dec" class="decnav-link no-external"><g class="node default" id="flowchart-A-0" transform="translate(64.4609375, 47)"><rect class="basic label-container" style="" x="-56.4609375" y="-39" width="112.921875" height="78"></rect><g class="label" style="" transform="translate(-26.4609375, -24)"><rect></rect><foreignobject width="52.921875" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

Dec
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/date" class="decnav-link no-external"><g class="node default" id="flowchart-B-1" transform="translate(233.3125, 47)"><rect class="basic label-container" style="" x="-62.390625" y="-39" width="124.78125" height="78"></rect><g class="label" style="" transform="translate(-32.390625, -24)"><rect></rect><foreignobject width="64.78125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

date
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/time" class="decnav-link no-external"><g class="node default" id="flowchart-C-2" transform="translate(408.6171875, 47)"><rect class="basic label-container" style="" x="-62.9140625" y="-39" width="125.828125" height="78"></rect><g class="label" style="" transform="translate(-32.9140625, -24)"><rect></rect><foreignobject width="65.828125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

time
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/snap" class="decnav-link no-external"><g class="node default" id="flowchart-D-3" transform="translate(584.0703125, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

snap
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/span" class="decnav-link no-external"><g class="node default" id="flowchart-E-4" transform="translate(759.1484375, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

span
</p>

</span>

</div>

</foreignobject></g></g></a></g></g></g>
</svg>

</div>

Please spread the good word about
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> using the citation
information at the bottom of this article. You may also want to cite the
Observable notebooks that I adapted into the clock🕓, bar📊chart, map🗺️,
and daylight☀️plot visualizations in this article or the 2014 blog post
which proposed a system of 20 decimal time zones, each 5
<a href="#cd" class="tool" data-bs-toggle="tooltip"
data-bs-title="centidays">cd</a> wide, based on the [Greenwich
Meridian](https://en.wikipedia.org/wiki/Prime_meridian_(Greenwich)#:~:text=a%20geographical%20reference%20line%20that%20passes%20through%20the%20Royal%20Observatory%2C%20Greenwich%2C%20in%20London%2C%20England):

- [Pearson, Tom](https://www.2x2.graphics). <u>2013</u><u>+124</u>.
  “Simple D3 clock.” ${decYear}+${decDate}.
  <https://observablehq.com/@d3/simple-clock>.
- [Heyen, Frank](https://fheyen.github.io). <u>2021</u><u>+246</u>.
  “BarChart Clock.” ${decYear}+${decDate}.
  <https://observablehq.com/@fheyen/barchart-clock>.
- [Johnson, Ian](https://enjalot.github.io). <u>2021</u><u>+090</u>.
  “Draggable World Map Coordinates Input.” ${decYear}+${decDate}.
  <https://observablehq.com/@enjalot/draggable-world-map-coordinates-input>.
- [Bridges, Dan](https://www.danbridges.org). <u>2021</u><u>+311</u>.
  “Visualizing Seasonal Daylight.” ${decYear}+${decDate}.
  <https://observablehq.com/@dbridges/visualizing-seasonal-daylight>.
- [Clements, John](https://www.brinckerhoff.org).
  <u>2014</u><u>+091</u>, “Decimal Time Zones.” ${decYear}+${decDate}.
  <https://www.brinckerhoff.org/blog/2014/05/31/decimal-time-zones>.

# Cite

Of the [bibliography
file](https://quarto.org/docs/authoring/citations#bibliography-files)
[formats](https://pandoc.org/MANUAL.html#specifying-bibliographic-data)
supported by [Quarto](https://quarto.org), I recommend
[yaml](https://en.wikipedia.org/wiki/YAML#:~:text=a%20human%2Dreadable%20data%20serialization%20language).
The yaml bibliography file shown below contains [bibliographic
records](https://en.wikipedia.org/wiki/Bibliographic_record#:~:text=contains%20the%20data%20elements%20necessary%20to%20help%20users%20identify%20and%20retrieve%20that%20resource)
([metadata](https://en.wikipedia.org/wiki/Metadata#:~:text=the%20title%2C%20author%2C%20and%20publication%20date%20of%20a%20book%20are%20metadata%20about%20the%20book))
about the article you are currently reading and the article entitled
[<span class="mono under">`chrono`</span>-Compatible Low-Level Date
Algorithms](https://howardhinnant.github.io/date_algorithms) in which
[Howard Hinnant](https://howardhinnant.github.io) (2021+185) describes
the algorithms underlying Dec dates.

<div class="code-with-filename">

**ref.yml**

``` yml
references:
- id: hinnant2021date
  author:
    - family: Hinnant
      given: Howard
  title: [<code>chrono</code>]{.nocase}-Compatible Low-Level Date Algorithms
  url: https://howardhinnant.github.io/date_algorithms
  issued:
    literal: 2021+185
- id: laptev2026time
  author:
    - family: Laptev
      given: Martin
  title: Declock
  url: https://maptv.github.io/dec/time
  issued:
    literal: 2026+285
```

</div>

Quarto configuration files, such as `_quarto.yml` and `_metadata.yml`,
are written in yaml. Quarto input files, including Quarto markdown,
[Jupyter](https://jupyter.org) notebook,
[markdown](https://quarto.org/docs/authoring/markdown-basics), and
specially formatted [script
files](https://quarto.org/docs/computations/render-scripts), can start
with a [yaml
header](https://quarto.org/docs/authoring/front-matter.html). Therefore,
we could put the metadata above directly into a Quarto configuration or
input file rather than into a bibliography file.

As an alternative to yaml, I suggest the
[BibTeX](https://en.wikipedia.org/wiki/BibTeX#:~:text=a%20bibliographic%20flat%2Dfile%20database%20file%20format)
format. The BibTeX bibliography file below can be used by Quarto equally
as well as the yaml bibliography file above. Regardless of the
bibliography file format we choose, Quarto configuration and input files
require that we store the
[path](https://en.wikipedia.org/wiki/Path_(computing)#:~:text=a%20string%20that%20uniquely%20identifies%20an%20item%20in%20a%20hierarchical%20file%20system)
to our bibliography file, or our list of bibliography file paths, in
yaml format.

<div class="code-with-filename">

**ref.bib**

``` bib
@misc{hinnant2021date,
  author = "Howard Hinnant",
  title = "\texttt{chrono}-Compatible Low-Level Date Algorithms",
  url = "https://howardhinnant.github.io/date_algorithms",
  year = 2021+185
}
@misc{laptev2026time,
  author = "Martin Laptev",
  title = "Declock",
  url = "https://maptv.github.io/dec/time",
  year = 2026+285
}
```

</div>

In addition to storing metadata in a bibliography file, we can keep
instructions regarding how to style citations and references in a
[Citation Style
Language](https://quarto.org/docs/authoring/citations#sec-citations-style)
(csl) file. If we do not provide a csl file, Quarto will follow the
[Chicago Manual of Style](https://chicagomanualofstyle.org) when
processing parenthetical citations: (Hinnant 2021+185), narrative
citations: (2021+185), and references:

[Hinnant, Howard](https://howardhinnant.github.io). <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="September 1, 2021">2021+185</span>. *`chrono`-Compatible
Low-Level Date Algorithms*.
<https://howardhinnant.github.io/date_algorithms.html>.

When provided with
[`nature.csl`](https://github.com/citation-style-language/styles/blob/master/nature.csl),
[`american-medical-association.csl`](https://github.com/citation-style-language/styles/blob/master/american-medical-association.csl),
or a similar csl file, Quarto will produce superscript numeric
citations, which look just like Quarto
[footnotes](https://quarto.org/docs/authoring/markdown-basics#footnotes):
[1]. Unlike Quarto citations, Quarto footnotes do not require any
additional files or configuration. A Quarto output file can have both a
[Footnotes](#footnotes) and [References](#refs) section.

# Glossary

<div id="gloslist" class="column-page-right">

- <a href="#astronomicalunit" id="au">au</a>: astronomical unit, the
  average distance between the Sun and the Earth, 3.74 Mo, 149597870700
  SI meters

- <a href="#beat" id="b">b</a>: beat, 10<sup>5</sup> beats in a day, 10
  beats in an ayut; as a general turn, ƀ, 10<sup>-5</sup> turn (as an
  angle, a beat of a circle, 0.0036 degrees, 12.96 arcseconds); as a
  duration, b or bd, 10<sup>-5</sup> day, 864 SI milliseconds; b is also
  the 10<sup>-5</sup> prefix, and B the 10<sup>5</sup> prefix

  - <a href="#millibeat" id="mb">mb</a>: millibeat, a thousandth of a
    beat, 10<sup>-8</sup> day, 864 SI microseconds

- <a href="#beatpercentiday" id="bpc">bpc</a>: a musical or heart beat
  per centiday, a tenth of a beat per milliday, 0.0<span class="tool"
  data-bs-toggle="tooltip" data-bs-title="base9 digit 6">♄</span> beats
  per minute (bp′), 100 beats per day

- <a href="#beatpermilliday" id="bpm">bpm</a>: a musical or heart beat
  per milliday, ten beats per centiday, 0.<span class="tool"
  data-bs-toggle="tooltip" data-bs-title="base9 digit 6">♄</span> beats
  per minute (bp′), 1000 beats per day

- <a href="#bodymassindex" id="bmi">BMI</a>: body mass index, Mg of body
  mass divided by height in zem squared (Mg/z²)

- <span id="bimester">B</span>: bimester, two lunar months, 59 or 60
  days, a sixth of a lunar year; uppercase like other groups of days,
  and unlike B, the 10<sup>5</sup> prefix, which has no day form

- <a href="#base6" id="b6">b6</a>: base6, senary, 6 digits written as
  counting rods, 𝍠 𝍮 𝍯 𝍰 𝍱 𝍭, whose number of horizontal strokes is the
  value of the digit; the first digit of a minute or second counts tens
  of minutes or seconds

- <a href="#base9" id="b9">b9</a>: base9, nonary, 9 digits written as
  the astronomical symbols of the Sun and the eight planets, ☉ ☿ ♀ ♁ ♂ ♃
  ♄ ♅ ♆; the first digit after a tod with seconds appended counts tens
  of seconds

- <a href="#base10" id="b10">b10</a>: base10, decimal, the digits 0 to 9

- <a href="#base24" id="b24">b24</a>: base24, 24 digits written as the
  lowercase Greek letters α to ω; counts sid after a number of seconds
  or heh after a UTC offset

- <a href="#base25" id="b25">b25</a>: base25, pentavigesimal, 25 digits
  written as Ogham letters; zero-based digits run from the Ogham space
  mark (<span class="ogham"> </span>) for 0 through ᚁ (Beith) for 1 to ᚘ
  (Ifin) for 24, and one-based digits put ᚙ (Eamhancholl) for 25 in
  place of the space mark; counts hours

- <a href="#taur" id="c">o</a>: taur, 𝜏*r*, o for orthodrome, a full
  circle; 10<sup>5</sup> Mz, 40000 kilometers, nearly the circumference
  of the Earth, roughly the product of 𝜏 and the radius of the Earth,
  approximately the dividend of the surface area and the diameter of the
  Earth

  - <a href="#gigataur" id="Gc">No</a>: 10<sup>9</sup> taur
  - <a href="#kilotaur" id="kc">Mo</a>: 10<sup>3</sup> taur,
    10<sup>8</sup> Mz
  - <a href="#millitaur" id="mc">mo</a>: millitaur, *m*𝜏*r*, a
    thousandth of a taur, 100 Mz, 40 kilometers
  - <a href="#squaremillitaur" id="mc2">mo²</a>: square millitaur, 10000
    square Mz, 625 square miles, 1600 square SI kilometers
  - <a href="#microtaur" id="uc">ho</a>: 10<sup>-6</sup> taur, *h*𝜏*r*,
    100 zem, 40 meters
  - <a href="#nanotaur" id="nc">no</a>: 10<sup>-9</sup> taur, *n*𝜏*r*,
    100 mz, 1 xz, 4 centimeters
  - <a href="#cubicnanotaur" id="nc3">no³</a>: cubic 10<sup>-9</sup>
    taur, *n*𝜏*r*³, 1 xz³

- <a href="#day" id="d">d</a>: day, a tenth of a dek, a seventh of a
  week, a fifth of a pentaday, 10 xd, 24 heh, 25 hours, 100 centidays,
  1000 millidays, 1440 bem, 1500 minutes, 10<sup>4</sup> ayut, 86400 SI
  seconds, 90000 seconds, 10<sup>5</sup> beats; the letter q (the
  quotidie) flipped vertically

  - <a href="#dayofxun" id="dox">doX</a>: day of dek
  - <a href="#dayofpentaday" id="dop">doP</a>: day of pentaday
  - <a href="#dayofmonth" id="dom">do🝱</a>: day of month
  - do🝱<sub>♀</sub>: Decyther day of month, 0 to 28 in Venusian short
    months or 0 to 29 in Venusian long months
  - <a href="#dayofweek" id="dow">doW</a>: day of week
  - <a href="#dayofyear" id="doy">doy</a>: day of year, X \* 10 + doX
    - <a href="#daylightsavingtime" id="dst">dst</a>: daylight saving
      time
    - <a href="#dstinitdoy" id="did">did</a>: dst initiation doy, the
      last doy before dst
    - <a href="#dstexpdoy" id="ded">ded</a>: dst expiration doy, the
      first doy after dst
  - <a href="#positiveintegerdoy" id="pid">pid</a>: positive integer day
    of year, days elapsed since the beginning of the year, 0 to 364 or
    365
  - <a href="#negativeintegerdoy" id="nid">nid</a>: negative integer day
    of year, pid − syl, -365 or -366 to -1, the negative of the days
    left in the year
  - <a href="#mixedintegerdoy" id="mid">mid</a>: mixed integer day of
    year, an nid rewritten with negative leading digits (marked by a
    vinculum) and a positive last digit or two
  - <a href="#dayofera" id="doe">doe</a>: day of era, days since the Dec
    epoch
  - <a href="#epochaldayaggregate" id="eda">eda</a>: epochal day
    aggregate, doe + tod, days since the Dec epoch including the time of
    day
  - <a href="#edadifferencedifference" id="edd">edd</a>: eda difference
    difference, an eda minus a difference, used to recover the year and
    ada of a past event
  - <a href="#annualdayaggregate" id="ada">ada</a>: annual day
    aggregate, doy + tod
  - <a href="#positiveintervalada" id="pia">pia</a>: positive interval
    ada, the time since the start of the current year, equal to the ada
  - <a href="#negativeintervalada" id="nia">nia</a>: negative interval
    ada, pia − syl, the negative of the time until the start of the next
    year
  - <a href="#dayofquadricentennial" id="doq">doQ</a>: day of
    quadricentennial, days since the start of the current Gregorian
    quadricentennial, 0 to 146096
  - <a href="#dayofhexadecimester" id="dohvenus">doh<sub>♀</sub></a>:
    Decyther day of hexadecimester, days since the start of the current
    467-day Decyther hexadecimester, doe <span class="hyphen">−⌊</span>
    467, 0 to 466
  - <a href="#dayofhectoday" id="dobaekil">doC</a>: day of hect, doy
    <span class="hyphen">−⌊</span> 100, the percent of a hect that has
    elapsed
  - <a href="#dayofbimester" id="dob">doB</a>: day of bimester, 0 to 58
    in common bimesters or 0 to 59 in leap bimesters
  - doB<sub>♀</sub>: Decyther day of bimester, 0 to 57 in antes and the
    post of Q<sub>♀</sub>oh<sub>♀</sub> 2 or 0 to 58 in the other posts
  - <a href="#dayoftricennium" id="dot">doﾵ</a>: day of tricennium, days
    since the start of the current 30-year lunar cycle, 0 to 10630
  - <a href="#dayofquadrimester" id="doqvenus">doq<sub>♀</sub></a>:
    Decyther day of quadrimester, days since the beginning of a Decyther
    quadrimester, 0 to 115 or 116
  - <a href="#beginningofquadrimester" id="boq">boq<sub>♀</sub></a>:
    beginning of quadrimester, the pid of Doq<sub>♀</sub> 0, pid −
    doq<sub>♀</sub>
  - <a href="#quadrimesterofhexadecimester"
    id="qoh">q<sub>♀</sub>oh<sub>♀</sub></a>: quadrimester of
    hexadecimester, zero-based index of a Decyther quadrimester, 0 to 3
  - <a href="#beginningofbimester" id="bob">boB</a>: beginning of
    bimester, the pid of DoB 0, pid − doB
  - <a href="#beginningofmonth" id="bom">bo🝱</a>: beginning of month,
    the pid of the day before the first day of the month, pid − do🝱
  - <a href="#monthofhexadecimester" id="mohvenus">🝱oh<sub>♀</sub></a>:
    Decyther month of hexadecimester, zero-based index of a Venusian
    month, 0 to 15
  - <a href="#beginningofweek" id="bow">boW</a>: beginning of week, the
    pid of DoW 0, pid − doW
  - <a href="#beginningofyear" id="boy">boy</a>: beginning of year,
    midnight at the start of Day 0
  - <a href="#beginningofera" id="boe">boe</a>: beginning of era,
    midnight at the start of Day 0 of Year 0
  - <a href="#beginningofhexadecimester" id="boh">boh</a>: beginning of
    hexadecimester, the start of Doh<sub>♀</sub> 0 and of the first ante
    in a Decyther hexadecimester
  - <a href="#endofyear" id="eoy">eoy</a>: end of year, midnight at the
    end of Day 364 or 365
  - <a href="#Juliandaynumber" id="jdn">JDN</a>: Julian day number, days
    since the start of the Julian period; increments at noon UTC
  - <a href="#lunarintercalationdifference" id="lid">lid</a>: lunar
    intercalation difference, a lunar nid that only resets after lunar
    leap years, -1063 to -1
  - <a href="#venusianextracalationdifference" id="ved">ved</a>:
    Venusian extracalation difference, days until the end of
    Doh<sub>♀</sub> 349, the last day of the one-day-shorter
    Q<sub>♀</sub>oh<sub>♀</sub> 2, Bimester 5, and 🝱oh<sub>♀</sub> 11,
    (doh<sub>♀</sub> + 117) <span class="hyphen">−⌊</span> 467 − 467,
    -467 to -1
  - <a href="#misalignedunitdifference" id="mud">mud</a>: misaligned
    unit difference, pid − do🝱 − doW
  - <a href="#deciday" id="dd">xd</a>: 10<sup>-1</sup> day, a tenth of a
    day, 2.4 heh, 2.5 hours, 144 bem, 150 minutes
  - <a href="#centiday" id="cd">cd</a>: centiday, a hundredth of a day,
    0.24 heh, 0.25 hours, 14.4 bem, 15 minutes
  - <a href="#milliday" id="md">md</a>: milliday, a thousandth of a day,
    1.44 bem, 1.5 minutes, 90 seconds
  - <a href="#decimilliday" id="dmd">ad</a>: ayut, 10<sup>-4</sup> day,
    10 beats, 8640 SI milliseconds
  - <a href="#centimilliday" id="cmd">bd</a>: beat, 10<sup>-5</sup> day,
    864 SI milliseconds
  - <a href="#microday" id="ud">hd</a>: 10<sup>-6</sup> day, 86.4 SI
    milliseconds
  - <a href="#nanoday" id="nd">nd</a>: 10<sup>-9</sup> day, 86.4 SI
    microseconds

- <a href="#decmeasurementsystem" id="dec">Đ</a>: Dec measurement
  system; D with a stroke, which marked abbreviations of words
  containing the letter d in Medieval Latin; can be pronounced like the
  English word “the” or the Spanish word “de”; portmanteaus such as
  Decalendar and Decolor keep the letters Dec

- <a href="#degree" id="deg">°</a>: degree, 1/360 turns, 180/𝜋 or 360/𝜏
  radians

  - <a href="#compassdegree" id="cdeg">c°</a>: compass degree
  - <a href="#greenwichdegrees" id="gdeg">g°</a>: Greenwich degree, a
    longitude in degrees East (positive) or West (negative) of the
    Greenwich meridian, -180 to 180
  - <a href="#huedegree" id="hdeg">h°</a>: hue degree
  - <a href="#degreecelsius" id="degc">°C</a>: degree Celsius, the unit
    of temperature on the Celsius scale, which Dec does not redefine

- <a href="#egg" id="e">e</a>: egg, the weight or volume of 1 xz³ of
  water, 1000 grains or drops, 2 ounces, 64 SI grams or milliliters, a
  sixteenth of a quart

  - <span id="tablespoon">tablespoon</span>: tablespoon, half an ounce,
    250 grains or drops, 16 SI grams or milliliters
  - <span id="cup">cup</span>: cup, 4 eggs, 8 ounces, 4000 grains or
    drops, 256 SI grams or milliliters
  - <span id="pound">pound</span>: pound, 16 ounces of mass, 8000
    grains, half a kebigram, 512 SI grams; with the pint, the only pair
    of units that separates mass from volume
  - <span id="pint">pint</span>: pint, 16 ounces of volume, 8000 drops,
    half a quart, 512 SI milliliters; the volume counterpart of the
    pound
  - <span id="quart">quart</span>: quart, also called a kebigram or a
    kilotad, 2 pounds or pints, 16 eggs, 16000 grains or drops, 1024 SI
    grams or milliliters; the three names are synonyms, like grain and
    drop
  - <span id="gallon">gallon</span>: gallon, 4 quarts, 64 eggs, 64000
    grains or drops, 4096 SI grams or milliliters

- <a href="#equationoftime" id="eot">eot</a>: equation of time, ast −
  mst as a function of toy, about -9.8 to 11.4 millidays

- <a href="#cubit" id="ell">ℓ</a>: ell, cubit, 10/9 zem

- <a href="#gutta" id="g">g</a>: drop (gutta in Latin) or grain (granum
  in Latin), 64 SI microliters or 64 SI milligrams

  - <span id="smidgen">smidgen</span>: smidgen, 2 grains or drops, a
    thirty-second of a teaspoon, 0.128 SI grams or milliliters
  - <span id="pinch">pinch</span>: pinch, 4 grains or drops, a sixteenth
    of a teaspoon, 0.256 SI grams or milliliters
  - <span id="dash">dash</span>: dash, 8 grains or drops, an eighth of a
    teaspoon, 0.512 SI grams or milliliters
  - <span id="tad">tad</span>: tad, 16 grains or drops, a quarter
    teaspoon, a thousandth of a quart (a kilotad is a quart), 1.024 SI
    grams or milliliters
  - <span id="barspoon">barspoon</span>: barspoon, 32 grains or drops,
    half a teaspoon, 2.048 SI grams or milliliters
  - <span id="teaspoon">teaspoon</span>: teaspoon, 64 grains or drops,
    the weight or volume of (4 cz)³ of water, 4.096 SI grams or
    milliliters
  - <a href="#kilograin" id="kg">Mg</a>: 10<sup>3</sup> grains or drops,
    1 egg, 64 SI grams or 64 SI milliliters
  - <a href="#megagrain" id="Mg">Hg</a>: 10<sup>6</sup> grains or drops,
    1 keg, 64 SI kilograms or 64 SI liters

- <a href="#hectoday" id="baekil">C</a>: hect, a Dec season, 10 dek, one
  hundred days; C is Ȼ, 10<sup>2</sup> turns in general, without its
  stroke, and the Roman numeral C (centum); formerly written H and,
  before that, ﾲ, the halfwidth Hangul letter pieup (U+FFB2), which
  looks like a capital H with a line at the bottom and was inspired by
  Baek-il (백일), the Korean celebration of the first 100 days of a
  baby’s life, whose first letter is pieup (ㅂ), and 百日宴 (bǎi rì
  yàn), the Chinese banquet for the same occasion; bǎi (百) is the
  Pinyin form of the Chinese character for one hundred

  - <a href="#positiveintegerhectoday" id="pibaekil">piC</a>: positive
    integer hect, ⌊pid / 100⌋, 0 to 3
  - <a href="#negativeintegerhectoday" id="nibaekil">niC</a>: negative
    integer hect, ⌊nid / 100⌋, -4 to -1

- <a href="#dechour" id="h">🝮</a>: hour, the alchemical symbol for hour
  (U+1F76E), a twenty-fifth of a day, 40 millidays, 60 minutes, 3600
  seconds, 0.96 heh, 57.6 bem; written as one b25 digit; as a general
  turn, 🝮̵, a twenty-fifth of a turn, 4 cent, 40 mil

  - <a href="#hehour" id="heh">heh</a>: Hipparchian equinoctial hour, a
    twenty-fourth of a day, 41.<span class="tool"
    data-bs-toggle="tooltip" data-bs-title="base9 digit 6">♄</span>
    millidays, 25/24 hours, 60 bem, 3600 SI seconds; as a turn, a
    twenty-fourth of a turn, 15 degrees

- <a href="#hexadecimal" id="hex">hex</a>: hexadecimal, base 16

- <a href="#huesaturationlightness" id="hsl">HSL</a>: hue saturation
  lightness

- <a href="#huesaturationvalue" id="hsv">HSV</a>: hue saturation value

- <a href="#inch" id="i">i</a>: inch, a sixteenth of a zem, 25
  millimeters

- <a href="#internationalorganizationforstandardization" id="iso">ISO</a>:
  [International Organization for
  Standardization](https://en.wikipedia.org/wiki/International_Organization_for_Standardization),
  the body behind ISO 8601 dates such as 1970-01-01 (ISO month date) and
  1970-W01-4 (ISO week date)

- <a href="#jing" id="j">j</a>: jīng (经), a full circle around the
  Earth moving North or South through both Poles, a measure of latitude;
  short for 经圈 (jīngquān), “meridian circle,” to emphasize a full
  circle rather than a meridian, which can be a half circle; an
  uppercase “J” without a serif is a vertical line drawn from top to
  bottom, like a jīng running from the North Pole to the South Pole,
  with a curve at the bottom where the jīng turns to come back up the
  other side of the Earth; although not the same as the jīng in Běijīng
  (北京) and Nánjīng (南京), jīng (经) is related to North (Běi) and
  South (Nán); on a loom, 经 is the warp, the threads that run
  lengthwise

  - <a href="#decijing" id="dj">xj</a>: 10<sup>-1</sup> jīng (经)
  - <a href="#millijing" id="mj">mj</a>: millijīng, a thousandth of a
    jīng (经)

- <a href="#line" id="l">a</a>: ayut, from ayuta (अयुत), the Sanskrit for
  10<sup>4</sup>; 10<sup>-4</sup> day (ad), 10 beats; as a general turn,
  ⱥ, 10<sup>-4</sup> turn, a tenth of a mil; A, the 10<sup>4</sup>
  prefix, recalls ayuta and arba or arbaʿa, four in Hebrew and Arabic,
  for the four zeros of 10<sup>4</sup>

- <a href="#lightyear" id="ly">ly</a>: light year, the distance light
  travels in 365.25 days, 23651826181452 Mz, about 0.23652 No

- <a href="#decminute" id="m">′</a>: minute, a fifteen-hundredth of a
  day, a sixtieth of an hour, 60 seconds, 0.<span class="tool"
  data-bs-toggle="tooltip" data-bs-title="base9 digit 6">♄</span>
  millidays, 0.96 bem, 57.6 SI seconds; written as one b6 digit followed
  by one b10 digit; the prime (′) can be a minute of time or of a
  coordinate; as a general turn, ′̵, a prime with a stroke, a
  fifteen-hundredth of a turn, 60 sec

  - <a href="#birunianequinoctialminute" id="bem">bem</a>: Birunian
    equinoctial minute, a sixtieth of a heh, a fourteen-hundred-fortieth
    of a day, 0.<span class="tool" data-bs-toggle="tooltip"
    data-bs-title="base9 digit 6">♄</span><span class="tool"
    data-bs-toggle="tooltip" data-bs-title="base24 digit 6">η</span>
    millidays, 25/24 minutes, 60 SI seconds

- <a href="#pentaday" id="p">⬠</a>: pentaday, a group of five days, half
  a dek, a pent of days; symbolized by a pentagon (⬠), which has five
  sides; ⬠ is ⬠̸, five turns in general, without its stroke

  - <a href="#pentadayofxun" id="pox">PoX</a>: pentaday of dek, 0 for
    DoX 0 to 4 and 1 for DoX 5 to 9
  - <a href="#pentadayofbimester" id="pob">PoB</a>: pentaday of
    bimester, ⌊doB / 5⌋, 0 to 11
  - <a href="#pentadayinterquintilerange" id="pir">Pir</a>: pentaday
    interquintile range, DoP 1 to 3, the three days between two lim
  - <a href="#liminalinterconnectingmargin" id="lim">lim</a>: liminal
    interconnecting margin, the pair of days between two Pir, DoP 4 and
    the following DoP 0

- <a href="#multiplicativeinversepair" id="mip">mip</a>: multiplicative
  inverse pair, two units whose product is 1, such as b and p, d and q,
  or md and Mq, or v and ʌ

- <span id="month">🝱</span>: month, a Gregorian calendar month, 28 to 31
  days; the alchemical symbol for month (U+1F771), because a month is
  not a fixed number of days

- <a href="#nationaloceanicandatmosphericadministration"
  id="noaa">NOAA</a>: [National Oceanic and Atmospheric
  Administration](https://www.noaa.gov), source of the General Solar
  Position Calculations document

- <a href="#orthodromemeter" id="om" class="mono">ॐ</a>: om, orthodrome
  meter, Xz, 10 zem, 4 SI meters, about a ten-millionth of an
  orthodrome; the Devanagari om (U+0950); a ten-millionth of a turn is ꝁ

- <a href="#perbeat" id="per">p</a>: perbeat, the inverse of a beat,
  1/beat, once per beat, every beat, 10<sup>5</sup> quotidie (Bq); as a
  general inverse turn, ꝑ, 10<sup>5</sup> inverse turns; the strokes are
  left off when beats (b) and perbeats (p) are compared as period and
  frequency

- <a href="#parallaxmicroturn" id="parmic">parmic</a>: parallax
  microturn, the distance at which 1 astronomical unit spans a
  microturn, 3.74 No / 𝜏, about 595.239 Ho or 2.51667 light years

- <a href="#quotidie" id="q">q</a>: quotidie (Latin for daily), once per
  day, the inverse of a day, 10<sup>-5</sup> perbeat; the letter q can
  be flipped vertically to produce d, the day

  - <a href="#hectoquotidecidie" id="hq">Mq</a>: 1000 quotidie, once per
    milliday, a hundredth of a perbeat

- <span id="quadricentennial">Q</span>: quadricentennial, 400 years,
  146097 days, 20871 weeks, after which the Gregorian calendar repeats;
  uppercase like other groups of days, and unlike q, the quotidie

- <a href="#rose" id="r">r</a>: compass rose, a full **r**otation along
  the horizon, 360 compass degrees

  - <a href="#solarazimuthangle" id="saa">saa</a>: solar azimuth angle,
    the direction of the Sun along the horizon measured clockwise from
    North
  - <a href="#millirose" id="mr">mr</a>: compass millirose, a thousandth
    of a **r**otation along the horizon, 0.36 compass degrees

- <a href="#radian" id="rad">rad</a>: radian, 1/𝜏 turns, 360/𝜏 degrees,
  1/𝜋 turns, 180/𝜋 degrees

- <a href="#redgreenblue" id="rgb">RGB</a>: red green blue

- <a href="#second" id="s">s</a>: second, a sixtieth of a minute, 1/90
  millidays, 10/9 beats, 1 second = 0.96 SI seconds; as a general turn,
  sec, ꟍ, a ninety-thousandth of a turn

  - <a href="#decasecond" id="decasec">Xs</a>: 10 seconds, 1/9
    millidays, 9.6 SI seconds
  - <a href="#decisecond" id="ds">xs</a>: 10<sup>-1</sup> second, 1/900
    millidays, 1/9 beats, 96 SI milliseconds
  - <a href="#secondintervaldifference" id="sid">sid</a>: second
    interval difference, 1 SI second − 1 second, 1/24 second, 1/25 SI
    second, 40 SI milliseconds
  - <a href="#sisecond" id="sis">sis</a>: SI second, a sixtieth of a
    bem, 25/24 seconds, 1/86.4 millidays, 1/86400 days

- <a href="#spinorbitinterval" id="soi">soi</a>: spin orbit interval, a
  lunar day, 1.03505 days

  - <a href="#soiofyear" id="soy">soy</a>: soi of year
  - <a href="#soiofbimester" id="sob">soB</a>: soi of bimester

- <a href="#internationalsystemofunits" id="si">SI</a>: [International
  System of
  Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement)

- <a href="#sigram" id="sig">sig</a>: SI gram, a thousandth of an SI
  kilogram, 15.625 grains, 15.625 cubic centizem of water, 1000 SI
  milligrams

  - <a href="#similligram" id="simg">simg</a>: SI milligram, a
    thousandth of an SI gram, 1/64 grain
  - <a href="#sikilogram" id="sikg">sikg</a>: SI kilogram, the base unit
    of mass in the International System of Units, 15.625 Mg, 15625 cubic
    centizem of water, 1000 SI grams

- <a href="#siliter" id="sil">sil</a>: SI liter, a cubic decimeter,
  15625 drops

  - <a href="#similliliter" id="siml">siml</a>: SI milliliter, a cubic
    centimeter, a thousandth of an SI liter, 15.625 drops
  - <a href="#simicroliter" id="siul">siµl</a>: SI microliter, a cubic
    millimeter, a millionth of an SI liter, 0.015625 drops

- <a href="#simeter" id="sim">sim</a>: SI meter, the base unit of length
  in the International System of Units, 2.5 zem, 10 decimeters

  - <a href="#kilometer" id="sikm">sikm</a>: SI kilometer, 1000 SI
    meters, 2500 zem, 2.5 Mz
  - <a href="#decimeter" id="sidm">sidm</a>: SI decimeter, a tenth of an
    SI meter, 25 centizem, a quarter zem, 4 inches
  - <a href="#centimeter" id="sicm">sicm</a>: SI centimeter, a hundredth
    of an SI meter, 2.5 centizem, 0.4 inches

- <a href="#kilometersperhour" id="kmph">sikm/h</a>: SI kilometers per
  hour, 1 sikm/h = 0.625 mv

- <a href="#squaremeter" id="sim2">sim²</a>: square SI meter, 6.25
  square zem

  - <a href="#squarecentimeter" id="sicm2">sicm²</a>: square SI
    centimeter, 6.25 square centizem
  - <a href="#squaredecimeter" id="sidm2">sidm²</a>: square SI
    decimeter, 6.25 xz²
  - <a href="#squarekilometer" id="sikm2">sikm²</a>: square SI
    kilometer, 6.25 Mz²
  - <a href="#cubiccentimeter" id="sicm3">sicm³</a>: cubic SI
    centimeter, 1 SI milliliter, a thousandth of an SI liter, 15.625
    drops

- <a href="#speedoflight" id="sol">sol</a>: speed of light, 647551709.28
  mv, 299792458 sim per sis

- <a href="#speedofsound" id="sos">sos</a>: speed of sound at 15 degrees
  Celsius, 735.048 milliomegar, 326.688 meters per second, 340.3 meters
  per SI second

- <a href="#solardeclinationangle" id="sda">sda</a>: solar declination
  angle, the latitude at which the Sun is directly overhead

- <a href="#solarelevationangle" id="sea">sea</a>: solar elevation
  angle, the angle of the Sun above the horizon, negative when the Sun
  is below the horizon

- <a href="#tau" id="2pi">𝜏</a>: 2𝜋 or approximately 6.2831853

  - <a href="#taudividedby2" id="pi">𝜋</a>: pi, 𝜏/2 or approximately
    3.1415927
  - <a href="#taudividedby900" id="sampi">ϡ</a>: sampi, the Greek
    numeral for 900, 𝜏/900 or approximately 0.0069813 radians, 0.4
    degrees

- <a href="#timeofday" id="tod">tod</a>: time of day

  - <a href="#beginningofday" id="bod">bod</a>: beginning of day,
    midnight at the start of the day, Tod 0
  - <a href="#endofday" id="eod">eod</a>: end of day, midnight at the
    end of the day, 1 day or 10<sup>5</sup> beats after the bod
  - <a href="#positiveintervaltod" id="pit">pit</a>: positive interval
    tod, the time since the start of the current day (previous
    midnight), equal to the tod
  - <a href="#negativeintervaltod" id="nit">nit</a>: negative interval
    tod, pit − 1, the negative of the time until the start of the next
    day (next midnight)
  - <a href="#hourminutesecond" id="hms">hms</a>: hour minute second, a
    tod written as an hod, moh, and sisom triplet
  - <a href="#dailysisecondaggregate" id="dsisa">dsisa</a>: daily SI
    second aggregate, SI seconds since midnight, tod × 86400
  - <a href="#hourlysisecondaggregate" id="hsisa">hsisa</a>: hourly SI
    second aggregate, SI seconds since the top of the hour, dsisa
    <span class="hyphen">−⌊</span> 3600
  - <a href="#hourofday" id="hod">hod</a>: hour of day in heh, ⌊dsisa /
    3600⌋, 0 to 23
  - <a href="#minuteofhour" id="moh">moh</a>: minute of hour in bem,
    ⌊hsisa / 60⌋, 0 to 59
  - <a href="#sisecondofminute" id="sisom">sisom</a>: SI second of
    minute, ⌊hsisa <span class="hyphen">−⌊</span> 60⌋, 0 to 59
  - <a href="#millidayofday" id="mod">mod</a>: milliday of day, ⌊tod ×
    1000⌋, 0 to 999
  - <a href="#timeofmilliday" id="tom">tom</a>: time of milliday, the
    part of a tod left after its mod, tod × 1000
    <span class="hyphen">−⌊</span> 1 millidays, 0 to under 100 beats
  - <a href="#timeintegerlength" id="til">til</a>: time integer length,
    the digit count of a tod or offset written without a decimal
    separator, including leading zeros; its unit is 10<sup>-til</sup>
    days
  - <a href="#secondofmilliday" id="som">som</a>: second of milliday, 0
    to 89
  - <a href="#meansolartime" id="mst">mst</a>: mean solar time, solar
    time based only on longitude and the Zone 0 tod
  - <a href="#apparentsolartime" id="ast">ast</a>: apparent solar time,
    mst + eot(toy), solar time based on the actual position of the Sun
  - <a href="#lightarcwhole" id="law">law</a>: light arc whole, the time
    from sunrise to sunset, 1 − naw, sunset − sunrise
  - <a href="#lightarchalf" id="lah">lah</a>: light arc half, law/2, the
    time from sunrise to solar noon or from solar noon to sunset
  - <a href="#nightarcwhole" id="naw">naw</a>: night arc whole, the time
    from sunset to sunrise, 1 − law
  - <a href="#nightarchalf" id="nah">nah</a>: night arc half, naw/2, the
    time from sunset to solar midnight or from solar midnight to sunrise

- <span id="tricennium">ﾵ</span>: tricennium, a 30-year lunar cycle,
  10631 days; the halfwidth Hangul letter sios (ㅅ, U+FFB5), which
  starts 삽 (sap) and 삼십 (samsip), Korean readings of 卅 (thirty), and
  looks like Λ, the Greek numeral 30

- <a href="#turn" id="t">t</a>: turn, 360 degrees, 𝜏 or 2𝜋 radians; as a
  dimension, shared by quantities measured in turns, such as days (d)
  and omegar (v); the stroke through the symbols of turn multiples and
  submultiples, like the crossbar of t, marks a general turn rather than
  a more specific unit such as a day; multiples are uppercase and
  submultiples lowercase, with or without the stroke; the stroke may be
  dropped when the bare letter is the same unit applied to days (ƀ can
  be written b, and ӿ x, because the beat and the 10<sup>-1</sup> day
  are the ƀ and ӿ of a day) or is not a Dec unit, but not when the bare
  letter is an unrelated Dec unit (ᵽ is never written p, the perbeat),
  and prefixes, as in hd or Mz, have no stroke; one letter serves each
  power of ten, uppercase for the multiple and lowercase for the
  submultiple: X x (10<sup>±1</sup>) C c (10<sup>±2</sup>) M m
  (10<sup>±3</sup>), from Roman numerals; A a (10<sup>±4</sup>, ayuta);
  B b (10<sup>±5</sup>, beat); H h (10<sup>±6</sup>, Huh, hexa,
  hectomyriad); K k (10<sup>±7</sup>, koṭi, kilomyriad); Z z
  (10<sup>±8</sup>, zem); N n (10<sup>±9</sup>, nine, nano)

  - <a href="#inverseturn" id="f" class="big">ꊰ</a>: inverse turn, 1/t,
    also written f; ꊰ is a Yi syllable; the dimension shared by
    quotidie, perbeat, and upsilonr
  - <span id="quet" class="mono">Ꝗ</span>: quet, quettaturn,
    10<sup>30</sup> turns
  - <span id="rot" class="mono">Ɍ</span>: rot, ronnaturn,
    10<sup>27</sup> turns
  - <span id="yotta" class="mono">Ɏ</span>: yotta, yottaturn,
    10<sup>24</sup> turns
  - <span id="zet" class="mono">Z̸</span>: zet, 10<sup>21</sup> turns
  - <span id="exa" class="mono">Ɇ</span>: exa, exaturn, 10<sup>18</sup>
    turns
  - <span id="pet" class="mono">Ᵽ</span>: pet, petaturn, 10<sup>15</sup>
    turns
  - <a href="#ter" id="T" class="mono">Ŧ</a>: ter, 10<sup>12</sup>
    turns, a trillion turns
  - <a href="#gig" id="G" class="mono">Ꞥ</a>: 10<sup>9</sup> turns; N
    for nine zeros
    - <a href="#gibi" id="gib">㎇̵</a>: gibi, gibiturn, 1024 mebi,
      1073741824 turns
  - <a href="#octad" id="O" class="mono">Ƶ</a>: 10<sup>8</sup> turns, a
    myriad myriad; Z for the zem, 10<sup>-8</sup> taur
  - <a href="#crore" id="C" class="mono">Ꝁ</a>: 10<sup>7</sup> turns; K
    for koṭi (कोटि), the Sanskrit crore, and for kilomyriad,
    10<sup>3</sup> × 10<sup>4</sup>
  - <a href="#meg" id="M" class="mono">Ħ</a>: 10<sup>6</sup> turns; H
    for Huh (Ḥeḥ), the Egyptian god whose kneeling figure was the
    hieroglyph for a million, for hexa (six zeros), and for hectomyriad,
    10<sup>2</sup> × 10<sup>4</sup>
    - <a href="#mebi" id="mib">㎆̵</a>: mebi, mebiturn, 1024 kibi,
      1048576 turns
  - <a href="#lakh" id="L" class="mono">Ƀ</a>: 10<sup>5</sup> turns, the
    inverse of ƀ; B for the beat
  - <a href="#myriad" id="myr" class="mono">Ⱥ</a>: 10<sup>4</sup> turns,
    the inverse of ⱥ; A for ayuta (अयुत), the Sanskrit myriad
  - <a href="#kilo" id="k" class="mono">M̸</a>: 10<sup>3</sup> turns; M
    for the Roman numeral M (mille); a M̸ of days is M
    - <a href="#kibi" id="kib">㎅̵</a>: kibi, kibiturn, 1024 turns
  - <a href="#hectoturn" id="hect" class="mono">Ȼ</a>: 10<sup>2</sup>
    turns; C for the Roman numeral C (centum); a Ȼ of days is a hect,
    [C](#baekil)
  - <a href="#decaturn" id="dek" class="mono">Ӿ</a>: 10 turns; X with a
    stroke, for the Roman numeral X; a Ӿ of days is a dek, [X](#x)
  - <a href="#pent" id="pt" class="mono">⬠̸</a>: pent, pentaturn, five
    turns; a pentagon (⬠) with a combining long solidus overlay
    (U+0338); a pent of days is a pentaday, [⬠](#p)
  - <a href="#deciturn" id="dt" class="mono">ӿ</a>: 10<sup>-1</sup>
    turn, 36 degrees, 𝜏/10 or 𝜋/5 radians; the Cyrillic x with a stroke
    (U+04FF)
  - <a href="#centiturn" id="ct" class="mono">ȼ</a>: cent, centiturn, a
    hundredth of a turn, 3.6 degrees, 𝜏/100 or 𝜋/50 radians
  - <a href="#milliturn" id="mt" class="mono">₥</a>: mil, milliturn, a
    thousandth of a turn, 0.36 degrees, 𝜏/1000 or 𝜋/500 radians
  - <a href="#microturn" id="mic" class="mono">ħ</a>: 10<sup>-6</sup>
    turn; h for Huh
  - <a href="#nanoturn" id="n" class="mono">ꞥ</a>: nan, 10<sup>-9</sup>
    turn; n for nine and nano
  - <span id="pic" class="mono">ᵽ</span>: pic, picoturn,
    10<sup>-12</sup> turns
  - <span id="femt" class="mono">ꞙ</span>: femt, femtoturn,
    10<sup>-15</sup> turns
  - <span id="att" class="mono">a̸</span>: att, 10<sup>-18</sup> turns
  - <span id="zept" class="mono">z̸</span>: zept, zeptoturn,
    10<sup>-21</sup> turns
  - <span id="yoct" class="mono">ɏ</span>: yoct, yoctoturn,
    10<sup>-24</sup> turns
  - <span id="ront" class="mono">ɍ</span>: ront, rontoturn,
    10<sup>-27</sup> turns
  - <span id="quect" class="mono">ꝗ</span>: quect, quectoturn,
    10<sup>-30</sup> turns

- <a href="#timezoneoffset" id="tzo">tzo</a>: time zone offset

- <a href="#ounce" id="u">u</a>: ounce (uncia in Latin), half an egg, 2
  tablespoons, a sixteenth of a pound or pint, 500 grains or drops, 32
  SI grams or milliliters

- <a href="#universaltimeoffset" id="uto">uto</a>: universal time
  offset, the offset in xd that turns a Zone 0 tod into Universal Time;
  a tzo is an integer uto

  - <a href="#solartimeoffset" id="sto">sto</a>: solar time offset, any
    offset added to a Zone 0 tod, can be combined with a tod to make a
    tod−sto Dec time; represents a single longitude, whereas a tzo is
    one of the ten single-digit offsets of the Dec time zones

- <a href="#coordinateduniversaltime" id="utc">UTC</a>: [Coordinated
  Universal
  Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time)

- <a href="#unitedstates" id="us">US</a>: [United
  States](https://en.wikipedia.org/wiki/Imperial_and_US_customary_measurement_systems)

- <a href="#universaltime" id="ut">UT</a>: [Universal
  Time](https://en.wikipedia.org/wiki/Universal_Time#:~:text=a%20time%20standard%20based%20on%20Earth%27s%20rotation),
  a time standard based on the rotation of the Earth

- <a href="#omegar" id="v">v</a>: omegar, ωr, 1000 mph, 1000 miles per
  hour, 1.6 megameters per hour, 0.<span class="tool"
  data-bs-toggle="tooltip" data-bs-title="base9 digit 4">♂</span>
  kilometers per second, roughly 1.36 times the speed of sound

  - <a href="#kiloomegar" id="kv">Mv</a>: 10<sup>3</sup> omegar, *M*ωr,
    1.<span class="tool" data-bs-toggle="tooltip"
    data-bs-title="base9 digit 6">♄</span> gigameters per hour,
    0.4<span class="tool" data-bs-toggle="tooltip"
    data-bs-title="base9 digits 5 and 6">♃♄</span> megameters per
    second, approximately 0.1544% of the speed of light
  - <a href="#milliomegar" id="mv">mv</a>: milliomegar, mωr, 1 mph, 1
    mile per hour, 1.6 kilometers per hour, 0.<span class="tool"
    data-bs-toggle="tooltip" data-bs-title="base9 digit 4">♂</span>
    meters per second, 1 zem per beat, approximately 0.136% of the speed
    of sound

- <a href="#upsilonr" id="ur">ʌ</a>: upsilonr, the inverse of an omegar,
  1/v, d/o, b/Mz, a unit of slowness; **upsi**lonr is symbolized by an
  **upsi**de-down v (ʌ); the letter ʊ is called [Latin
  upsilon](https://en.wikipedia.org/wiki/Latin_upsilon#:~:text=called%20Latin%20upsilon%20or%20sometimes%20inverted%20omega)
  or [**upsi**de-down
  omega](https://en.wiktionary.org/wiki/%E2%84%A7#:~:text=An-,upside%2Ddown%20omega,-or%20ohm%20sign);
  using the International Phonetic Alphabet, the English pronunciation
  of
  “[up](https://en.wiktionary.org/wiki/up#Pronunciation:~:29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8Cp%CC%9A%5D&text=%29%3A%20/-,%CA%8Cp,-/%2C%20%5B%CA%8C%CA%94p)”
  can be written as ʌp

- <span id="week">W</span>: week, 7 days; uppercase like other groups of
  days

- <a href="#wei" id="w">w</a>: wěi (纬), parallel, a full circle around
  the Earth moving East or West at the same latitude, a measure of
  longitude; short for 纬圈 (wěiquān), “latitude circle”; can be thought
  of as a measure of the **w**idth of a jīng on **E**arth; “w” is
  written from left to right, like a wěi running from **W**est to
  **E**ast across a map, starts the word “width,” as in the width of a
  map, and is one of the widest letters in proportional fonts; on a
  loom, 纬 is the weft, the threads that run crosswise

  - <a href="#deciwei" id="dw">xw</a>: 10<sup>-1</sup> wěi (纬), a tenth
    of a parallel
  - <a href="#milliwei" id="mw">mw</a>: milliwěi, a thousandth of a wěi
    (纬), a thousandth of a parallel
  - <a href="#microwei" id="uw">hw</a>: 10<sup>-6</sup> wěi (纬), a
    millionth of a parallel

- <a href="#octave" id="chroma">ꭓ</a>: octave, a twofold change in
  frequency; going up one octave multiplies the frequency by 2, going
  down one octave multiplies the frequency by 0.5, and ꭓ (Latin chi,
  U+AB53) looks like the multiplication sign and like chi (χ), the first
  letter in chroma

  - <a href="#decioctave" id="do">xꭓ</a>: 10<sup>-1</sup> octave

- <a href="#xun" id="x">X</a>: dek, a group of ten days, 2 pentadays; X
  is Ӿ, ten turns in general, without its stroke, and is reminiscent of
  xún (旬), the Chinese ten-day week, and the Roman numeral X

  - <a href="#positiveintegerxun" id="pix">piX</a>: positive integer
    dek, ⌊pid / 10⌋, 0 to 36
  - <a href="#negativeintegerxun" id="nix">niX</a>: negative integer
    dek, ⌊nid / 10⌋, -37 to -1
  - <a href="#mixedintegerxun" id="mix">miX</a>: mixed integer dek, the
    first two digits of an niC mid: a negative niC digit under a
    vinculum followed by the dek elapsed in that hect, which together
    equal an niX, e.g. 2̄3 = -20 + 3 = -17
  - <a href="#xuninterdecilerange" id="xir">Xir</a>: dek interdecile
    range, DoX 1 to 8, the days between DoX 0 and 9

- <a href="#year" id="y">y</a>: year

  - <span id="decamillennium">Ay</span>: 10<sup>4</sup> years; the
    digits of a year number count 10<sup>4</sup> years (Ay), millennia
    (My), centuries (Cy), decades (Xy), and years (y): AMCXy
  - <a href="#milliyear" id="my">my</a>: milliyear, a thousandth of a
    year
  - <a href="#yearofera" id="yoe">yoe</a>: year of era, integer years
    since the Dec epoch
  - <a href="#epochalyearaggregate" id="eya">eya</a>: epochal year
    aggregate, yoe + toy, years since the Dec epoch including the
    fraction of the current year
  - <a href="#timeofyear" id="toy">toy</a>: time of year, the fraction
    of the year that has elapsed, eya <span class="hyphen">−⌊</span> 1,
    ada / syl
  - <a href="#yearmonthday" id="ymd">y🝱d</a>: year month day, a
    Gregorian calendar date triplet
  - <a href="#solaryearlength" id="syl">syl</a>: solar year length, 365
    or 366 days, pid − nid
  - <a href="#lunaryearlength" id="lyl">lyl</a>: lunar year length, 354
    or 355 days
  - <a href="#commonerayear" id="cey">cey</a>: common era year, an ISO
    8601 (Gregorian calendar) year number
  - <a href="#quadricentennialofera" id="qoe">Qoe</a>: quadricentennial
    of era, quadricentennials since the Dec epoch
  - <a href="#yearofquadricentennial" id="yoq">yoQ</a>: year of
    quadricentennial, years since the start of the current
    quadricentennial, 0 to 399
  - <a href="#yearoftricennium" id="yot">yoﾵ</a>: year of tricennium,
    lunar years since the start of the current 30-year lunar cycle, 0 to
    29
  - <a href="#monthofyear" id="moy">🝱oy</a>: month of year, zero-based,
    🝱oy 0 is March
  - <a href="#weekofyear" id="woy">Woy</a>: week of year, (boydoW + boW)
    / 7, 0 to 53, where boydoW (beginning of year day of week) is the
    doW of Day 0
  - <a href="#weekofmonth" id="wom">Wo🝱</a>: week of month

- <a href="#zoneequatorialmeter" id="z">z</a>: zem, zone equatorial
  meter, 4 decimeters, 16 inches, 10<sup>-8</sup> taur, so z is also the
  10<sup>-8</sup> prefix (zo = z); as a general turn, ƶ, 10<sup>-8</sup>
  turn

  - <a href="#squarekilozem" id="kz2">Mz²</a>: square Mz, a million
    square zem, 16 hectares, 1600 ares, 40 acres, 0.16 square
    kilometers, 0.0625 square miles
  - <a href="#baizem" id="bzem" class="mono">Cz</a>: 100 zem, 1 ho, 40
    meters
  - <a href="#kilozem" id="kz">Mz</a>: 1000 zem, 400 meters, a quarter
    mile
  - <a href="#squarezem" id="z2">z²</a>: square zem, 16 square
    decimeters, 1.<span class="tool" data-bs-toggle="tooltip"
    data-bs-title="base9 digit 7">♅</span> square feet, 256 square
    inches
  - <a href="#squarecentizem" id="cz2">cz²</a>: square centizem, a
    ten-thousandth of a square zem, 16 square millimeters
  - <a href="#squaredecazem" id="Dz2">Xz²</a>: square Xz, 16 square
    meters, 19.75 square yards, 100 square zem
  - <a href="#cubiczem" id="z3">z³</a>: cubic zem, 1 keg, the weight or
    volume of a cubic zem of water, 64 SI kilograms or liters, 1000
    eggs, a million grains or drops, half a barrel
    - <span id="ton">ton</span>: ton, 16 kegs, 1000 quarts, 16 Hg, 1024
      SI kilograms or liters
  - <a href="#cubicdecizem" id="dz3">xz³</a>: cubic xz, 1000 drops, 64
    SI milliliters, 2 ounces, 1 egg
  - <a href="#cubiccentizem" id="cz3">cz³</a>: cubic centizem, 1 drop,
    64 SI microliters
  - <a href="#decizem" id="dz">xz</a>: 10<sup>-1</sup> zem, 4
    centimeters
  - <a href="#centizem" id="cz">cz</a>: centizem, a hundredth of a zem,
    4 millimeters
  - <a href="#millizem" id="mz">mz</a>: millizem, a thousandth of a zem,
    0.4 millimeters

</div>

<script src="/asset/glossary.js"></script>

``` {ojs}
//| echo: false
//| output: false
function unix2dote(unix, zone, offset = 719468) {
  return [(unix ?? Date.now()) / 86400000 + (
    zone = zone ?? -Math.round(
      (new Date).getTimezoneOffset() / 144)
    ) / 10 + offset, zone]
}
function unix2dote1(unix, zone, offset = 719468) {
  return [
    (unix ?? Date.now()) / 86400000
    + (zone = zone ?? (10 - Math.round(
        (new Date).getTimezoneOffset() / 144)) % 10
      ) / 10 + offset, zone]
}
function dote2date(dote, zone = 0) {
  const cote = Math.floor((
      dote >= 0 ? dote
      : dote - 146096
    ) / 146097),
  dotc = dote - cote * 146097,
  yotc = Math.floor((dotc
    - Math.floor(dotc / 1460)
    + Math.floor(dotc / 36524)
    - Math.floor(dotc / 146096)
  ) / 365);
  return [
    yotc + cote * 400,
    dotc - (yotc * 365
      + Math.floor(yotc / 4)
      - Math.floor(yotc / 100)
  ), zone]}
function dec2b9(x, len = 2) {
  x = x.toString().padStart(len, "0")
  return astro[x[0]] + x.slice(1)
}
astro = ({
  0: "☉", // Sun
  1: "☿", // Mercury
  2: "♀", // Venus
  3: "♁", // Earth
  4: "♂", // Mars
  5: "♃", // Jupiter
  6: "♄", // Saturn
  7: "♅", // Uranus
  8: "♆"  // Neptune
});
function tick2b9b24(tick) {
  // tick counts sids (1/24 Dec s, 1/25 SI s) since midnight; returns
  // [tod, b9 + sec, sid] trimmed like the fractional part of a decimal
  const sid = tick % 24,
  sec = Math.floor(tick / 24) % 10,
  dec = Math.floor(tick / 240) % 9,
  tod = Math.floor(tick / 2160).toString().padStart(3, "0");
  return dec || sec || sid
    ? [tod, astro[dec] + (sec || sid ? sec : ""), sid ? sid2b24(sid) : ""]
    : [tod.replace(/(?<=.)0+$/, ""), "", ""]
}
function unix2b9b24(unix) {
  return tick2b9b24(Math.floor(
    ((unix ?? Date.now()) % 86400000 + 86400000) % 86400000 / 40)).join("")
}
function tod2b9b24(tod) {
  // tod is a fraction of a day (0.37530 → "375♀7"); whole days wrap away.
  // The b9 digit is recomputed rather than swapped for the dmd digit,
  // since dmd counts tenths of a md and b9 counts ninths. The 1e-6 sid
  // absorbs float error (0.3753 * 2160000 = 810647.99…), like sis2arr.
  return tick2b9b24(Math.floor((tod % 1 + 1) % 1 * 2160000 + 1e-6)).join("")
}
function tod2b9(tod) {
  // Like tod2b9b24, but stops at the second (0.3753 → "375♀7"),
  // rounding down any leftover sids instead of adding a b24 digit.
  return tick2b9b24(Math.floor((tod % 1 + 1) % 1 * 90000 + 1e-6) * 24)
    .slice(0, 2).join("")
}
function b9b10pad(b9b10) {
  // Pads a tod2b9 string to its full width: "375" → "375☉0". A b9 glyph
  // must follow all 3 decimal digits, as tick2b9b24 only trims a tod that
  // has none, and the second digit is only read after it. A b24 sid is
  // rejected rather than silently dropped (use b9b24pad for those).
  const match = b9b10.match(/^(?:(\d{3})([☉☿♀♁♂♃♄♅♆])\s*(\d)?|(\d{1,3}))$/u);
  if (!match) throw new RangeError(`not a b9b10 tod: ${b9b10}`);
  const [, full, dec = "☉", sec = "0", trimmed] = match,
  tod = full ?? trimmed;
  return tod.padEnd(3, "0") + dec + sec
}
function b9b24pad(b9b24) {
  const [, tod, dec = "☉", sec = "0", sid = "α"] = b9b24.match(
    /^(\d{1,3})([☉☿♀♁♂♃♄♅♆])?\s*(\d)?([α-ω])?$/u);
  return tod.padEnd(3, "0") + dec + sec + sid
}
function sis2arr(sis) {
  const sid = Math.floor(Math.abs(sis) * 25 + 1e-9);
  return [
    Math.floor(sid / 24) * (sis < 0 ? -1 : 1),
    sid
  ]
}
function sid2b24(sid) {
  return "αβγδεζηθικλμνξοπρστυφχψω"[sid % 24]
}
function getEot(day) {
  const gamma = 2 * Math.PI * day / 365
    return (
      0.0011114386869002235 +
      -4.155124400404918    * Math.cos(gamma) +
      -2.9710873225303756   * Math.sin(gamma) +
      -4.635570414590801    * Math.cos(2 * gamma) +
      5.116176940364264     * Math.sin(2 * gamma)
    )
}
function getSda(day) {
  const gamma = 2 * Math.PI * day / 365
    return (
      0.001091553079960761  +
      -0.023117708562197206 * Math.cos(gamma) +
      0.060320423699681706  * Math.sin(gamma) +
      0.0006152631125526081 * Math.cos(2 * gamma) +
      0.0008981745798778195 * Math.sin(2 * gamma)
    )
}
function getSha(latitude, solarDeclinationAngle, solarZenithAngle = 0.252314) {
  const ratio = (
    costau(.252314) - sintau(latitude) * sintau(solarDeclinationAngle)) / (
    costau(latitude) * costau(solarDeclinationAngle))
  return ratio >= 1 ? 0 : ratio <= -1 ? Math.PI : Math.acos(ratio)
}
cospi = require( 'https://cdn.jsdelivr.net/gh/stdlib-js/math-base-special-cospi@umd/browser.js' )
sinpi = require( 'https://cdn.jsdelivr.net/gh/stdlib-js/math-base-special-sinpi@umd/browser.js' )
function sintau(x) {
  return sinpi(2 * x);
}
function costau(x) {
  return cospi(2 * x);
}
shaRadiMapPlot = getSha(latTurnMapPlot, getSda(selAda))
shaHalfMapPlot = shaRadiMapPlot / Math.PI
shaTurnMapPlot = shaHalfMapPlot / 2
shaDegrMapPlot = shaHalfMapPlot * 180
eotTurnMapPlot = getEot(selAda) / 1000
lonTurnMapPlot = long2turn(location[0], 0)
latTurnMapPlot = lati2turn(location[1], 0)
astDecMapPlot = (0.95 + zeroTime + lonTurnMapPlot + eotTurnMapPlot) % 1
astDegMapPlot = astDecMapPlot * 360
astDegMapHalf = (astDegMapPlot + 180) % 360
shaDoyInput = getSha(latInput / 1000, getSda(doyInput))
daytimeDuration = shaDoyInput / Math.PI
noonDiff = daytimeDuration / 2
selectedSolarNoon = (9.55 - lonInput / 100 % 1 / 10 - getEot(doyInput) / 1000) % 1
selectedTimeZone = Math.floor(lonInput / 100)
selectedCurrent = (zeroTime + selectedTimeZone / 10) % 1
selectedSunrise = parseFloat((selectedSolarNoon - noonDiff).toFixed(5))
selectedSunset = selectedSolarNoon + noonDiff
selectedDifference = selectedCurrent - selectedSunset
selectedDuration = parseFloat((selectedSunset - selectedSunrise).toFixed(5))
// The current time, updated at the start of every beat (864 ms) instead of
// every animation frame: the times on the page have 5 decimal places of a day,
// so they cannot change more often than once per beat.
beatNow = Generators.observe(notify => {
  let timer;
  const step = () => {
    notify(Date.now());
    timer = setTimeout(step, 864 - Date.now() % 864);
  };
  step();
  return () => clearTimeout(timer);
})
dz = unix2dote(beatNow)
decYear = ydz[0].toString().padStart(4, "0")
nDaysInYear = 365 + year2leap(decYear + 1)
fullfracYear = decYear + ydz[1] / nDaysInYear
decDoty = Math.floor(ydz[1])
zeroDote = unix2dote(beatNow, 0)[0]
nextDote = zeroDote + 1
zeroTime = zeroDote % 1
zeroDate = dote2date(zeroDote)
nextDate = dote2date(nextDote)
zeroYear = zeroDate[0]
nextYear = zeroYear + 1
zeroIsLeap = isLeapYear(zeroYear)
zeroNdaysInYear = 365 + zeroIsLeap
zeroAda = zeroDate[1]
nextAda = nextDate[1]
zeroDoy = Math.floor(zeroAda)
nextDoy = Math.floor(nextAda)
zeroNid = zeroDoy - zeroNdaysInYear
zeroNia = zeroAda - zeroNdaysInYear
zeroNidHsl = () => textcolor(-Math.abs(zeroNid).toString().padStart(3, "0"), zeroDotyPiece)
zeroAdaPiece = piecewiseColor(zeroAda / zeroNdaysInYear)
zeroAdaHsl = () => textcolor(zeroAda.toFixed(5), zeroAdaPiece)
zeroNiaHsl = () => textcolor("-" + Math.abs(zeroNia).toFixed(5).toString().padStart(3, "0"), zeroAdaPiece)
zeroTimePiece = piecewiseColor(zeroTime)
zeroTimeCss = ({background: zeroTimePiece, fontFamily: monofonts})
zeroDotyPiece = piecewiseColor(zeroDoy / zeroNdaysInYear)
nextDotyPiece = piecewiseColor(nextDoy / zeroNdaysInYear)
zeroDotyPad = zeroDoy.toString().padStart(3, "0")
nextDotyPad = nextDoy.toString().padStart(3, "0")
zeroDotyHsl = () => textcolor(zeroDotyPad, zeroDotyPiece)
nextDotyHsl = () => textcolor(nextDotyPad, nextDotyPiece)
zeroDoteHsl = textcolor(Math.floor(zeroDote), piecewiseColor(zeroDote % 146097 / 146097))
zeroYearHsl = () => textcolor(zeroYear, piecewiseColor(zeroYear % 100 / 100))
nextYearHsl = () => textcolor(nextYear, piecewiseColor(nextYear % 100 / 100))
browserDote = unix2dote(beatNow)
browserTime = browserDote[0] % 1 * 10
browserZone = browserDote[1]
browserSign = browserZone > 0 ? "-" : "+"
zoneInputHsl = () => textcolor(zoneInput, piecewiseColor(zoneInput / 10))
negaTime = zeroTime - 1
utc1time = (zeroTime + 1/24) % 1
dec1time = (zeroTime + .1) % 1
dec2time = (zeroTime + .2) % 1
utc3time = (zeroTime + .125) % 1
zeroTpad = zeroTime.toFixed(5).slice(2)
zeroTsec = b9b10pad(tod2b9(zeroTime))
negaTpad = Math.abs(negaTime).toFixed(5).slice(2)
negaTend = parseInt(negaTpad)
zeroTmod = parseInt(zeroTpad.slice(0, 3))
zeroTtom = parseInt(zeroTpad.slice(3))
decsecond = Math.floor(zeroTime * 1000 % 1 * 90)
decsecPie = piecewiseColor(decsecond / 90)
decsecCss = ({background: decsecPie, fontFamily: monofonts})
decsecHsl = () => textcolor(String(decsecond).length === 1 ? decsecond : dec2b9(decsecond), decsecCss)
decsepHsl = () => textcolor(dec2b9(decsecond), decsecCss)
zeroTpadHsl = () => textcolor(zeroTpad, zeroTimePiece)
zeroTintHsl = () => textcolor(parseInt(zeroTpad), zeroTimePiece)
zeroTmntHsl = () => textcolor(parseInt(zeroTpad), zeroTimeCss)
zeroTmodPie = piecewiseColor(zeroTmod / 1000)
zeroTmodCss = ({background: zeroTmodPie, fontFamily: monofonts})
zeroTmodHsl = () => textcolor(zeroTmod, zeroTmodPie)
zeroTmonHsl = () => textcolor(zeroTmod, zeroTmodCss)
zeroTtomPie = piecewiseColor(zeroTtom / 100)
zeroTtonCss = ({background: zeroTtomPie, fontFamily: monofonts})
zeroTtomHsl = () => textcolor(zeroTtom, zeroTtomPie)
zeroTtonHsl = () => textcolor(zeroTtom, zeroTtonCss)
zeroTtopHsl = () => textcolor(String(zeroTtom).padStart(2, "0"), zeroTtonCss)
zeroTsecHsl = () => textcolor(zeroTsec, zeroTimePiece)
negaTendHsl = () => textcolor(negaTend, zeroTimePiece)
negaTintHsl = () => textcolor(-negaTend, zeroTimePiece)
dec1timeHsl = () => textcolor(dec1time.toFixed(5).slice(2), piecewiseColor(dec1time))
dec2timeHsl = () => textcolor(dec2time.toFixed(5).slice(2), piecewiseColor(dec2time))
utc1pad = utc1time.toFixed(5).slice(2)
utc1piece = piecewiseColor(utc1time)
utc1tpadHsl = () => textcolor(utc1pad, utc1piece)
utc1tintHsl = () => textcolor(parseInt(utc1pad), utc1piece)
utc3timeHsl = () => textcolor(utc3time.toFixed(5).slice(2), piecewiseColor(utc3time))
hours = browserTime * 2.4
minutes = hours % 1 * 60
seconds = minutes % 1 * 60
selectedDote = unix2dote(beatNow, long2zone(location[0]))
selectedExact = selectedDote[0] % 1
selectedExactN = (1 - selectedExact) % 1
selectedZone = selectedDote[1]
ydz = dote2date(...selectedDote)
selectedExactPiece = piecewiseColor(selectedExact)
decTime = selectedExact.toFixed(5).slice(2)
decTimeN = selectedExactN.toFixed(5).slice(2)
decPosHsl = () => textcolor(decTime, selectedExactPiece)
decNegHsl = () => textcolor("-" + decTimeN, selectedExactPiece)
barDD = decTime[0]
barDDN = decTimeN[0]
barMils = decTime.slice(1, 3)
barMilsN = decTimeN.slice(1, 3)
barBeats = decTime.slice(3, 5)
barBeatsN = decTimeN.slice(3, 5)
function lati2turn(degrees = -180, e = 3) {
  const base = 10 ** e, limit = base / 4;
  return Math.max(-limit, Math.min(limit, (degrees / 360) * base));
}
function turn2lati(turns = -500, e = 3) {
  // turns: e=0, deciturns: e=1, etc.
  return Math.max(-90, Math.min(90, turns * 360 / 10**e))
}
graticule = d3.geoGraticule().stepMinor([36,36]).stepMajor([36,36])()
graticule.coordinates = graticule.coordinates.map(
  i => i.map(j => j.map((k, index, arr) => i.length === 3 && index === 0 ? k - 18 : k))
)
function turn2degr(turns = -500, e = 3) {
  // turns: e=0, deciturns: e=1, etc.
  return turns % 10**e * 360 / 10**e
}
function turn2long(turns = -500, e = 3) {
  // turns: e=0, deciturns: e=1, etc.
  return turns % 10**e * (360 / 10**e) - 18
}
function long2turn(degrees = -180, e = 3) {
  // turns: e=0, deciturns: e=1, etc.
  return (((degrees %= 360) < 0 ? degrees + 360 : degrees) + 18) / (360 / 10**e) % 10**e;
}
// https://github.com/topojson/world-atlas
world = d3.json("https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json")
// countries = topojson.feature(world, world.objects.countries)
topojson = require("topojson-client@3")
function long2zone(degrees = -180) {
  return Math.floor(long2turn(degrees, 1));
}
function year2leap(year = 1970) {
    return year % 4 == 0 && year % 100 != 0 || year % 400 == 0;
}
// https://observablehq.com/@dbridges/visualizing-seasonal-daylight
solarSystem = (root, vizwidth, location, date, hour, darkmode) => {
  const earthRadius = 0.065 * vizwidth;
  // const sunRadius = 0.015 * vizwidth;
  const solarSystemRadius = vizwidth / 2 - (vizwidth < 500 ? 4 : 20);
  const stretch = 0.06;
  const solarAngle = getSolarAngle(date);
  const solarAngleDeg = (solarAngle * 180) / Math.PI;
  const x = solarSystemRadius * Math.sin(solarAngle);
  const y = stretch * solarSystemRadius * Math.cos(solarAngle);
  const spin = 180 + -location[0] + solarAngleDeg + 360 * ((hour + 12) / 24);
  const earthGeo = { type: "Sphere" };
  const projection = d3
    .geoOrthographic()
    .fitWidth(earthRadius * 2, earthGeo)
    .rotate([spin, 0, 23.5])
    .translate([0, 0]);
  const staticProjection = d3
    .geoOrthographic()
    .fitWidth(earthRadius * 2, earthGeo)
    .rotate([solarAngleDeg - 90, 0])
    .translate([0, 0]);
  const path = d3.geoPath(projection).pointRadius(1.5);
  const staticPath = d3.geoPath(staticProjection);
  const oceanColor = darkmode ? "#007FFF" : mapcolors.ocean;
  const landColor = darkmode ? "#0808" : mapcolors.land;
  const borderColor = darkmode ? "#eee" : "#333";
  const solarSystem = root
    .append("g")
    .attr("transform", `translate(${vizwidth / 2})`);
  // solarSystem.append("circle").attr("r", sunRadius).attr("fill", colors.sun);
  /* Draw orbit */
    solarSystem
      .append("ellipse")
      .attr("rx", solarSystemRadius)
      .attr("ry", stretch * solarSystemRadius)
      .attr("fill", "none")
      .attr("stroke-width", `${width < 300 ? .3 : width < 400 ? .4 : width < 500 ? .5 : width < 600 ? .6 : width < 700 ? .7 : width < 800 ? .8 : width < 900 ? .9 : width < 1000 ? 1 : width < 1100 ? 1.1 : width < 1200 ? 1.2 : width < 1300 ? 1.3 : width < 1400 ? 1.4 : width < 1500 ? 1.5 : width < 1600 ? 1.6 : width < 1700 ? 1.7 : width < 1750 ? 1.75 : width < 1800 ? 1.8 : width < 1900 ? 1.9 : width < 2000 ? 2 : width < 2100 ? 2.1 : width < 2200 ? 2.2 : width < 2300 ? 2.3 : width < 2400 ? 2.4 : width < 2500 ? 2.5 : width < 2600 ? 2.6 : width < 2700 ? 2.7 : width < 2800 ? 2.8 : width < 2900 ? 2.9 : width < 3000 ? 3 : width < 3100 ? 3.1 : width < 3200 ? 3.2 : width < 3300 ? 3.3 : width < 3400 ? 3.4 : width < 3500 ? 3.5 : width < 3600 ? 3.6 : width < 3700 ? 3.7 : width < 3800 ? 3.8 : width < 3900 ? 3.9 : width < 4000 ? 4 : width < 4100 ? 4.1 : width < 4200 ? 4.2 : width < 4300 ? 4.3 : width < 4400 ? 4.4 : width < 4500 ? 4.5 : width < 4600 ? 4.6 : width < 4700 ? 4.7 : width < 4800 ? 4.8 : width < 4900 ? 4.9 : width < 5000 ? 5 : width < 5100 ? 5.1 : width < 5200 ? 5.2 : width < 5300 ? 5.3 : width < 5400 ? 5.4 : width < 5500 ? 5.5 : width < 5600 ? 5.6 : width < 5700 ? 5.7 : width < 5800 ? 5.8 : majwid / 1000}`)
      .attr("stroke", "black");
    /* Draw month ticks */
    d3.range(12).map((m) => {
      const d = new Date(date.getFullYear(), m, 1);
      const angle = getSolarAngle(d);
      const llmultiplier =  [5, 11].includes(m) ? 3 : [4, 10].includes(m) ? 1.75 : [0, 6].includes(m) ? 1.5 : [3, 9].includes(m) ? 1.25 : 1;
      const linelength = llmultiplier * (width < 300 ? 13 : width < 400 ? 14 : width < 500 ? 15 : width < 600 ? 16 : width < 700 ? 17 : width < 800 ? 18 : width < 900 ? 19 : width < 1000 ? 20 : width < 1100 ? 21 : width < 1200 ? 22 : width < 1300 ? 23 : width < 1400 ? 24 : width < 1500 ? 25 : width < 1600 ? 26 : width < 1700 ? 27 : width < 1750 ? 27.5 : width < 1800 ? 28 : width < 1900 ? 39 : width < 2000 ? 50 : width < 2100 ? 61 : width < 2200 ? 62 : width < 2300 ? 63 : width < 2400 ? 64 : width < 2500 ? 65 : width < 2600 ? 66 : width < 2700 ? 67 : width < 2800 ? 68 : width < 2900 ? 69 : width < 3000 ? 70 : width < 3100 ? 71 : width < 3200 ? 72 : width < 3300 ? 73 : width < 3400 ? 74 : width < 3500 ? 75 : width < 3600 ? 76 : width < 3700 ? 77 : width < 3800 ? 78 : width < 3900 ? 79 : width < 4000 ? 80 : width < 4100 ? 81 : width < 4200 ? 82 : width < 4300 ? 83 : width < 4400 ? 84 : width < 4500 ? 85 : width < 4600 ? 86 : width < 4700 ? 87 : width < 4800 ? 88 : width < 4900 ? 89 : width < 5000 ? 90 : width < 5100 ? 91 : width < 5200 ? 92 : width < 5300 ? 93 : width < 5400 ? 94 : width < 5500 ? 95 : width < 5600 ? 96 : width < 5700 ? 97 : width < 5800 ? 98 : majwid / 59);
      solarSystem
        .append("line")
        .attr("x1", (solarSystemRadius + linelength) * Math.sin(angle))
        .attr("y1", (solarSystemRadius + linelength) * stretch * Math.cos(angle))
        .attr("x2", (solarSystemRadius - linelength) * Math.sin(angle))
        .attr("y2", (solarSystemRadius - linelength) * stretch * Math.cos(angle))
        .attr("stroke-width", `${width < 300 ? .6 : width < 400 ? .8 : width < 500 ? 1 : width < 600 ? 1.2 : width < 700 ? 1.4 : width < 800 ? 1.6 : width < 900 ? 1.8 : width < 1000 ? 2 : width < 1100 ? 2.2 : width < 1200 ? 2.4 : width < 1300 ? 2.6 : width < 1400 ? 2.8 : width < 1500 ? 3 : width < 1600 ? 3.2 : width < 1700 ? 3.2 : width < 1750 ? 3.3 : width < 1800 ? 3.4 : width < 1900 ? 3.6 : width < 2000 ? 4 : width < 2100 ? 4.2 : width < 2200 ? 4.4 : width < 2300 ? 4.6 : width < 2400 ? 4.8 : width < 2500 ? 5 : width < 2600 ? 5.2 : width < 2700 ? 5.4 : width < 2800 ? 5.6 : width < 2900 ? 5.8 : width < 3000 ? 6 : width < 3100 ? 6.2 : width < 3200 ? 6.4 : width < 3300 ? 6.6 : width < 3400 ? 6.8 : width < 3500 ? 7 : width < 3600 ? 7.2 : width < 3700 ? 7.4 : width < 3800 ? 7.6 : width < 3900 ? 7.8 : width < 4000 ? 8 : width < 4100 ? 8.2 : width < 4200 ? 8.4 : width < 4300 ? 8.6 : width < 4400 ? 8.8 : width < 4500 ? 9 : width < 4600 ? 9.2 : width < 4700 ? 9.4 : width < 4800 ? 9.6 : width < 4900 ? 9.8 : width < 5000 ? 9 : width < 5100 ? 9.2 : width < 5200 ? 9.4 : width < 5300 ? 9.6 : width < 5400 ? 9.8 : width < 5500 ? 10 : width < 5600 ? 10.2 : width < 5700 ? 10.4 : width < 5800 ? 10.6 : majwid / 547}`)
        .attr("stroke", "black");
      const startMonthAngle = getSolarAngle(new Date(date.getFullYear(), m, 1));
      solarSystem
        .append("text")
        .text(date2doty(d))
        .attr("x", (solarSystemRadius + 18 - majwid / 50) * Math.sin(startMonthAngle) * (width < 350 ? 1.05 : width < 600 ? 1.08 : width < 700 ? 1.1 : width < 769 ? 1.11 : width < 1000 ? 1.1 : width < 1700 ? 1.12 : width < 1800 ? 1.12 : width < 1900 ? 1.13 : width < 2000 ? 1.142 : width < 3000 ? 1.15 : width < 4000 ? 1.16 : width < 5000 ? 1.16 : 1.16))
        .attr(
          "y",
          (solarSystemRadius + 2 - majwid / 2.8) * 7 * stretch * Math.cos(startMonthAngle) + Math.sign(Math.cos(startMonthAngle)) * (width < 300 ? 8 : width < 400 ? 8 : width < 450 ? 8 : width < 500 ? 7 : width < 600 ? 8 : width < 700 ? 8 : width < 769 ? 8 : width < 800 ? 13.5 : width < 850 ? 13.75 : width < 900 ? 14 : width < 950 ? 15 : width < 1000 ? 16 : width < 1100 ? 20 : width < 1200 ? 20 : width < 1300 ? 20 : width < 1400 ? 20 : 12)
        )
        .attr("text-anchor", "middle")
        .attr("dominant-baseline", "middle")
        .attr("font-size", majwid / 1000 * (width < 350 ? 30 : width < 400 ? 30 : width < 450 ? 30 : width < 500 ? 30 : width < 550 ? 30 : width < 600 ? 30 : width < 650 ? 30 : width < 675 ? 30 : width < 700 ? 30 : width < 750 ? 30 : width < 760 ? 30 : width < 769 ? 30 : width < 770 ? 30 : width < 780 ? 30 : width < 800 ? 30 : width < 900 ? 30 : width < 950 ? 30 : width < 975 ? 30 : width < 1000 ? 30 : width < 1100 ? 30 : width < 1200 ? 30 : width < 1250 ? 30 : width < 1300 ? 30 : width < 1400 ? 30 : width < 1440 ? 30 : width < 1450 ? 30 : width < 1480 ? 30 : width < 1500 ? 30 : width < 1520 ? 30 : width < 1540 ? 30 : width < 1560 ? 30 : width < 1600 ? 30 : width < 1620 ? 30 : width < 1640 ? 30 : width < 1660 ? 30 : width < 1680 ? 30 : width < 1700 ? 30 : width < 1720 ? 30 : width < 1780 ? 30 : width < 1820 ? 30 : width < 1880 ? 30 : width < 1920 ? 30 : width < 1970 ? 30 : width < 2000 ? 30 : width < 2100 ? 30 : width < 2200 ? 30 : width < 2300 ? 30 : width < 2400 ? 30 : width < 2500 ? 30 : width < 2600 ? 30 : width < 2700 ? 30 : width < 2800 ? 30 : width < 2900 ? 27 : width < 2950 ? 30 : width < 3000 ? 30 : width < 3100 ? 30 : width < 3200 ? 30 : width < 3250 ? 30 : width < 3300 ? 30 : width < 3400 ? 30 : width < 3450 ? 30 : width < 3500 ? 30 : width < 3550 ? 30 : width < 3600 ? 30 : width < 3700 ? 30 : width < 3750 ? 30 : width < 3800 ? 30 : width < 3850 ? 30 : width < 3900 ? 30 : width < 4000 ? 30 : width < 4100 ? 30 : width < 4200 ? 30 : width < 4250 ? 27 : width < 4300 ? 27 : width < 4325 ? 27 : width < 4350 ? 27 : width < 4400 ? 27 : width < 4500 ? 27 : width < 4550 ? 27 : width < 4600 ? 27 : width < 4650 ? 27 : width < 4700 ? 27 : width < 4800 ? 27 : width < 4850 ? 27 : width < 4900 ? 27 : width < 4950 ? 27 : width < 5000 ? 27 : width < 5050 ? 27 : width < 5100 ? 27 : width < 5150 ? 28 : width < 5250 ? 28 : width < 5300 ? 28 : width < 5325 ? 28 : width < 5325 ? 28 : width < 5350 ? 28 : width < 5450 ? 28 : width < 5500 ? 28 : width < 5550 ? 29 : width < 5600 ? 29 : 30))
        .attr("font-family", "sans-serif")
        .attr("fill", "black");
    });
    const earth = solarSystem
      .append("g")
      .attr("transform", `translate(${x}, ${y})`);
    function drawEarth() {
      earth.append("line").attr("y1", -1.5 * earthRadius).attr("y2", 1.5 * earthRadius).attr("stroke", "blue").attr("transform", `rotate(-23.5)`).attr("stroke-width", `${width < 500 ? .25 : width < 1000 ? .5 : width < 1500 ? 1 : width < 2000 ? 1.5 : width < 2500 ? 2 : width < 3000 ? 2.2 : width < 3500 ? 2.4 : width < 4000 ? 2.6 : width < 4500 ? 2.8 : width < 5000 ? 3 : width < 5500 ? 3.5 : 4}`);
      earth.append("path").attr("d", path(earthGeo)).attr("fill", darkmode ? "#007FFF" : mapcolors.ocean).attr("id", "globeOcean");
      earth.append("path").attr("d", path(land)).attr("fill", darkmode ? "#0808" : mapcolors.land).attr("id", "globeLand");
      earth.append("path").attr("d", path(countries)).attr("stroke-width", `${width < 500 ? .1 : width < 1000 ? .2 : width < 1500 ? .3 : width < 2000 ? .4 : width < 2500 ? .5 : width < 3000 ? .6 : width < 3500 ? .7 : width < 4000 ? .8 : width < 4500 ? .9 : width < 5000 ? 1 : width < 5500 ? 1.1 : 1.2}`).attr("fill", "none").attr("stroke", darkmode ? "#eee" : "#333").attr("id", "globeBorders");
      path.pointRadius(width < 500 ? 2.75 : width < 1000 ? 5.5 : width < 2000 ? 11 : width < 3000 ? 16.5 : width < 4000 ? 22 : width < 5000 ? 27.5 : 33);
      earth.append("path").attr("d", path({ type: "Point", coordinates: location })).attr("fill", "none").attr("stroke-width", width < 500 ? .3 : width < 1000 ? .6 : width < 2000 ? 1.2 : width < 3000 ? 1.8 : width < 4000 ? 2.4 : width < 5000 ? 3 : 3.6).attr("stroke", "black");
      path.pointRadius(width < 500 ? 2.25 : width < 1000 ? 4.5 : width < 2000 ? 9 : width < 3000 ? 13.5 : width < 4000 ? 18 : width < 5000 ? 22.5 : 27);
      earth.append("path").attr("d", path({ type: "Point", coordinates: location })).attr("fill", "none").attr("stroke-width", width < 500 ? 1.125 : width < 1000 ? 2.25 : width < 2000 ? 4.5 : width < 3000 ? 6.75 : width < 4000 ? 9 : width < 5000 ? 11.25 : 13.5).attr("stroke", "red");
  }
  drawEarth();
}
function greg2doty(month = 1, day = 1) {
    return Math.floor(
        (153 * (month > 2 ? month - 3 : month + 9) + 2) / 5 + day - 1
)}
function date2doty(date) {
  return greg2doty(date.getMonth() + 1, date.getDate())
}
function date2doty1(date) {
  return greg2doty(date.getMonth() + 1, date.getDate())
}
// https://observablehq.com/@dbridges/visualizing-seasonal-daylight
// globe = (root, { vizwidth, location, date, hour }) => {
//   const solarAngle = getSolarAngle(date);
//   const solarAngleDeg = toDegrees(solarAngle);
//   const hourSpin = 360 * ((hour + 12) / 24);
//   const spin = (180 + -location[0] + solarAngleDeg + hourSpin);
//   const tilt = -15;
//   const projection = d3.geoOrthographic()
//                        .fitWidth(vizwidth, graticule)
//                        .rotate([spin, tilt, 23.5]);
//   const path = d3.geoPath(projection);
//   const unClippedProjection = d3.geoOrthographic()
//                                 .clipAngle(null)
//                                 .fitWidth(vizwidth, graticule)
//                                 .rotate([spin, tilt, 23.5]);
//   const unClippedPath = d3.geoPath(unClippedProjection);
//   const staticProjection = d3.geoOrthographic()
//                              .fitWidth(vizwidth, graticule)
//                              .rotate([solarAngleDeg - 90, tilt]);
//   const staticPath = d3.geoPath(staticProjection);
//   const background = root.append("g");
//   const earth = root.append("g").style("opacity", 0.75);
//   const foreground = root.append("g");
//   earth.append("path")
//     .attr("d", path({type: "Sphere"}))
//     .attr("fill", mapcolors.ocean)
//     .attr("stroke", "#9ecbda");
//   earth.append("path")
//     .attr("d", path(land))
//     .attr("fill", mapcolors.land);
//   earth.append("path")
//     .attr("d", path(countries))
//     .attr("stroke-width", "1")
//     .attr("fill", "none")
//     .attr("stroke", "#000");
//   background.append("path")
//     .attr("d", unClippedPath({type: "Point", coordinates: location}))
//     .attr("fill", "red");
//   const latitudeCoords = (latitude, start, end) => {
//     const longitudes = d3.range(start, end, 2).concat(end);
//     return longitudes.map(d => [d, latitude]);
//   }
//   const correctSpin = d3.geoRotation([-hourSpin, 0]);
//   const correctTilt = d3.geoRotation([6, 0, 0]);
//   /* total angular extent of day/night */
//   const dayExtent = 360 * dayLength(date, location[1]) / 24;
//   const nightExtent = 360 - dayExtent;
//   const dayLine = {
//     type: "LineString",
//     coordinates: latitudeCoords(location[1],
//                                 location[0] - dayExtent / 2,
//                                 location[0] + dayExtent / 2).map(d => correctSpin(d))
//   };
//   const nightLine = {
//     type: "LineString",
//     coordinates: latitudeCoords(location[1],
//                                 location[0] - dayExtent / 2 - nightExtent,
//                                 location[0] - dayExtent / 2).map(d => correctSpin(d))
//   };
//   background.append("path")
//     .attr("d", unClippedPath(dayLine))
//     .attr("fill", "none")
//     .attr("stroke", mapcolors.day)
//     .attr("stroke-width", 3);
//   background.append("path")
//     .attr("d", unClippedPath(nightLine))
//     .attr("fill", "none")
//     .attr("stroke", mapcolors.night)
//     .attr("stroke-width", 3);
//   foreground.append("path")
//     .attr("d", path(dayLine))
//     .attr("fill", "none")
//     .attr("stroke", mapcolors.day)
//     .attr("stroke-width", 3);
//   foreground.append("path")
//     .attr("d", path(nightLine))
//     .attr("fill", "none")
//     .attr("stroke", mapcolors.night)
//     .attr("stroke-width", 3);
//   foreground.append("path")
//     .attr("d", path({type: "Point", coordinates: location}))
//     .attr("stroke-width", .5)
//     .attr("stroke", "black")
//     .attr("fill", "red");
//   const shadowPolygon = [[0, -90], [0, 0], [0, 90], [180, 0], [0, -90]].map(d => correctTilt(d));
//   foreground.append("path")
//     .attr("d", staticPath({type: "Polygon", coordinates: [shadowPolygon]}))
//     .attr("fill", "rgba(0, 0, 0, 0.25)");
// }
dayOfYear = (date) => {
  const yearStart = new Date(date.getFullYear(), 0, 1+60);
  return Math.floor((date.getTime() - yearStart.getTime())/86400000) + 1
}
// https://observablehq.com/@dbridges/visualizing-seasonal-daylight
daylightPlot = (
  root,
  { vizwidth, height, year, latitude, defaultDate, defaultHour }
) => {
  const margin = { top: 32, bottom: 32, left: 32, right: 0 };
  const chartWidth = vizwidth - margin.left - margin.right;
  const chartHeight = height - margin.top - margin.bottom;
  const yTickValues =
    width > 250 ? [3, 6, 9, 12, 15, 18, 21] : width > 100 ? [6, 12, 18] : [12];
  const yScale = d3
    .scaleLinear()
    .domain([0, 24])
    .range([margin.left, margin.left + chartWidth])
    .clamp(true);
  // y-axis scale
  const xScale = d3
    .scaleTime()
    .domain([new Date(year, 0, 61), new Date(year, 11, 91)])
    .range([margin.top, margin.top + chartHeight])
    .clamp(true);
  // y-axis labels
  const xAxis = d3
    .axisBottom(xScale)
    .tickValues(d3.timeMonth.range(new Date(year, 0, 60), new Date(year, 12, 57)))
    .tickSize(chartWidth)
    .tickFormat(date2doty1);
  const yAxis = d3
    .axisLeft(yScale)
    .tickValues(yTickValues)
    .tickSize(chartHeight)
    .tickFormat((d) => { return `${d / .024}` });
  let date = defaultDate || new Date();
  let hour = defaultHour != null ? defaultHour : date.getHours();
  const handleMouseMove = (e) => {};
  root
    .append("rect")
    .attr("y", margin.left)
    .attr("x", margin.top)
    .attr("height", chartWidth)
    .attr("width", chartHeight)
    .attr("ry", 0.05 * vizwidth)
    .attr("fill", mapcolors.night);
  root
    .append("g")
    .attr("transform", `translate(0, ${margin.top})`)
    .call(xAxis)
    .call((g) => g.select(".domain").remove())
    .call((g) => g.selectAll(".tick").attr("color", mapcolors.grid))
    .call((g) => g.selectAll(".tick text").attr("font-size", (width < 200 ? .3 : width < 210 ? .34 : width < 220 ? .38 : width < 230 ? .42 : width < 240 ? .46 : width < 250 ? .50 : width < 260 ? .54 : width < 270 ? .58 : width < 280 ? .62 : width < 290 ? .66 : width < 300 ? .70 : width < 310 ? .74 : width < 320 ? .78 : width < 330 ? .82 : width < 340 ? .86 : width < 350 ? .9 : width < 360 ? .92 : width < 370 ? .94 : width < 380 ? .96 : width < 390 ? .98 : width < 400 ? 1 : width < 410 ? 1.02 : width < 420 ? 1.04 : width < 430 ? 1.06 : width < 440 ? 1.08 : width < 450 ? 1.1 : width < 460 ? 1.12 : width < 470 ? 1.14 : width < 480 ? 1.16 : width < 490 ? 1.18 : width < 500 ? 1.2 : width < 550 ? 1.3 : width < 600 ? 1.4 : width < 650 ? 1.6 : width < 700 ? 1.8 : width < 769 ? 1.8 : width < 800 ? 1.9 : width < 850 ? 1.95 : width < 900 ? 2 : width < 950 ? 2.1 : width < 1000 ? 2.2 : width < 1050 ? 2.3 : width < 1100 ? 2.4 : width < 1150 ? 2.5 : width < 1200 ? 2.6 : width < 1250 ? 2.8 : width < 1300 ? 3 : width < 1400 ? 3.25 : width < 1500 ? 3.5 : width < 1600 ? 3.75 : width < 1800 ? 4 : width < 1900 ? 4.5 : width < 2000 ? 4.75 : width < 2100 ? 5 : width < 2200 ? 5.5 : width < 2400 ? 6 : width < 2600 ? 7 : width < 2800 ? 7.5 : width < 3000 ? 8 : width < 3200 ? 8.5 : width < 3400 ? 9 : width < 3600 ? 9.5 : width < 3800 ? 10 : width < 4000 ? 10.5 : width < 4200 ? 11 : width < 4400 ? 11.5 : width < 4600 ? 12 : width < 4800 ? 12.5 : width < 5000 ? 13 : width < 5200 ? 13.5 : width < 5400 ? 14 : width < 5500 ? 14 : width < 5600 ? 14.5 : 15) * fontSize))
    .call((g) => g.selectAll(".tick line").attr("stroke-width", (width < 500 ? .0125 : width < 1000 ? .025 : width < 2000 ? .05 : width < 3000 ? .1 : width < 4000 ? .2 : width < 5000 ? .3 : .4) * fontSize))
    .call((g) => g.selectAll(".tick text").attr("color", "black"))
    .call((g) => g.selectAll(".tick line").attr("stroke-dasharray", "5 3"));
  root
    .append("g")
    .attr("transform", `translate(${margin.left + chartHeight}, 0)`)
    .call(yAxis)
    .call((g) => g.select(".domain").remove())
    .call((g) => g.selectAll(".tick").attr("color", mapcolors.grid))
    .call((g) => g.selectAll(".tick text").attr("font-size", (width < 300 ? .6 : width < 325 ? .7 : width < 350 ? .8 : width < 375 ? .9 : width < 400 ? 1 : width < 450 ? 1.2 : width < 500 ? 1.3 : width < 525 ? 1.4 : width < 550 ? 1.5 : width < 600 ? 1.8 : width < 700 ? 1.8 : width < 769 ? 1.8 : width < 800 ? 1.8 : width < 900 ? 2.5 : width < 1000 ? 3 : width < 1050 ? 3 : width < 1100 ? 3 : width < 1150 ? 3 : width < 1200 ? 3 : width < 1300 ? 3 : width < 1400 ? 3.2 : width < 1500 ? 3.4 : width < 1600 ? 3.6 : width < 1700 ? 3.8 : width < 1800 ? 4 : width < 1900 ? 4.2 : width < 2000 ? 4.5 : width < 2400 ? 5 : width < 2500 ? 5.5 : width < 2600 ? 6 : width < 2700 ? 6 : width < 2800 ? 6.5 : width < 3000 ? 7 : width < 3200 ? 7 : width < 3400 ? 8 : width < 3600 ? 9 : width < 4400 ? 9.5 : width < 4500 ? 10 : width < 4600 ? 10.5 : width < 4700 ? 11 : width < 4800 ? 11.5 : width < 4900 ? 12 : width < 5000 ? 12.5 : width < 5100 ? 13 : width < 5200 ? 13.5 : width < 5400 ? 14 : width < 5600 ? 14 : width < 5800 ? 15 : 14) * fontSize))
    .call((g) => g.selectAll(".tick line").attr("stroke-width", (width < 500 ? .0125 : width < 1000 ? .025 : width < 2000 ? .05 : width < 3000 ? .1 : width < 4000 ? .2 : width < 5000 ? .3 : .4) * fontSize))
    .call((g) => g.selectAll(".tick text").attr("color", "black"))
    .call((g) => g.selectAll(".tick line").attr("stroke-dasharray", "5 3"));
  root
    .append("text")
    .text("Time of day")
    .attr("x", -chartHeight / 5 + (width < 275 ? -16 : width < 300 ? -16 : width < 325 ? -16 : width < 350 ? -17 : width < 360 ? -18 : width < 375 ? -20 : width < 400 ? -21 : width < 425 ? -24 : width < 450 ? -25 : width < 475 ? -26 : width < 500 ? -28 : width < 525 ? -31 : width < 550 ? -33 : width < 575 ? -35 : width < 600 ? -38.5 : width < 625 ? -42 : width < 650 ? -45 : width < 675 ? -46 : width < 700 ? -47 : width < 725 ? -48 : width < 740 ? -49 : width < 750 ? -50 : width < 768 ? -51 : width < 769 ? -50 : width < 800 ? -70 : width < 850 ? -78 : width < 900 ? -76 : width < 1000 ? -74 : width < 1025 ? -96 : width < 1050 ? -96 : width < 1075 ? -98 : width < 1100 ? -98 : width < 1125 ? -89 : width < 1150 ? -89 : width < 1175 ? -80 : width < 1200 ? -80 : width < 1225 ? -68 : width < 1250 ? -56 : width < 1275 ? -44 : width < 1300 ? -36 : width < 1350 ? -24 : width < 1400 ? -16 : width < 1450 ? 2 : width < 1500 ? 8 : width < 1600 ? 24 : width < 1650 ? 36 : width < 1700 ? 30 : width < 1750 ? 33 : width < 1800 ? 36 : width < 1900 ? 30 : width < 2000 ? 35 : width < 2200 ? 40 : width < 2300 ? 45 : width < 2400 ? 50 : width < 2500 ? 55 : width < 2600 ? 60 : width < 2800 ? 60 : width < 3000 ? 64 : width < 3100 ? 60 : width < 3200 ? 60 : width < 3300 ? 60 : width < 3400 ? 70 : width < 3500 ? 90 : width < 3600 ? 100 : width < 3700 ? 130 : width < 3800 ? 135 : width < 3900 ? 155 : width < 4000 ? 155 : width < 4200 ? 162 : width < 4300 ? 172 : width < 4400 ? 174 : width < 4500 ? 176 : width < 4600 ? 178 : width < 4700 ? 180 : width < 4800 ? 185 : width < 4900 ? 190 : width < 5000 ? 195 : width < 5200 ? 195 : width < 5400 ? 215 : width < 5600 ? 230 : width < 5800 ? 235 : 250))
    .attr("y", margin.left - (width < 275 ? 20 : width < 300 ? 22 : width < 325 ? 26 : width < 350 ? 28 : width < 375 ? 30 : width < 400 ? 32 : width < 425 ? 38 : width < 450 ? 40 : width < 475 ? 42 : width < 500 ? 44 : width < 525 ? 46 : width < 550 ? 48 : width < 575 ? 54 : width < 600 ? 54 : width < 650 ? 54 : width < 675 ? 54 : width < 700 ? 54 : width < 720 ? 54 : width < 740 ? 54 : width < 760 ? 54 : width < 769 ? 54 : width < 800 ? 58 : width < 850 ? 75 : width < 900 ? 75 : width < 1000 ? 90 : width < 1100 ? 92 : width < 1200 ? 94 : width < 1300 ? 96 : width < 1400 ? 98 : width < 1500 ? 105 : width < 1600 ? 110 : width < 1700 ? 120 : width < 1800 ? 125 : width < 1900 ? 130 : width < 2000 ? 145 : width < 2100 ? 150 : width < 2200 ? 155 : width < 2400 ? 160 : width < 2500 ? 170 : width < 2600 ? 180 : width < 2700 ? 190 : width < 2800 ? 200 : width < 3000 ? 210 : width < 3200 ? 220 : width < 3400 ? 250 : width < 3600 ? 260 : width < 3800 ? 270 : width < 4000 ? 280 : width < 4200 ? 290 : width < 4400 ? 300 : width < 4600 ? 320 : width < 4800 ? 340 : width < 4900 ? 360 : width < 5000 ? 380 : width < 5100 ? 390 : width < 5200 ? 390 : width < 5300 ? 395 : width < 5400 ? 395 : width < 5500 ? 395 : width < 5600 ? 395 : 425))
    .attr("text-anchor", "middle")
    .attr("font-size", fontSize * (width < 275 ? .6 : width < 300 ? .7 : width < 325 ? .8 : width < 350 ? .9 : width < 375 ? 1 : width < 400 ? 1.1 : width < 450 ? 1.2 : width < 500 ? 1.3 : width < 550 ? 1.4 : width < 600 ? 1.5 : width < 650 ? 1.7 : width < 769 ? 1.8 : width < 800 ? 2 : width < 900 ? 2.25 : width < 1000 ? 2.5 : width < 1000 ? 2.75 : width < 1200 ? 3 : width < 1500 ? 3.5 : width < 1600 ? 4 : width < 1700 ? 4.5 : width < 1800 ? 5 : width < 1900 ? 5.5 : width < 2200 ? 6 : width < 2300 ? 6.5 : width < 2400 ? 7 : width < 2500 ? 7.5 : width < 2600 ? 8 : width < 2800 ? 8.5 : width < 3200 ? 9 : width < 3600 ? 9.5 : width < 3900 ? 9.5 : width < 4000 ? 10 : width < 4100 ? 10.5 : width < 4200 ? 11 : width < 4300 ? 11.5 : width < 4400 ? 12 : width < 4500 ? 12.5 : width < 4600 ? 13 : width < 4700 ? 13.5 : width < 4800 ? 14 : width < 4900 ? 14.5 : width < 5000 ? 15 : width < 5200 ? 15 : width < 5400 ? 15 : width < 5600 ? 15 : width < 5800 ? 15 : 16))
    .attr("font-family", "sans-serif")
    .attr("transform", "rotate(-90)")
    .attr("fill", "black");
  root
    .append("text")
    .text("Day of year")
    .attr("x", margin.left + majwid / 2 + (width < 275 ? -18 : width < 300 ? -19 : width < 325 ? -21 : width < 350 ? -24 : width < 375 ? -27.5 : width < 400 ? -33 : width < 425 ? -38 : width < 450 ? -39 : width < 475 ? -41 : width < 500 ? -46 : width < 520 ? -50 : width < 540 ? -49 : width < 550 ? -48 : width < 580 ? -50 : width < 600 ? -50 : width < 620 ? -49.5 : width < 640 ? -49 : width < 650 ? -49 : width < 660 ? -49 : width < 680 ? -49 : width < 700 ? -49 : width < 734 ? -49 : width < 769 ? -49 : width < 800 ? -79 : width < 850 ? -97 : width < 900 ? -97 : width < 950 ? -112 : width < 1000 ? -112 : width < 1100 ? -102 : width < 1200 ? -96 : width < 1225 ? -96 : width < 1250 ? -96 : width < 1275 ? -102 : width < 1300 ? -104 : width < 1350 ? -106 : width < 1400 ? -104 : width < 1450 ? -104 : width < 1500 ? -98 : width < 1550 ? -90 : width < 1600 ? -90 : width < 1700 ? -87 : width < 1800 ? -88 : width < 1900 ? -84 : width < 1925 ? -80 : width < 1950 ? -79 : width < 1975 ? -78 : width < 2000 ? -77 : width < 2100 ? -77 : width < 2200 ? -78 : width < 2300 ? -79 : width < 2400 ? -80 : width < 2500 ? -90 : width < 2600 ? -95 : width < 2700 ? -104 : width < 2800 ? -105 : width < 2900 ? -106 : width < 3000 ? -107 : width < 3100 ? -108 : width < 3200 ? -106 : width < 3300 ? -110 : width < 3400 ? -105 : width < 3500 ? -106 : width < 3600 ? -107 : width < 3700 ? -108 : width < 3800 ? -109 : width < 3800 ? -110 : width < 4000 ? -105 : width < 4100 ? -106 : width < 4200 ? -107 : width < 4300 ? -108 : width < 4400 ? -109 : width < 4450 ? -110 : width < 4500 ? -112 : width < 4550 ? -114 : width < 4600 ? -116 : width < 4650 ? -118 : width < 4700 ? -122 : width < 4800 ? -126 : width < 5000 ? -130 : width < 5200 ? -125 : width < 5400 ? -130 : width < 5600 ? -135 : width < 5800 ? -140 : -145))
    .attr("y", margin.bottom + (width < 280 ? 92 : width < 290 ? 96 : width < 300 ? 102 : width < 310 ? 106 : width < 320 ? 110 : width < 330 ? 114 : width < 340 ? 120 : width < 350 ? 126 : width < 360 ? 132 : width < 370 ? 136 : width < 380 ? 140 : width < 390 ? 144 : width < 400 ? 150 : width < 410 ? 158 : width < 420 ? 162 : width < 425 ? 164 : width < 430 ? 168 : width < 440 ? 174 : width < 450 ? 180 : width < 460 ? 184 : width < 470 ? 190 : width < 480 ? 194 : width < 490 ? 198 : width < 500 ? 206 : width < 510 ? 214 : width < 520 ? 220 : width < 530 ? 224 : width < 540 ? 228 : width < 550 ? 236 : width < 560 ? 246 : width < 570 ? 252 : width < 580 ? 256 : width < 590 ? 264 : width < 600 ? 272 : width < 610 ? 280 : width < 620 ? 288 : width < 630 ? 294 : width < 640 ? 300 : width < 650 ? 306 : width < 660 ? 312 : width < 670 ? 314 : width < 680 ? 320 : width < 690 ? 326 : width < 700 ? 332 : width < 710 ? 334 : width < 720 ? 340 : width < 730 ? 346 : width < 740 ? 352 : width < 750 ? 356 : width < 760 ? 362 : width < 769 ? 366 : width < 780 ? 385 : width < 790 ? 390 : width < 800 ? 394 : width < 812.5 ? 404 : width < 825 ? 413 : width < 830 ? 424 : width < 840 ? 429 : width < 850 ? 434 : width < 875 ? 438 : width < 900 ? 444 : width < 950 ? 458 : width < 1000 ? 465 : width < 1025 ? 535 : width < 1050 ? 550 : width < 1075 ? 555 : width < 1100 ? 560 : width < 1125 ? 575 : width < 1150 ? 575 : width < 1175 ? 575 : width < 1200 ? 575 : width < 1225 ? 565 : width < 1250 ? 555 : width < 1275 ? 550 : width < 1300 ? 538 : width < 1325 ? 542 : width < 1350 ? 544 : width < 1375 ? 540 : width < 1400 ? 542 : width < 1425 ? 544 : width < 1450 ? 555 : width < 1500 ? 555 : width < 1525 ? 555 : width < 1550 ? 560 : width < 1575 ? 565 : width < 1600 ? 575 : width < 1620 ? 570 : width < 1640 ? 575 : width < 1650 ? 575 : width < 1660 ? 595 : width < 1680 ? 602 : width < 1700 ? 610 : width < 1720 ? 620 : width < 1750 ? 630 : width < 1800 ? 650 : width < 1820 ? 690 : width < 1850 ? 700 : width < 1900 ? 715 : width < 1950 ? 740 : width < 2000 ? 760 : width < 2050 ? 785 : width < 2100 ? 800 : width < 2150 ? 820 : width < 2200 ? 840 : width < 2250 ? 860 : width < 2300 ? 880 : width < 2350 ? 900 : width < 2400 ? 920 : width < 2425 ? 935 : width < 2450 ? 950 : width < 2475 ? 958 : width < 2500 ? 965 : width < 2550 ? 990 : width < 2600 ? 1010 : width < 2650 ? 1040 : width < 2700 ? 1050 : width < 2750 ? 1070 : width < 2800 ? 1090 : width < 2850 ? 1130 : width < 2900 ? 1140 : width < 2950 ? 1150 : width < 3000 ? 1170 : width < 3050 ? 1200 : width < 3100 ? 1220 : width < 3150 ? 1240 : width < 3200 ? 1260 : width < 3250 ? 1280 : width < 3300 ? 1310 : width < 3400 ? 1330 : width < 3450 ? 1320 : width < 3500 ? 1340 : width < 3550 ? 1360 : width < 3600 ? 1380 : width < 3650 ? 1400 : width < 3700 ? 1410 : width < 3800 ? 1415 : width < 3900 ? 1420 : width < 4000 ? 1460 : width < 4050 ? 1480 : width < 4100 ? 1500 : width < 4150 ? 1515 : width < 4200 ? 1530 : width < 4250 ? 1555 : width < 4300 ? 1575 : width < 4400 ? 1600 : width < 4500 ? 1640 : width < 4600 ? 1680 : width < 4700 ? 1720 : width < 4750 ? 1720 : width < 4800 ? 1740 : width < 4850 ? 1760 : width < 4900 ? 1780 : width < 4950 ? 1800 : width < 5000 ? 1820 : width < 5050 ? 1840 : width < 5100 ? 1880 : width < 5150 ? 1890 : width < 5200 ? 1900 : width < 5250 ? 1920 : width < 5300 ? 1940 : width < 5350 ? 1960 : width < 5400 ? 1980 : width < 5450 ? 2000 : width < 5500 ? 2010 : width < 5520 ? 2020 : width < 5540 ? 2020 : width < 5560 ? 2020 : width < 5580 ? 2040 : width < 5600 ? 2060 : width < 5620 ? 2090 : width < 5640 ? 2100 : width < 5660 ? 2110 : width < 5680 ? 2110 : width < 5700 ? 2120 : width < 5750 ? 2130 : width < 5800 ? 2150 : 2150))
    .attr("text-anchor", "middle")
    .attr("font-size", fontSize * (width < 250 ? .6 : width < 275 ? .7 : width < 300 ? .8 : width < 325 ? .9 : width < 350 ? 1 : width < 375 ? 1.1 : width < 400 ? 1.2 : width < 425 ? 1.3 : width < 490 ? 1.4 : width < 500 ? 1.5 : width < 550 ? 1.6 : width < 769 ? 1.7 : width < 800 ? 1.8 : width < 900 ? 2 : width < 1000 ? 2.25 : width < 1100 ? 2.5 : width < 1200 ? 2.75 : width < 1300 ? 3 : width < 1400 ? 3 : width < 1500 ? 3.5 : width < 1600 ? 4 : width < 1700 ? 4 : width < 1800 ? 4.5 : width < 1900 ? 5 : width < 2000 ? 5.5 : width < 2100 ? 5.5 : width < 2200 ? 6 : width < 2300 ? 6 : width < 2400 ? 6.5 : width < 2500 ? 6.5 : width < 2600 ? 7 : width < 2700 ? 7.5 : width < 2800 ? 7.5 : width < 2900 ? 8 : width < 3000 ? 8.5 : width < 3000 ? 8.5 : width < 3200 ? 8.5 : width < 3300 ? 9 : width < 3400 ? 9.5 : width < 3500 ? 9.5 : width < 3600 ? 9.5 : width < 3700 ? 9.5 : width < 3800 ? 10 : width < 3900 ? 10.5 : width < 4000 ? 11 : width < 4200 ? 11.5 : width < 4400 ? 12 : width < 4600 ? 12.5 : width < 4800 ? 13 : width < 5000 ? 13.5 : width < 5200 ? 14 : width < 5400 ? 14.5 : width < 5600 ? 15 : width < 5800 ? 15.5 : 16))
    .attr("font-family", "sans-serif")
    .attr("fill", "black");
  const data = yearDates(year)
    .map((d) => [d, dayLength(d, latitude)])
    .filter(([_, d]) => d > 0);
  /* Render separate polygons for each continuous sequence of
   * days with more than 0 hours of day light
   */
  const polys = [];
  let currentPoly = [];
  for (let i = 0; i < data.length; i++) {
    const currentDate = data[i][0];
    const prevDate = (data[i - 1] || [])[0];
    if (
      i === 0 ||
      currentDate.getTime() - prevDate.getTime() < 3600 * 24 * 1000 * 1.5
    ) {
      currentPoly.push(data[i]);
    } else {
      polys.push(currentPoly);
      currentPoly = [data[i]];
    }
  }
  polys.push(currentPoly);
  polys.forEach((p) => {
    const points = [
      ...p.map(([d, l]) => `${xScale(d)},${yScale(12 - l / 2)}`),
      ...p.reverse().map(([d, l]) => `${xScale(d)},${yScale(12 + l / 2)}`)
    ].join(" ");
    root.append("polygon").attr("points", points).attr("fill", mapcolors.day);
  });
  /* Legend */
  const legend = root
    .append("g")
    .attr("transform", `translate(${margin.left + chartWidth / 2 - 64})`);
  legend
    .append("rect")
    .attr("x", (width < 300 ? -19 : width < 310 ? -21 : width < 320 ? -23 : width < 330 ? -25 : width < 340 ? -27 : width < 350 ? -29 : width < 360 ? -31 : width < 370 ? -33 : width < 380 ? -35 : width < 390 ? -37 : width < 400 ? -41 : width < 410 ? -49 : width < 420 ? -55 : width < 430 ? -57 : width < 440 ? -60 : width < 450 ? -62 : width < 460 ? -64 : width < 470 ? -66 : width < 480 ? -68 : width < 490 ? -70 : width < 500 ? -72 : width < 510 ? -77 : width < 520 ? -81 : width < 530 ? -85 : width < 540 ? -92 : width < 550 ? -98 : width < 560 ? -105 : width < 570 ? -109 : width < 580 ? -113 : width < 590 ? -117 : width < 600 ? -121 : width < 610 ? -125 : width < 620 ? -129 : width < 630 ? -133 : width < 640 ? -137 : width < 650 ? -141 : width < 660 ? -144 : width < 670 ? -148 : width < 680 ? -151 : width < 690 ? -155 : width < 700 ? -157 : width < 710 ? -162 : width < 720 ? -164 : width < 730 ? -167 : width < 740 ? -169 : width < 750 ? -171 : width < 760 ? -174 : width < 769 ? -176 : width < 800 ? -210 : width < 825 ? -225 : width < 850 ? -245 : width < 875 ? -244 : width < 900 ? -250 : width < 1000 ? -260 : width < 1100 ? -306 : width < 1200 ? -312 : width < 1225 ? -318 : width < 1250 ? -314 : width < 1275 ? -310 : width < 1300 ? -306 : width < 1350 ? -312 : width < 1400 ? -310 : width < 1450 ? -315 : width < 1500 ? -326 : width < 1550 ? -338 : width < 1600 ? -350 : width < 1650 ? -365 : width < 1700 ? -375 : width < 1800 ? -400 : width < 1850 ? -450 : width < 1900 ? -470 : width < 2000 ? -480 : width < 2100 ? -520 : width < 2200 ? -550 : width < 2300 ? -590 : width < 2400 ? -620 : width < 2500 ? -650 : width < 2600 ? -680 : width < 2700 ? -710 : width < 2800 ? -740 : width < 2900 ? -770 : width < 3000 ? -800 : width < 3100 ? -850 : width < 3200 ? -860 : width < 3300 ? -900 : width < 3400 ? -910 : width < 3500 ? -920 : width < 3600 ? -930 : width < 3800 ? -950 : width < 4000 ? -980 : width < 4200 ? -1020 : width < 4400 ? -1060 : width < 4600 ? -1120 : width < 4800 ? -1160 : width < 5000 ? -1200 : width < 5200 ? -1276 : width < 5500 ? -1320 : width < 5600 ? -1350 : width < 5800 ? -1400 : -1500))
    .attr("y", (width < 300 ? 109 : width < 310 ? 113 : width < 320 ? 117 : width < 330 ? 121 : width < 340 ? 125 : width < 350 ? 129 : width < 360 ? 133 : width < 370 ? 137 : width < 380 ? 141 : width < 390 ? 145 : width < 400 ? 151 : width < 410 ? 160 : width < 420 ? 166 : width < 430 ? 170 : width < 440 ? 174 : width < 450 ? 178 : width < 460 ? 182 : width < 470 ? 186 : width < 480 ? 188 : width < 490 ? 191 : width < 500 ? 194 : width < 510 ? 198 : width < 520 ? 204 : width < 530 ? 210 : width < 540 ? 216.5 : width < 550 ? 221 : width < 560 ? 227 : width < 570 ? 233 : width < 580 ? 239 : width < 590 ? 247 : width < 600 ? 254 : width < 610 ? 259 : width < 620 ? 267 : width < 630 ? 271 : width < 640 ? 275 : width < 650 ? 279 : width < 660 ? 284 : width < 670 ? 288 : width < 680 ? 292 : width < 690 ? 296 : width < 700 ? 300 : width < 710 ? 305 : width < 720 ? 309 : width < 730 ? 311 : width < 740 ? 316 : width < 750 ? 320 : width < 760 ? 323 : width < 769 ? 327 : width < 800 ? 360 : width < 825 ? 379 : width < 850 ? 399 : width < 875 ? 404 : width < 900 ? 410 : width < 950 ? 416 : width < 1000 ? 420 : width < 1050 ? 500 : width < 1100 ? 504 : width < 1200 ? 512 : width < 1225 ? 497 : width < 1250 ? 488 : width < 1275 ? 478 : width < 1300 ? 472 : width < 1350 ? 479 : width < 1400 ? 478 : width < 1450 ? 477 : width < 1500 ? 482 : width < 1550 ? 491 : width < 1600 ? 500 : width < 1650 ? 500 : width < 1700 ? 522 : width < 1800 ? 564 : width < 1850 ? 590 : width < 1900 ? 624 : width < 2000 ? 640 : width < 2100 ? 680 : width < 2200 ? 718 : width < 2300 ? 744 : width < 2400 ? 784 : width < 2500 ? 800 : width < 2600 ? 840 : width < 2700 ? 884 : width < 2800 ? 914 : width < 2900 ? 952 : width < 3000 ? 984 : width < 3100 ? 1022 : width < 3200 ? 1052 : width < 3300 ? 1102 : width < 3400 ? 1142 : width < 3500 ? 1152 : width < 3600 ? 1160 : width < 3800 ? 1180 : width < 4000 ? 1200 : width < 4200 ? 1255 : width < 4400 ? 1306 : width < 4600 ? 1370 : width < 4800 ? 1430 : width < 5000 ? 1500 : width < 5200 ? 1580 : width < 5500 ? 1658 : width < 5600 ? 1690 : width < 5800 ? 1760 : 1800))
    .attr("rx", 5)
    .attr("width", fontSize * (width < 300 ? .3 : width < 400 ? .32 : width < 490 ? .36 : width < 500 ? .4 : width < 540 ? .4 : width < 550 ? .61 : width < 600 ? .62 : width < 660 ? .63 : width < 680 ? .64 : width < 720 ? .7 : width < 750 ? .75 : width < 1200 ? .8 : width < 1600 ? .98 : width < 1800 ? 1.2 : width < 2000 ? 1.4 : width < 2200 ? 1.6 : width < 2400 ? 1.8 : width < 5600 ? 1.9 : width < 5800 ? 1.9 : 2) + majwid / 100)
    .attr("height", fontSize * (width < 300 ? .3 : width < 400 ? .32 : width < 490 ? .36 : width < 500 ? .4 : width < 540 ? .4 : width < 550 ? .61 : width < 600 ? .62 : width < 660 ? .63 : width < 680 ? .64 : width < 720 ? .7 : width < 750 ? .75 : width < 1200 ? .8 : width < 1600 ? .98 : width < 1800 ? 1.2 : width < 2000 ? 1.4 : width < 2200 ? 1.6 : width < 2400 ? 1.8 : width < 5600 ? 1.9 : width < 5800 ? 1.9 : 2) + majwid / 100)
    .attr("fill", mapcolors.night);
  legend
    .append("text")
    .attr("x", (width < 300 ? -10 : width < 310 ? -12 : width < 320 ? -14 : width < 330 ? -16 : width < 340 ? -18 : width < 350 ? -20 : width < 360 ? -22 : width < 370 ? -24 : width < 380 ? -26 : width < 390 ? -28 : width < 400 ? -32 : width < 410 ? -39 : width < 420 ? -45 : width < 430 ? -47 : width < 440 ? -49 : width < 450 ? -51 : width < 460 ? -53 : width < 470 ? -55 : width < 480 ? -57 : width < 490 ? -59 : width < 500 ? -60 : width < 510 ? -64 : width < 520 ? -68 : width < 530 ? -72 : width < 540 ? -79 : width < 550 ? -83 : width < 560 ? -88 : width < 570 ? -92 : width < 580 ? -96 : width < 590 ? -100 : width < 600 ? -104 : width < 610 ? -108 : width < 620 ? -112 : width < 630 ? -116 : width < 640 ? -120 : width < 650 ? -124 : width < 660 ? -127 : width < 670 ? -130 : width < 680 ? -133 : width < 690 ? -137 : width < 700 ? -139 : width < 710 ? -144 : width < 720 ? -146 : width < 730 ? -148 : width < 740 ? -150 : width < 750 ? -152 : width < 760 ? -154 : width < 769 ? -156 : width < 800 ? -188 : width < 825 ? -203 : width < 850 ? -223 : width < 875 ? -222 : width < 900 ? -228 : width < 1000 ? -236 : width < 1100 ? -282 : width < 1200 ? -288 : width < 1225 ? -290 : width < 1250 ? -286 : width < 1275 ? -282 : width < 1300 ? -278 : width < 1350 ? -282 : width < 1400 ? -281 : width < 1450 ? -286 : width < 1500 ? -296 : width < 1550 ? -307 : width < 1600 ? -318 : width < 1650 ? -328 : width < 1700 ? -338 : width < 1800 ? -360 : width < 1850 ? -410 : width < 1900 ? -425 : width < 2000 ? -435 : width < 2100 ? -470 : width < 2200 ? -500 : width < 2300 ? -535 : width < 2400 ? -560 : width < 2500 ? -590 : width < 2600 ? -620 : width < 2700 ? -650 : width < 2800 ? -680 : width < 2900 ? -710 : width < 3000 ? -740 : width < 3100 ? -785 : width < 3200 ? -795 : width < 3300 ? -830 : width < 3400 ? -840 : width < 3500 ? -850 : width < 3600 ? -860 : width < 3800 ? -880 : width < 4000 ? -900 : width < 4200 ? -940 : width < 4400 ? -980 : width < 4600 ? -1040 : width < 4800 ? -1075 : width < 5000 ? -1115 : width < 5200 ? -1184 : width < 5500 ? -1224 : width < 5600 ? -1252 : width < 5800 ? -1300 : -1400))
    .attr("y", (width < 300 ? 116 : width < 310 ? 120.4 : width < 320 ? 124.5 : width < 330 ? 128.6 : width < 340 ? 132.8 : width < 350 ? 136.6 : width < 360 ? 140.5 : width < 370 ? 145 : width < 380 ? 149 : width < 390 ? 153 : width < 400 ? 159 : width < 410 ? 168.5 : width < 420 ? 174.5 : width < 430 ? 178.5 : width < 440 ? 182.5 : width < 450 ? 187 : width < 460 ? 191 : width < 470 ? 195 : width < 480 ? 197 : width < 490 ? 200.5 : width < 500 ? 204 : width < 510 ? 208 : width < 520 ? 214 : width < 530 ? 220 : width < 540 ? 227 : width < 550 ? 233 : width < 560 ? 240 : width < 570 ? 246 : width < 580 ? 252 : width < 590 ? 260 : width < 600 ? 267 : width < 610 ? 272.5 : width < 620 ? 281 : width < 630 ? 285 : width < 640 ? 289 : width < 650 ? 293.5 : width < 660 ? 298.5 : width < 670 ? 303 : width < 680 ? 307 : width < 690 ? 312 : width < 700 ? 316 : width < 710 ? 321 : width < 720 ? 325 : width < 730 ? 328 : width < 740 ? 333 : width < 750 ? 337 : width < 760 ? 341 : width < 769 ? 345 : width < 800 ? 379 : width < 825 ? 399 : width < 850 ? 419 : width < 875 ? 425 : width < 900 ? 431 : width < 950 ? 437 : width < 1000 ? 442 : width < 1050 ? 522 : width < 1100 ? 526 : width < 1125 ? 534.5 : width < 1200 ? 535 : width < 1225 ? 523 : width < 1250 ? 514 : width < 1275 ? 504 : width < 1300 ? 498 : width < 1350 ? 505 : width < 1400 ? 505 : width < 1450 ? 506 : width < 1500 ? 511 : width < 1550 ? 521 : width < 1600 ? 530 : width < 1650 ? 531 : width < 1700 ? 554 : width < 1800 ? 598 : width < 1825 ? 628 : width < 1850 ? 629 : width < 1900 ? 663 : width < 2000 ? 680 : width < 2100 ? 725 : width < 2150 ? 763 : width < 2200 ? 764 : width < 2300 ? 794 : width < 2400 ? 835 : width < 2500 ? 855 : width < 2600 ? 896 : width < 2700 ? 943 : width < 2800 ? 975 : width < 2900 ? 1014 : width < 3000 ? 1047 : width < 3100 ? 1088 : width < 3200 ? 1120 : width < 3300 ? 1170 : width < 3400 ? 1210 : width < 3500 ? 1220 : width < 3600 ? 1230 : width < 3800 ? 1250 : width < 4000 ? 1273 : width < 4200 ? 1330 : width < 4400 ? 1386 : width < 4600 ? 1453 : width < 4800 ? 1515 : width < 5000 ? 1585 : width < 5200 ? 1668 : width < 5300 ? 1746 : width < 5500 ? 1750 : width < 5600 ? 1783 : width < 5800 ? 1854 : 1908))
    .attr("font-size", fontSize * (width < 480 ? .46 : width < 490 ? .48 : width < 500 ? .50 : width < 510 ? .52 : width < 520 ? .54 : width < 530 ? .56 : width < 540 ? .58 : width < 550 ? .60 : width < 560 ? .62 : width < 570 ? .64 : width < 580 ? .66 : width < 590 ? .68 : width < 600 ? .70 : width < 610 ? .72 : width < 620 ? .74 : width < 630 ? .76 : width < 640 ? .78 : width < 650 ? .80 : width < 660 ? .82 : width < 670 ? .89 : width < 680 ? .9 : width < 690 ? .91 : width < 700 ? .92 : width < 710 ? .94 : width < 720 ? .96 : width < 730 ? .98 : width < 740 ? 1 : width < 750 ? 1.02 : width < 760 ? 1.04 : width < 769 ? 1.05 : width < 800 ? 1.2 : width < 1200 ? 1.4 : width < 1400 ? 1.5 : width < 1600 ? 1.75 : width < 1800 ? 2 : width < 2000 ? 2.5 : width < 2200 ? 3 : width < 2400 ? 3.5 : width < 2600 ? 4 : width < 3000 ? 4.5 : width < 4200 ? 5 : width < 4400 ? 5.5 : width < 5800 ? 6 : 8) + majwid / 100)
    .attr("font-family", "sans-serif")
    .text("Night");
  legend
    .append("rect")
    .attr("x", (width < 300 ? -19 : width < 310 ? -21 : width < 320 ? -23 : width < 330 ? -25 : width < 340 ? -27 : width < 350 ? -29 : width < 360 ? -31 : width < 370 ? -33 : width < 380 ? -35 : width < 390 ? -37 : width < 400 ? -41 : width < 410 ? -49 : width < 420 ? -55 : width < 430 ? -57 : width < 440 ? -60 : width < 450 ? -62 : width < 460 ? -64 : width < 470 ? -66 : width < 480 ? -68 : width < 490 ? -70 : width < 500 ? -72 : width < 510 ? -77 : width < 520 ? -81 : width < 530 ? -85 : width < 540 ? -92 : width < 550 ? -98 : width < 560 ? -105 : width < 570 ? -109 : width < 580 ? -113 : width < 590 ? -117 : width < 600 ? -121 : width < 610 ? -125 : width < 620 ? -129 : width < 630 ? -133 : width < 640 ? -137 : width < 650 ? -141 : width < 660 ? -144 : width < 670 ? -148 : width < 680 ? -151 : width < 690 ? -155 : width < 700 ? -157 : width < 710 ? -162 : width < 720 ? -164 : width < 730 ? -167 : width < 740 ? -169 : width < 750 ? -171 : width < 760 ? -174 : width < 769 ? -176 : width < 800 ? -210 : width < 825 ? -225 : width < 850 ? -245 : width < 875 ? -244 : width < 900 ? -250 : width < 1000 ? -260 : width < 1100 ? -306 : width < 1200 ? -312 : width < 1225 ? -318 : width < 1250 ? -314 : width < 1275 ? -310 : width < 1300 ? -306 : width < 1350 ? -312 : width < 1400 ? -310 : width < 1450 ? -315 : width < 1500 ? -326 : width < 1550 ? -338 : width < 1600 ? -350 : width < 1650 ? -365 : width < 1700 ? -375 : width < 1800 ? -400 : width < 1850 ? -450 : width < 1900 ? -470 : width < 2000 ? -480 : width < 2100 ? -520 : width < 2200 ? -550 : width < 2300 ? -590 : width < 2400 ? -620 : width < 2500 ? -650 : width < 2600 ? -680 : width < 2700 ? -710 : width < 2800 ? -740 : width < 2900 ? -770 : width < 3000 ? -800 : width < 3100 ? -850 : width < 3200 ? -860 : width < 3300 ? -900 : width < 3400 ? -910 : width < 3500 ? -920 : width < 3600 ? -930 : width < 3800 ? -950 : width < 4000 ? -980 : width < 4200 ? -1020 : width < 4400 ? -1060 : width < 4600 ? -1120 : width < 4800 ? -1160 : width < 5000 ? -1200 : width < 5200 ? -1276 : width < 5500 ? -1320 : width < 5600 ? -1350 : width < 5800 ? -1400 : -1500))
    .attr("y", (width < 300 ? 120 : width < 310 ? 124 : width < 320 ? 128 : width < 330 ? 132 : width < 340 ? 136 : width < 350 ? 140 : width < 360 ? 144 : width < 370 ? 148 : width < 380 ? 152 : width < 390 ? 156 : width < 400 ? 162 : width < 410 ? 173 : width < 420 ? 179 : width < 430 ? 183 : width < 440 ? 187 : width < 450 ? 191 : width < 460 ? 195 : width < 470 ? 199 : width < 480 ? 201 : width < 490 ? 204 : width < 500 ? 207 : width < 510 ? 213 : width < 520 ? 219 : width < 530 ? 225 : width < 540 ? 231.5 : width < 550 ? 239 : width < 560 ? 245 : width < 570 ? 251 : width < 580 ? 257 : width < 590 ? 265 : width < 600 ? 272 : width < 610 ? 281 : width < 620 ? 289 : width < 630 ? 293 : width < 640 ? 297 : width < 650 ? 301 : width < 660 ? 306 : width < 670 ? 310 : width < 680 ? 314 : width < 690 ? 318 : width < 700 ? 322 : width < 710 ? 327 : width < 720 ? 331 : width < 730 ? 334 : width < 740 ? 339 : width < 750 ? 343 : width < 760 ? 346 : width < 769 ? 350 : width < 800 ? 386 : width < 825 ? 405 : width < 850 ? 425 : width < 875 ? 432 : width < 900 ? 438 : width < 950 ? 446 : width < 1000 ? 450 : width < 1050 ? 530 : width < 1100 ? 538 : width < 1200 ? 545 : width < 1225 ? 532 : width < 1250 ? 527 : width < 1275 ? 513 : width < 1300 ? 512 : width < 1350 ? 519 : width < 1400 ? 512 : width < 1450 ? 517 : width < 1500 ? 526 : width < 1550 ? 536 : width < 1600 ? 545 : width < 1650 ? 545 : width < 1700 ? 568 : width < 1800 ? 610 : width < 1850 ? 645 : width < 1900 ? 680 : width < 2000 ? 700 : width < 2100 ? 746 : width < 2200 ? 782 : width < 2300 ? 812 : width < 2400 ? 852 : width < 2500 ? 885 : width < 2600 ? 925 : width < 2700 ? 980 : width < 2800 ? 1010 : width < 2900 ? 1052 : width < 3000 ? 1080 : width < 3100 ? 1114 : width < 3200 ? 1164 : width < 3300 ? 1212 : width < 3400 ? 1252 : width < 3500 ? 1262 : width < 3600 ? 1280 : width < 3800 ? 1299 : width < 4000 ? 1330 : width < 4200 ? 1385 : width < 4400 ? 1440 : width < 4600 ? 1510 : width < 4800 ? 1580 : width < 5000 ? 1650 : width < 5200 ? 1725 : width < 5500 ? 1808 : width < 5600 ? 1840 : width < 5800 ? 1910 : 1982))
    .attr("rx", 5)
    .attr("width", fontSize * (width < 300 ? .3 : width < 400 ? .32 : width < 490 ? .36 : width < 500 ? .4 : width < 540 ? .4 : width < 550 ? .61 : width < 600 ? .62 : width < 660 ? .63 : width < 680 ? .64 : width < 720 ? .7 : width < 750 ? .75 : width < 1200 ? .8 : width < 1600 ? .98 : width < 1800 ? 1.2 : width < 2000 ? 1.4 : width < 2200 ? 1.6 : width < 2400 ? 1.8 : width < 5600 ? 1.9 : width < 5800 ? 1.9 : 2) + majwid / 100)
    .attr("height", fontSize * (width < 300 ? .3 : width < 400 ? .32 : width < 490 ? .36 : width < 500 ? .4 : width < 540 ? .4 : width < 550 ? .61 : width < 600 ? .62 : width < 660 ? .63 : width < 680 ? .64 : width < 720 ? .7 : width < 750 ? .75 : width < 1200 ? .8 : width < 1600 ? .98 : width < 1800 ? 1.2 : width < 2000 ? 1.4 : width < 2200 ? 1.6 : width < 2400 ? 1.8 : width < 5600 ? 1.9 : width < 5800 ? 1.9 : 2) + majwid / 100)
    .attr("fill", mapcolors.day);
  legend
    .append("text")
    .attr("x", (width < 300 ? -10 : width < 310 ? -12 : width < 320 ? -14 : width < 330 ? -16 : width < 340 ? -18 : width < 350 ? -20 : width < 360 ? -22 : width < 370 ? -24 : width < 380 ? -26 : width < 390 ? -28 : width < 400 ? -32 : width < 410 ? -39 : width < 420 ? -45 : width < 430 ? -47 : width < 440 ? -49 : width < 450 ? -51 : width < 460 ? -53 : width < 470 ? -55 : width < 480 ? -57 : width < 490 ? -59 : width < 500 ? -60 : width < 510 ? -64 : width < 520 ? -68 : width < 530 ? -72 : width < 540 ? -79 : width < 550 ? -83 : width < 560 ? -88 : width < 570 ? -92 : width < 580 ? -96 : width < 590 ? -100 : width < 600 ? -104 : width < 610 ? -108 : width < 620 ? -112 : width < 630 ? -116 : width < 640 ? -120 : width < 650 ? -124 : width < 660 ? -127 : width < 670 ? -130 : width < 680 ? -133 : width < 690 ? -137 : width < 700 ? -139 : width < 710 ? -144 : width < 720 ? -146 : width < 730 ? -148 : width < 740 ? -150 : width < 750 ? -152 : width < 760 ? -154 : width < 769 ? -156 : width < 800 ? -188 : width < 825 ? -203 : width < 850 ? -223 : width < 875 ? -222 : width < 900 ? -228 : width < 1000 ? -236 : width < 1100 ? -282 : width < 1200 ? -288 : width < 1225 ? -290 : width < 1250 ? -286 : width < 1275 ? -282 : width < 1300 ? -278 : width < 1350 ? -282 : width < 1400 ? -281 : width < 1450 ? -286 : width < 1500 ? -296 : width < 1550 ? -307 : width < 1600 ? -318 : width < 1650 ? -328 : width < 1700 ? -338 : width < 1800 ? -360 : width < 1850 ? -410 : width < 1900 ? -425 : width < 2000 ? -435 : width < 2100 ? -470 : width < 2200 ? -500 : width < 2300 ? -535 : width < 2400 ? -560 : width < 2500 ? -590 : width < 2600 ? -620 : width < 2700 ? -650 : width < 2800 ? -680 : width < 2900 ? -710 : width < 3000 ? -740 : width < 3100 ? -785 : width < 3200 ? -795 : width < 3300 ? -830 : width < 3400 ? -840 : width < 3500 ? -850 : width < 3600 ? -860 : width < 3800 ? -880 : width < 4000 ? -900 : width < 4200 ? -940 : width < 4400 ? -980 : width < 4600 ? -1040 : width < 4800 ? -1075 : width < 5000 ? -1115 : width < 5200 ? -1184 : width < 5500 ? -1224 : width < 5600 ? -1252 : width < 5800 ? -1300 : -1400))
    .attr("y", (width < 300 ? 127 : width < 310 ? 131.4 : width < 320 ? 135.5 : width < 330 ? 139.6 : width < 340 ? 143.8 : width < 350 ? 147.6 : width < 360 ? 151.5 : width < 370 ? 156 : width < 380 ? 160 : width < 390 ? 164 : width < 400 ? 170 : width < 410 ? 181.5 : width < 420 ? 187.5 : width < 430 ? 191.5 : width < 440 ? 195.5 : width < 450 ? 200 : width < 460 ? 204 : width < 470 ? 208 : width < 480 ? 210 : width < 490 ? 213.5 : width < 500 ? 217 : width < 510 ? 223 : width < 520 ? 229 : width < 530 ? 235 : width < 540 ? 242 : width < 550 ? 251 : width < 560 ? 258 : width < 570 ? 264 : width < 580 ? 270 : width < 590 ? 278 : width < 600 ? 285 : width < 610 ? 294.5 : width < 620 ? 303 : width < 630 ? 307 : width < 640 ? 311 : width < 650 ? 315.5 : width < 660 ? 320.5 : width < 670 ? 325 : width < 680 ? 329 : width < 690 ? 334 : width < 700 ? 338 : width < 710 ? 343 : width < 720 ? 347 : width < 730 ? 351 : width < 740 ? 356 : width < 750 ? 360 : width < 760 ? 364 : width < 769 ? 368 : width < 800 ? 405 : width < 825 ? 425 : width < 850 ? 445 : width < 875 ? 453 : width < 900 ? 459 : width < 950 ? 467 : width < 1000 ? 471 : width < 1050 ? 552 : width < 1100 ? 560 : width < 1125 ? 567.5 : width < 1200 ? 568 : width < 1225 ? 557 : width < 1250 ? 552 : width < 1275 ? 539 : width < 1300 ? 538 : width < 1350 ? 545 : width < 1400 ? 539 : width < 1450 ? 545 : width < 1500 ? 555 : width < 1550 ? 565 : width < 1600 ? 574 : width < 1650 ? 578 : width < 1700 ? 602 : width < 1750 ? 644 : width < 1800 ? 644 : width < 1825 ? 683 : width < 1850 ? 684 : width < 1900 ? 719 : width < 2000 ? 739 : width < 2100 ? 791 : width < 2150 ? 827 : width < 2200 ? 828 : width < 2300 ? 862 : width < 2400 ? 903 : width < 2500 ? 940 : width < 2600 ? 980 : width < 2700 ? 1039 : width < 2800 ? 1070 : width < 2900 ? 1112 : width < 3000 ? 1141 : width < 3100 ? 1180 : width < 3200 ? 1230 : width < 3300 ? 1279 : width < 3400 ? 1320 : width < 3500 ? 1330 : width < 3600 ? 1350 : width < 3800 ? 1372 : width < 4000 ? 1402 : width < 4200 ? 1460 : width < 4400 ? 1519 : width < 4600 ? 1591 : width < 4800 ? 1664 : width < 5000 ? 1735 : width < 5200 ? 1812 : width < 5300 ? 1894 : width < 5500 ? 1900 : width < 5600 ? 1932 : width < 5800 ? 2004 : 2090))
    .attr("font-size", fontSize * (width < 480 ? .46 : width < 490 ? .48 : width < 500 ? .50 : width < 510 ? .52 : width < 520 ? .54 : width < 530 ? .56 : width < 540 ? .58 : width < 550 ? .60 : width < 560 ? .62 : width < 570 ? .64 : width < 580 ? .66 : width < 590 ? .68 : width < 600 ? .70 : width < 610 ? .72 : width < 620 ? .74 : width < 630 ? .76 : width < 640 ? .78 : width < 650 ? .80 : width < 660 ? .82 : width < 670 ? .89 : width < 680 ? .9 : width < 690 ? .91 : width < 700 ? .92 : width < 710 ? .94 : width < 720 ? .96 : width < 730 ? .98 : width < 740 ? 1 : width < 750 ? 1.02 : width < 760 ? 1.04 : width < 769 ? 1.05 : width < 800 ? 1.2 : width < 1200 ? 1.4 : width < 1400 ? 1.5 : width < 1600 ? 1.75 : width < 1800 ? 2 : width < 2000 ? 2.5 : width < 2200 ? 3 : width < 2400 ? 3.5 : width < 2600 ? 4 : width < 3000 ? 4.5 : width < 4200 ? 5 : width < 4400 ? 5.5 : width < 5800 ? 6 : 8) + majwid / 100)
    .attr("font-family", "sans-serif")
    .text("Day");
  /* Time and date controls */
  const dateLine = root.append("g");
  const updateControlPositions = () => {
    dateLine
      .select("line")
      .attr("y1", yScale(0))
      .attr("x1", xScale(date))
      .attr("y2", yScale(24))
      .attr("x2", xScale(date));
    dateLine
      .select("rect")
      .attr("y", yScale(0))
      .attr("width", width < 500 ? 10 : width < 1000 ? 20 : width < 2000 ? 40 : width < 3000 ? 60 : width < 4000 ? 80 : width < 5500 ? 110 : 120)
      .attr("x", xScale(date) - (width < 500 ? 2.5 : width < 1000 ? 5 : width < 2000 ? 10 : width < 3000 ? 15 : width < 4000 ? 20 : width < 5000 ? 25 : 30));
    root
      .select("#time-control")
      .attr("cy", yScale(hour))
      .attr("cx", xScale(date));
  };
  const dispatchDateHourChange = () => {
    const detail = { date, hour };
    const changeEvent = new CustomEvent(EventType.DateHourChange, {
      detail,
      bubbles: true
    });
    root.node().dispatchEvent(changeEvent);
  };
  const handleDateLineDrag = ({ x }) => {
    date = xScale.invert(x);
    updateControlPositions();
    dispatchDateHourChange();
  };
  const handleTimeCircleDrag = ({ y }) => {
    hour = yScale.invert(y);
    updateControlPositions();
    dispatchDateHourChange();
  };
  dateLine.append("line").attr("stroke-width", (width < 400 ? 3 : width < 500 ? 4 : width < 600 ? 5 : width < 700 ? 6 : width < 800 ? 7 : width < 900 ? 8 : width < 1000 ? 9 : width < 1100 ? 10 : width < 1200 ? 11 : width < 1300 ? 12 : width < 1400 ? 14 : width < 1500 ? 16 : width < 1600 ? 18 : width < 1700 ? 20 : width < 1800 ? 22 : width < 1900 ? 24 : width < 2000 ? 28 : width < 2300 ? 32 : width < 2600 ? 36 : width < 3200 ? 40 : width < 3600 ? 44 : width < 3800 ? 48 : width < 4400 ? 50 : width < 4400 ? 54 : width < 5000 ? 58 : width < 5600 ? 60 : majwid / 88)).attr("stroke", "red");
  dateLine
    .append("rect")
    .attr("height", chartWidth)
    .attr("width", 8)
    .attr("fill", "rgba(0, 0, 0, 0)")
    .style("cursor", "row-resize")
    .call(d3.drag().on("drag", handleDateLineDrag));
  root
    .append("circle")
    .attr("id", "time-control")
    .attr("r", (width < 300 ? 5 : width < 400 ? 6 : width < 500 ? 7 : width < 600 ? 8 : width < 700 ? 10 : width < 800 ? 12 : width < 900 ? 14 : width < 1000 ? 16 : width < 1100 ? 18 : width < 1200 ? 20 : width < 1300 ? 22 : width < 1400 ? 24 : width < 1500 ? 26 : width < 1600 ? 28 : width < 1700 ? 30 : width < 1800 ? 32 : width < 1800 ? 34 : width < 1900 ? 36 : width < 2000 ? 38 : width < 2300 ? 42 : width < 2600 ? 46 : width < 3200 ? 50 : width < 3600 ? 54 : width < 3800 ? 60 : width < 4000 ? 66 : width < 4200 ? 72 : width < 4400 ? 78 : width < 5000 ? 84 : width < 5600 ? 90 : majwid / 59))
    .attr("fill", "red")
    .attr("stroke-width", width < 300 ? .3 : width < 400 ? .4 : width < 500 ? .5 : width < 600 ? .6 : width < 700 ? .7 : width < 800 ? .8 : width < 900 ? .9 : width < 1000 ? 1 : width < 1100 ? 1.1 : width < 1200 ? 1.2 : width < 1300 ? 1.3 : width < 1400 ? 1.4 : width < 1500 ? 1.5 : width < 1600 ? 1.6 : width < 1700 ? 1.7 : width < 1800 ? 1.8 : width < 1900 ? 1.9 : width < 2000 ? 2.0 : width < 2100 ? 2.1 : width < 2200 ? 2.2 : width < 2300 ? 2.3 : width < 2400 ? 2.4 : width < 2500 ? 2.5 : width < 2600 ? 2.6 : width < 2700 ? 2.7 : width < 2800 ? 2.8 : width < 2900 ? 2.9 : width < 3000 ? 3.0 : width < 3100 ? 3.1 : width < 3200 ? 3.2 : width < 3300 ? 3.3 : width < 3400 ? 3.4 : width < 3500 ? 3.5 : width < 3600 ? 3.6 : width < 3700 ? 3.7 : width < 3800 ? 3.8 : width < 3900 ? 3.9 : width < 4000 ? 4.0 : width < 4100 ? 4.1 : width < 4200 ? 4.2 : width < 4300 ? 4.3 : width < 4400 ? 4.4 : width < 4500 ? 4.5 : width < 4600 ? 4.6 : width < 4700 ? 4.7 : width < 4800 ? 4.8 : width < 4900 ? 4.9 : width < 5000 ? 5.0 : width < 5100 ? 5.1 : width < 5200 ? 5.2 : width < 5300 ? 5.3 : width < 5400 ? 5.4 : width < 5500 ? 5.5 : width < 5600 ? 5.6 : majwid / 1116)
    .attr("stroke", "black")
    .style("cursor", "pointer")
    .call(d3.drag().on("drag", handleTimeCircleDrag));
  updateControlPositions();
}
fontSize = 14;
getSolarAngle = (date) => (dayOfYear(date) + 10) / 365 * Math.PI * 2 - Math.PI / 2;
/*
 * Formulas uses the CBM model as reviewed here:
 * https://www.ikhebeenvraag.be/mediastorage/FSDocument/171/Forsythe+-+A+model+comparison+for+daylength+as+a+function+of+latitude+and+day+of+year+-+1995.pdf
 */
dayLength = (date, latitude) => {
  const yearStart = new Date(date.getFullYear(), 0, 1);
  const dayOfYear = Math.floor((date.getTime() - yearStart.getTime())/86400000) + 1;
  const revAngle = 0.2163108 + 2 * Math.atan(0.9671396 * Math.tan(0.00860 * (dayOfYear - 186)));
  const decAngle = Math.asin(0.39795 * Math.cos(revAngle));
  /* daylight coefficient selected for apparent sunrise/sunset */
  const p = 0.8333
  const intResult =
    (Math.sin((p * Math.PI) / 180) +
      Math.sin((latitude * Math.PI) / 180) * Math.sin(decAngle)) /
    (Math.cos((latitude * Math.PI) / 180) * Math.cos(decAngle));
  if (intResult >= 1) return 24;
  if (intResult <= -1) return 0;
  return 24 - 24 * Math.acos(intResult) / Math.PI;
}
yearDates = (year) => {
  const startDate = new Date(year, 0, 1+60);
  const endDate = new Date(year + 1, 0, 1+60);
  return d3.timeDay.range(startDate, endDate);
}
height = {
  const [[x0, y0], [x1, y1]] = d3.geoPath(projection.fitWidth(width, sphere)).bounds(sphere);
  const dy = Math.ceil(y1 - y0), l = Math.min(Math.ceil(x1 - x0), dy);
  projection.scale(projection.scale() * (l - 1) / l).precision(0.2);
  return dy;
}
sphere = ({type: "Sphere"})
selectedProjection = select ? select.value() : d3.geoEquirectangular()
projection = {
  let proj = selectedProjection;
  if (proj.rotate) proj.rotate([-turn2long(yaw), -turn2degr(pitch), turn2degr(roll)]);
  return proj;
}
// https://observablehq.com/@fil/d3-projections
projections = [
  { name: "Airocean", value: d3.geoAirocean },
  { name: "Airy’s minimum error", value: d3.geoAiry },
  { name: "Aitoff", value: d3.geoAitoff },
  { name: "American polyconic", value: d3.geoPolyconic },
  { name: "Armadillo", value: d3.geoArmadillo, options: { clip: { type: "Sphere" } } },
  { name: "August", value: d3.geoAugust },
  { name: "azimuthal equal-area", value: d3.geoAzimuthalEqualArea },
  { name: "azimuthal equidistant", value: d3.geoAzimuthalEquidistant },
  { name: "Baker dinomic", value: d3.geoBaker },
  { name: "Berghaus’ star", value: d3.geoBerghaus, options: { clip: { type: "Sphere" } } },
  { name: "Bertin’s 1953", value: d3.geoBertin1953 },
  { name: "Boggs’ eumorphic", value: d3.geoBoggs },
  { name: "Boggs’ eumorphic (interrupted)", value: d3.geoInterruptedBoggs, options: { clip: { type: "Sphere" } } },
  { name: "Bonne", value: d3.geoBonne },
  { name: "Bottomley", value: d3.geoBottomley },
  { name: "Bromley", value: d3.geoBromley },
  { name: "Butterfly (gnomonic)", value: d3.geoPolyhedralButterfly },
  { name: "Butterfly (Collignon)", value: d3.geoPolyhedralCollignon },
  { name: "Butterfly (Waterman)", value: d3.geoPolyhedralWaterman },
  { name: "Cahill-Keyes", value: d3.geoCahillKeyes },
  { name: "Collignon", value: d3.geoCollignon },
  { name: "conic equal-area", value: d3.geoConicEqualArea },
  { name: "conic equidistant", value: d3.geoConicEquidistant },
  { name: "Craig retroazimuthal", value: d3.geoCraig },
  { name: "Craster parabolic", value: d3.geoCraster },
  { name: "Cox", value: d3.geoCox },
  { name: "cubic", value: d3.geoCubic },
  { name: "cylindrical equal-area", value: d3.geoCylindricalEqualArea },
  { name: "cylindrical stereographic", value: d3.geoCylindricalStereographic },
  { name: "dodecahedral", value: d3.geoDodecahedral },
  { name: "Eckert I", value: d3.geoEckert1 },
  { name: "Eckert II", value: d3.geoEckert2 },
  { name: "Eckert III", value: d3.geoEckert3 },
  { name: "Eckert IV", value: d3.geoEckert4 },
  { name: "Eckert V", value: d3.geoEckert5 },
  { name: "Eckert VI", value: d3.geoEckert6 },
  { name: "Eisenlohr conformal", value: d3.geoEisenlohr },
  { name: "Equal Earth", value: d3.geoEqualEarth },
  { name: "Equirectangular (plate carrée)", value: d3.geoEquirectangular },
  { name: "Fahey pseudocylindrical", value: d3.geoFahey },
  { name: "flat-polar parabolic", value: d3.geoMtFlatPolarParabolic },
  { name: "flat-polar quartic", value: d3.geoMtFlatPolarQuartic },
  { name: "flat-polar sinusoidal", value: d3.geoMtFlatPolarSinusoidal },
  { name: "Foucaut’s stereographic equivalent", value: d3.geoFoucaut },
  { name: "Foucaut’s sinusoidal", value: d3.geoFoucautSinusoidal },
  { name: "general perspective", value: d3.geoSatellite },
  { name: "Gingery", value: d3.geoGingery, options: { clip: { type: "Sphere" } } },
  { name: "Ginzburg V", value: d3.geoGinzburg5 },
  { name: "Ginzburg VI", value: d3.geoGinzburg6 },
  { name: "Ginzburg VIII", value: d3.geoGinzburg8 },
  { name: "Ginzburg IX", value: d3.geoGinzburg9 },
  { name: "Goode’s homolosine", value: d3.geoHomolosine},
  { name: "Goode’s homolosine (interrupted)", value: d3.geoInterruptedHomolosine, options: { clip: { type: "Sphere" } }  },
  { name: "gnomonic", value: d3.geoGnomonic },
  { name: "Gringorten square", value: d3.geoGringorten },
  { name: "Gringorten quincuncial", value: d3.geoGringortenQuincuncial },
  { name: "Guyou square", value: d3.geoGuyou },
  { name: "Hammer", value: d3.geoHammer },
  { name: "Hammer retroazimuthal", value: d3.geoHammerRetroazimuthal, options: { clip: { type: "Sphere" } } },
  { name: "HEALPix", value: d3.geoHealpix, options: { clip: { type: "Sphere" } } },
  { name: "Hill eucyclic", value: d3.geoHill },
  { name: "Hufnagel pseudocylindrical", value: d3.geoHufnagel },
  { name: "icosahedral", value: d3.geoIcosahedral },
  { name: "Imago", value: d3.geoImago },
  { name: "Kavrayskiy VII", value: d3.geoKavrayskiy7 },
  { name: "Lagrange conformal", value: d3.geoLagrange },
  { name: "Larrivée", value: d3.geoLarrivee },
  { name: "Laskowski tri-optimal", value: d3.geoLaskowski },
  { name: "Loximuthal", value: d3.geoLoximuthal },
  { name: "Mercator", value: d3.geoMercator },
  { name: "Miller cylindrical", value: d3.geoMiller },
  { name: "Mollweide", value: d3.geoMollweide },
  { name: "Mollweide (Goode’s interrupted)", value: d3.geoInterruptedMollweide, options: { clip: { type: "Sphere" } } },
  { name: "Mollweide (interrupted hemispheres)", value: d3.geoInterruptedMollweideHemispheres, options: { clip: { type: "Sphere" } } },
  { name: "Natural Earth", value: d3.geoNaturalEarth1 },
  { name: "Natural Earth II", value: d3.geoNaturalEarth2 },
  { name: "Nell–Hammer", value: d3.geoNellHammer },
  { name: "Nicolosi globular", value: d3.geoNicolosi },
  { name: "orthographic", value: d3.geoOrthographic },
  { name: "Patterson cylindrical", value: d3.geoPatterson },
  { name: "Peirce quincuncial", value: d3.geoPeirceQuincuncial },
  { name: "rectangular polyconic", value: d3.geoRectangularPolyconic },
  { name: "Robinson", value: d3.geoRobinson },
  { name: "sinusoidal", value: d3.geoSinusoidal },
  { name: "sinusoidal (interrupted)", value: d3.geoInterruptedSinusoidal, options: { clip: { type: "Sphere" } } },
  { name: "sinu-Mollweide", value: d3.geoSinuMollweide },
  { name: "sinu-Mollweide (interrupted)", value: d3.geoInterruptedSinuMollweide, options: { clip: { type: "Sphere" } } },
  { name: "stereographic", value: d3.geoStereographic },
  { name: "Lee’s tetrahedal", value: d3.geoTetrahedralLee },
  { name: "Times", value: d3.geoTimes },
  { name: "Tobler hyperelliptical", value: d3.geoHyperelliptical },
  { name: "transverse Mercator", value: d3.geoTransverseMercator },
  { name: "Van der Grinten", value: d3.geoVanDerGrinten },
  { name: "Van der Grinten II", value: d3.geoVanDerGrinten2 },
  { name: "Van der Grinten III", value: d3.geoVanDerGrinten3 },
  { name: "Van der Grinten IV", value: d3.geoVanDerGrinten4 },
  { name: "Wagner IV", value: d3.geoWagner4 },
  { name: "Wagner VI", value: d3.geoWagner6 },
  { name: "Wagner VII", value: d3.geoWagner7 },
  { name: "Werner", value: d3.geoBonne ? () => d3.geoBonne().parallel(90) : null },
  { name: "Wiechel", value: d3.geoWiechel },
  { name: "Winkel tripel", value: d3.geoWinkel3 }
]
EventType = ({
  LocationChange: "LOCATION_CHANGE",
  DateHourChange: "DATE_HOUR_CHANGE"
})
mapcolors = ({
  night: "#719fb6",
  day: "#ffe438",
  grid: "#4b6a79",
  ocean: "#adeeff",
  land: "#90ff7888",
  sun: "#ffb438"
})
toRadians = (val) => val * Math.PI / 180
toDegrees = (val) => val * 180 / Math.PI;
land = topojson.feature(world, world.objects.land);
d3 = require("d3@7", "d3-geo-projection@3")
function input(config) {
  let {
    form,
    type = "text",
    attributes = {},
    action,
    getValue,
    title,
    description,
    format,
    display,
    submit,
    options
  } = config;
  const wrapper = html`<div></div>`;
  if (!form)
    form = html`<form>
  <input name=input type=${type} />
  </form>`;
  Object.keys(attributes).forEach(key => {
    const val = attributes[key];
    if (val != null) form.input.setAttribute(key, val);
  });
  if (submit)
    form.append(
      html`<input name=submit type=submit style="margin: 0 0.75em" value="${
        typeof submit == "string" ? submit : "Submit"
      }" />`
    );
  form.append(
    html`<output name=output style="font: 14px Menlo, Monaco, Consolas, monospace; margin-left: 0.1em; text-align:center;"></output>`
  );
  if (title)
    form.prepend(
      html`<div style="font: 700 0.9rem sans-serif; margin-bottom: 3px;">${title}</div>`
    );
  if (description)
    form.append(
      html`<div style="font-size: 0.85rem; font-style: italic; margin-top: 3px;">${description}</div>`
    );
  if (format)
    format = typeof format === "function" ? format : d3format.format(format);
  if (action) {
    action(form);
  } else {
    const verb = submit
      ? "onsubmit"
      : type == "button"
      ? "onclick"
      : type == "checkbox" || type == "radio"
      ? "onchange"
      : "oninput";
    form[verb] = e => {
      e && e.preventDefault();
      const value = getValue ? getValue(form.input) : form.input.value;
      if (form.output) {
        const out = display ? display(value) : format ? format(value) : value;
        if (out instanceof window.Element) {
          while (form.output.hasChildNodes()) {
            form.output.removeChild(form.output.lastChild);
          }
          form.output.append(out);
        } else {
          form.output.value = out;
        }
      }
      form.value = value;
      if (verb !== "oninput")
        form.dispatchEvent(new CustomEvent("input", { bubbles: true }));
    };
    if (verb !== "oninput")
      wrapper.oninput = e => e && e.stopPropagation() && e.preventDefault();
    if (verb !== "onsubmit") form.onsubmit = e => e && e.preventDefault();
    form[verb]();
  }
  while (form.childNodes.length) {
    wrapper.appendChild(form.childNodes[0]);
  }
  form.append(wrapper);
  return form;
}
d3format = require("d3-format@1")
// https://observablehq.com/@enjalot/draggable-world-map-coordinates-input
function worldMapCoordinates(config = {}, dimensions) {
  const {
    value = [], title, description, width = dimensions[0]
  } = Array.isArray(config) ? {value: config[0]} : config;
  const height = dimensions[1];
  let [lon, lat] = value;
  lon = lon != null ? lon : null;
  lat = lat != null ? lat : null;
  const formEl = html`<form id="formEl" style="width: ${width}px;"></form>`;
  const context = DOM.context2d(width, height);
  const canvas = context.canvas;
  canvas.style.margin = `10px 0px 0px 0px`;
  const projection = config[1]
    .precision(0.1)
    .fitSize([width, height], { type: "Sphere" });
  const path = d3.geoPath(projection, context).pointRadius(2.5);
  formEl.append(canvas);
  function fillMesh(f) {
    context.beginPath();
    path(f);
    context.fillStyle = zonecolor(f.properties.zone);
    context.fill();
    context.innerHTML = `<title>${f.properties.places} ${f.properties.time_zone}</title>`;
  }
  function draw() {
    if (!utctoggle) {
      context.beginPath(); path({type: "Sphere"});
      context.fillStyle = window.darkmode ? "#007FFF" : mapcolors.ocean;
      context.fill();
      if (gridtoggle) {
        deczones.map((f, i) =>  {
          context.beginPath();
          path(f);
          context.fillStyle = hsla10[i];
          context.fill();
        })
      }
    }
    if (utctoggle) {
      zones.map(f => fillMesh(f))
    }
    context.beginPath();
    path(land);
    if (!utctoggle) {
      context.fillStyle = window.darkmode ? "#0808" : mapcolors.land;
      context.fill();
    }
    context.strokeStyle = `#000`;
    context.stroke();
    if (bordertoggle) {
      context.beginPath();
      path(borders);
      context.lineWidth = 1.25;
      context.strokeStyle = window.darkmode ? "#aaa" : "#333";
      context.stroke();
    }
    if (utctoggle) {
      context.beginPath();
      path(mesh);
      context.lineWidth = 1.25;
      context.strokeStyle = `#999`;
      context.stroke();
    }
    if (gridtoggle) {
      context.beginPath();
      path(graticule);
      context.lineWidth = 1.25;
      context.strokeStyle = utctoggle || !window.darkmode ? "#000" : "#fff";
      context.stroke();
      context.fillStyle = "#000";
      context.font = `${width < 769 ? 14 : width < 1000 ? 16 : width < 1500 ? 18 : width < 2000 ? 20 : width < 3000 ? 30 : width < 4000 ? 40 : width < 5000 ? 50 : width < 6000 ? 60 : 80}px serif`;
      d3.range(-1.5, 342 + 1, 36).map(x =>  context.fillText(long2zone(x), ...projection([x, 54.7])));
      d3.range(-1.5, 342 + 1, 36).map(x =>  context.fillText(long2zone(x), ...projection([x, -59.7])));
      // context.font = width < 760 ? "12px serif" : "21px serif";
      // context.fillStyle = `#000`;
      // d3.range(-1.5, 342 + 1, 36).map(x =>  context.fillText(long2zone(x), ...projection([x, 27.5])));
      // d3.range(-1.5, 342 + 1, 36).map(x =>  context.fillText(long2zone(x), ...projection([x, -48])));
      // d3.range(-18, 336 + 1, 36).map(x => context.fillText(formatLongitude(x), ...projection([x, 90])));
      // d3.range(-18, 336 + 1, 36).map(x => context.fillText(formatLongitude(x), ...projection([x, -90])));
    }
    if (suntoggle) {
      context.beginPath();
      path(night);
      context.fillStyle = "rgba(0,0,255,0.3)";
      context.fill();
      context.beginPath();
      path.pointRadius(width / 84 + 5);
      path({type: "Point", coordinates: sun});
      context.strokeStyle = "#0009";
      context.fillStyle = "#ff0b";
      context.lineWidth = 1;
      context.stroke();
      context.fill();
    }
    if (lon != null && lat != null) {
      path.pointRadius(width < 2000 ? 17 : width < 3000 ? 34 : width < 4000 ? 51 : width < 5000 ? 68 : 85); context.strokeStyle = "black";
      context.beginPath(); path({type: "Point", coordinates: [lon, lat]}); context.lineWidth = 1; context.stroke();
      context.lineWidth = width < 2000 ? 6 : width < 3000 ? 12 : width < 4000 ? 18 : width < 5000 ? 24 : 30;
      path.pointRadius(width < 2000 ? 14 : width < 3000 ? 28 : width < 4000 ? 42 : width < 5000 ? 56 : 70); context.strokeStyle = "red";
      context.beginPath(); path({type: "Point", coordinates: [lon, lat]}); context.stroke();
      context.lineWidth = width < 1000 ? 1 : width < 2000 ? 2 : width < 3000 ? 3 : width < 4000 ? 4 : width < 5000 ? 5 : 6;
    }
    table.rows[1].cells[0].innerHTML = createCellDiv(long2turn(lon), 10, long2turn(lon) % 1000 / 1000)
    table.rows[1].cells[1].innerHTML = createCellDiv(lati2turn(lat), 2.5, (lati2turn(lat) + 1000) % 1000 / 1000)
    context.lineWidth = 1;
  }
  let drag = d3.drag()
    .on("drag", (event) => {
      let coords = projection.invert([event.x, event.y]);
      lon = +coords[0].toFixed(2);
      lat = +coords[1].toFixed(2);
      draw();
      canvas.dispatchEvent(new CustomEvent("input", { bubbles: true }));
    })
  d3.select(canvas).call(drag)
  canvas.onclick = function(ev) {
    const { offsetX, offsetY } = ev;
    let coords = projection.invert([offsetX, offsetY]);
    lon = +coords[0].toFixed(2);
    lat = +coords[1].toFixed(2);
    draw();
    canvas.dispatchEvent(new CustomEvent("input", { bubbles: true }));
  };
  draw();
  function resetlatlon() {
    lon = 162;
    lat = 0;
    set(viewof bordertoggle, false);
    set(viewof gridtoggle, false);
    set(viewof suntoggle, false);
    set(viewof utctoggle, false);
    set(viewof yaw, 500);
    set(viewof pitch, 0);
    set(viewof roll, 0);
    set(viewof select, projections.find(t => t.name === "Equirectangular (plate carrée)"));
    draw();
    canvas.dispatchEvent(new CustomEvent("input", { bubbles: true }));
  }
  // Apply typed coordinates on Tab, Enter, or Esc, or when focus leaves the
  // table, not on every key: redrawing a cell while typing moves the caret.
  function applyTable() {
    const newLon = parseInt(table.rows[1].cells[0].innerText)
    const newLat = parseInt(table.rows[1].cells[1].innerText)
    lon = isNaN(newLon) ? lon : turn2long(newLon);
    lat = isNaN(newLat) ? lat : turn2lati(newLat);
    table.rows[1].cells[0].innerHTML = createCellDiv(long2turn(lon), 10, long2turn(lon) % 1000 / 1000)
    table.rows[1].cells[1].innerHTML = createCellDiv(lati2turn(lat), 2.5, (lati2turn(lat) + 1000) % 1000 / 1000)
    draw();
    canvas.dispatchEvent(new CustomEvent("input", { bubbles: true }));
  }
  table.onkeyup = function(ev) {
    // https://www.freecodecamp.org/news/javascript-keycode-list-keypress-event-key-codes#heading-a-full-list-of-key-event-values
    if ([9, 13, 27].includes(ev.which)) applyTable();
  }
  table.addEventListener("focusout", (ev) => {
    if (!table.contains(ev.relatedTarget)) applyTable();
  });
  rstbtn.on('click', resetlatlon);
  document.getElementsByClassName("quarto-color-scheme-toggle")[0].onclick = function (e) {
    window.quartoToggleColorScheme();
    window.darkmode = document.getElementsByTagName("body")[0].className.match(/quarto-dark/) ? true : false;
    draw();
    return false;
  };
  const form = input({
    type: "worldMapCoordinates",
    title,
    description,
    display: v => "",
    // display: v => (width > 300) ? html`<div style="width: ${width}px; pointer-events: none; white-space: nowrap; color: window.darkmode ? #fff : #000; text-align: center; font: ${width > 1000 ? width / 50 : width / 40}px monospace; position: relative; top: ${-28 - width / 25}px;  margin-bottom: -.4em;">
    //        <span style="color: window.darkmode ? #fff : #000;">Zone:</span> ${lon != null ? long2zone(lon) : ""}
    //        &nbsp; &nbsp;
    //        <span style="color: window.darkmode ? #fff : #000;">Longitude:</span> ${lon != null ? (long2turn(lon)).toFixed(0) : ""}
    //        &nbsp; &nbsp;
    //        <span style="color: window.darkmode ? #fff : #000;">Latitude:</span> ${lat != null ? (lati2turn(lat)).toFixed(0) : ""}
    //      </div>` : '',
    getValue: () => [lon != null ? lon : null, lat != null ? lat : null],
    form: formEl
  });
  return form;
}
window.darkmode = document.getElementsByTagName("body")[0].className.match(/quarto-dark/) ? true : false;
// true while the page uses the dark theme; cells that read it (the Earth orbit
// diagram) redraw when the theme changes
darkmode = Generators.observe(notify => {
  let last;
  const check = () => {
    const dark = document.body.classList.contains("quarto-dark");
    if (dark !== last) notify(last = dark);
  };
  const observer = new MutationObserver(check);
  observer.observe(document.body, {attributes: true, attributeFilter: ["class"]});
  check();
  return () => observer.disconnect();
})
sun = {
  const now = new Date;
  const day = new Date(+now).setUTCHours(0, 0, 0, 0);
  const t = solar.century(now);
  const longitude = (day - now) / 864e5 * 360 - 180;
  return [longitude - solar.equationOfTime(t) / 4, solar.declination(t)];
}
night = d3.geoCircle()
    .radius(90)
    .center(antipode(sun))
  ()
antipode = ([longitude, latitude]) => [longitude + 180, -latitude]
solar = require("solar-calculator@0.3/dist/solar-calculator.min.js")
viewof fancySecondsOFF = Inputs.toggle({
  label: "Ticking clock",
  value: true,
})
function setStyle(content, style = {}) {
  function yiq(color) {
    const {r, g, b} = d3.rgb(color);
    return (r * 299 + g * 587 + b * 114) / 1000 / 255; // returns values between 0 and 1
  }
  const {
    background,
    color = yiq(background) >= 0.6 ? "#111" : "white",
    padding = "0 1px",
    borderRadius = "4px",
    fontWeight = 900,
    fontSize = "1em",
    ...rest
  } = typeof style === "string" ? {background: style} : style;
  return htl.html`<span style=${{
    background,
    color,
    padding,
    borderRadius,
    fontWeight,
    ...rest
  }}>${content}</span>`;
}
function yiq(color) {
  const {r, g, b} = d3.rgb(color);
  return (r * 299 + g * 587 + b * 114) / 1000 / 255; // returns values between 0 and 1
}
function textcolor(content, style = {}) {
  const {
    background,
    color = yiq(background) > 0.5 ? "black" : "white",
    padding = "0.5px 0.75px 0.5px 0.75px",
    borderRadius = "4px",
    fontFamily = "inherit",
    ...rest
  } = typeof style === "string" ? {background: style} : style;
  return htl.html`<span style=${{
    background,
    color,
    padding,
    borderRadius,
    fontFamily,
    ...rest
  }}>${content}</span>`;
}
function isLeapYear(y) {
  y += 1;
  return y % 4 == 0 && y % 100 != 0 || y % 400 == 0;
}
elapsed = {
  let i = 0;
  while (true) {
    yield Promises.tick(864, ++i);
  }
}
piecewiseColor = d3.piecewise(d3.interpolateRgb, [
  "#f00",    //  0   0 red
  "#f50",    //  0.25  20 yr
  "#f60",    //  0.5   24 yr orangered
  "#f70",    //  0.75  28 yr
  "#f90",    //  1     36 yr orange
  "#fb0",    //  1.25  44 yr
  "#fc0",    //  1.5   48 yr yelloworange
  "#fd0",    //  1.75  52 yr
  "#ff0",    //  2     60 yellow
  "#ef0",    //  2.25  64 gy
  "#df0",    //  2.5   68 gy limeyellow
  "#cf0",    //  2.75  72 gy
  "#af0",    //  3     80 gy lime
  "#8f0",    //  3.25  88 gy
  "#7f0",    //  3.5   92 gy greenlime
  "#6f0",    //  3.75  96 gy
  "#0f0",    //  4    120 green
  "#0f7",    //  4.25 148 cg
  "#0f9",    //  4.5  156 cg cyangreen
  "#0fb",    //  4.75 164 cg
  "#0ff",    //  5    180 cyan
  "#0cf",    //  5.25 192 bc
  "#0bf",    //  5.5  196 bc azurecyan
  "#0af",    //  5.75 200 bc
  "#08f",    //  6    208 bc azure
  "#06f",    //  6.25 216 bc
  "#05f",    //  6.5  220 bc blueazure
  "#04f",    //  6.75 224 bc
  "#00f",    //  7    240 blue
  "#50f",    //  7.25 260 mb
  "#60f",    //  7.5  264 mb purpleblue
  "#70f",    //  7.75 268 mb
  "#90f",    //  8    276 mb purple
  "#b0f",    //  8.25 284 mb
  "#c0f",    //  8.5  288 mb violetpurple
  "#d0f",    //  8.75 292 mb
  "#f0f",    //  9    300 magenta
  "#f0a",    //  9.25 320 rm
  "#f08",    //  9.5  328 rm
  "#f06",    //  9.75 336 rm
  "#f00",    //  0        0 red
])
slStr = `, 100%, 50%)`
// Fill for a bar clock bar: the Dec color of its value, tinted by the theme's
// --cell-s and --cell-l. Negative values wrap around, so -7 dd is colored as 3/10.
barFill = (value, radix) => `hsl(${d3.hsl(piecewiseColor((value % radix + radix) % radix / radix)).h}, var(--cell-s, 100%), var(--cell-l, 87%))`
elaTime = elapsed % 1e5
elaTimeHsl = () => textcolor(elaTime, piecewiseColor(elaTime % 1000 / 1000))
loadDote = unix2dote(Date.now(), 0)
loadydz = dote2date(...loadDote)
loadYear = loadydz[0]
loadYearHsl = textcolor(loadYear, piecewiseColor(loadYear % 1000 / 1000))
loadAda = loadydz[1]
loadIsLeap = isLeapYear(loadYear)
loadNdaysInYear = 365 + loadIsLeap
loadAdaHsl = () => textcolor(loadAda.toFixed(5).padStart(9, "0"), piecewiseColor(loadAda / loadNdaysInYear))
loadDate = Math.floor(loadAda)
loadTime = loadAda % 1
loadTimeHsl = () => textcolor(parseInt(loadTime.toFixed(5).slice(2)), piecewiseColor(loadTime))
decDate = Math.floor(ydz[1])
decMoty = Math.floor((5 * decDate + 2) / 153)
isoYear = decYear + (decMoty > 9)
month = decMoty < 10 ? decMoty + 3 : decMoty - 9
decHour = decTime * 24
decMinute = (decHour % 1) * 60
decSecond = (decMinute % 1) * 60
isoHour = Math.floor(decHour)
isoMinute = Math.floor(decMinute)
isoSecond = Math.floor(decSecond)
decDek = Math.floor(decDate / 10)
decDod = decDate % 10
decDotm = Math.floor(decDate - (153 * decMoty + 2) / 5 + 1)
selDote = unix2dote(selectedDate.getTime() - 86400000, 0)
selDate = Math.floor(dote2date(...selDote)[1])
selTime = selectedHour / 24
selTimeOne = selTime % 1
selTimeTen = selTime * 10 % 10
selTimeMil = selTimeOne.toFixed(3).slice(2)
selTimeCmd = selTimeOne.toFixed(5).slice(2)
selAda = selDate + selTime
selLati = lati2turn(location[1])
decDodHsl = textcolor(decDod, piecewiseColor(decDod / 10))
decDateHsl = textcolor(decDate.toString().padStart(3, "0"), piecewiseColor(decDate / (365 + isLeapYear(decYear))))
decTimeHsl = textcolor(decTime, piecewiseColor(decTime / 10))
selDatePiece = piecewiseColor(selDate / 365)
selDatePad = selDate.toString().padStart(3, "0")
selDateHsl = () => textcolor(selDate, selDatePiece)
selDatePadHsl = () => textcolor(selDatePad, selDatePiece)
selLatiHsl = textcolor(selLati.toFixed(0), piecewiseColor((selLati + 1000) % 1000 / 1000))
selTimeDayPiece = piecewiseColor(selTime)
selTimeInt = parseInt(selTimeMil)
selTimeDay = () => textcolor(selTimeInt, selTimeDayPiece)
selTimeMilDay = () => textcolor(selTimeMil, selTimeDayPiece)
selTimeHsl = () => textcolor(selTimeTen.toFixed(4), piecewiseColor(selTime))
selZoneHsl = textcolor(selectedZone, piecewiseColor(selectedZone / 10))
selAdaDay = textcolor(selAda.toFixed(3).padStart(6, "0"), piecewiseColor(selAda / 365))
selAdaDec = textcolor((selAda * 10).toFixed(4).padStart(9, "0"), piecewiseColor(selAda / 365))
decZoneHsl = textcolor(selectedZone, piecewiseColor(selectedZone / 10))
viewof selectedDate = Inputs.input(new Date(2022, new Date().getMonth(), new Date().getDate(), new Date().getHours()))
viewof selectedHour = Inputs.input(new Date(2022, new Date().getMonth(), new Date().getDate(), new Date().getHours()).getHours())
function set(input, value) {
  input.value = value;
  input.dispatchEvent(new Event("input", {bubbles: true}));
}
hD121 = d3.hsl(piecewiseColor(121 / 365)).h
hD268 = d3.hsl(piecewiseColor(268 / 365)).h
hD305 = d3.hsl(piecewiseColor(305 / 365)).h
hD306 = d3.hsl(piecewiseColor(306 / 365)).h
h1by320 = d3.hsl(piecewiseColor(1 / 320)).h
h1by8640 = d3.hsl(piecewiseColor(1 / 8640)).h
hues = Object.fromEntries([
  .0083,
  .0166,
  .0229,
  .025,
  .287,
  .0333,
  .0416,
  .05,
  .125,
  .333,
  .375,
  .429,
  .533,
  .969,
  .999,
  ].map(i => [i, d3.hsl(piecewiseColor(i)).h])
);
// https://observablehq.com/@mattdzugan/population-by-time-zone-creating-a-dataset
populationByTimeZone = FileAttachment("../../asset/populationByTimeZone.json").json();
populationHemisphere = FileAttachment("../../asset/populationByHemisphere.json").json();
sortedPop = populationByTimeZone.sort(
  (a, b) => sortParams[1] ? sortFunc(a.number, b.number) : sortFunc(a.pop, b.pop)
)
sortFunc = sortParams[0] ? d3.ascending : d3.descending
sortedPopHemi = populationHemisphere.sort(
  (a, b) => sortParamsHemi[1] ? sortFuncHemi(a.Offset, b.Offset) : sortFuncHemi(a.Population, b.Population)
)
sortFuncHemi = sortParamsHemi[0] ? d3.ascending : d3.descending
popBySign = d3.rollup(sortedPop, v => d3.sum(v, d => d.pop / 1e9), d => d.Sign)
totalPop = d3.sum(sortedPop, d => d.pop / 1e9)
utcOffsetM = -(new Date).getTimezoneOffset()
utcOffsetD = utcOffsetM / 144
utcOffsetP = (utcOffsetD + 10) % 10
decZone = ydz[2]
decZonePos = (decZone + 10) % 10
utcOffDiff = parseFloat((Math.round(utcOffsetD) - utcOffsetD).toFixed(2))
utcOffHslM = textcolor(utcOffsetM, `hsl(${d3.hsl(piecewiseColor(utcOffsetP / 10)).h}` + slStr)
utcOffHslD = textcolor(parseFloat(utcOffsetD.toFixed(2)), `hsl(${d3.hsl(piecewiseColor(utcOffsetP / 10)).h}` + slStr)
decZonHslP = textcolor(decZonePos, `hsl(${d3.hsl(piecewiseColor(decZonePos / 10)).h}` + slStr)
utcOffsetMdiffHsl = textcolor(parseFloat((utcOffDiff * 144).toFixed(2)), `hsl(${d3.hsl(piecewiseColor((utcOffDiff + 10) % 10 / 10)).h}` + slStr)
utcOffDiffHsl = textcolor(utcOffDiff, `hsl(${d3.hsl(piecewiseColor((utcOffDiff + 10) % 10 / 10)).h}` + slStr)
function date2dote(year = 1969, doty = 306, zone = 0) {
    const cote = Math.floor((year >= 0 ? year : year - 399) / 400), yote = year - cote * 400;
    return [cote * 146097 + yote * 365 + Math.floor(yote / 4) - Math.floor(yote / 100) + doty, zone]
}
leapSecondDotes = [
  [1972, 121],
  [1972, 305],
  [1973, 305],
  [1974, 305],
  [1975, 305],
  [1976, 305],
  [1977, 305],
  [1978, 305],
  [1979, 305],
  [1981, 121],
  [1982, 121],
  [1983, 121],
  [1985, 121],
  [1987, 305],
  [1989, 305],
  [1990, 305],
  [1992, 121],
  [1993, 121],
  [1994, 121],
  [1995, 305],
  [1997, 121],
  [1998, 305],
  [2005, 305],
  [2008, 305],
  [2012, 121],
  [2015, 121],
  [2016, 305],
].map(x => date2dote(...x)[0])
leapSecondDote = date2dote(leapSecondYear, leapSecondDate)[0]
leapCount = leapSecondDotes.filter(dote => leapSecondDote > dote).length;
leapColor = piecewiseColor(leapCount / 86400)
leapCountHsl = textcolor(leapCount, leapColor)
frac = require("fraction.js")
leapFrac = frac(leapCount).div(8640).toFraction()
leapTzoHsl = () => textcolor(leapFrac, leapColor)
leapSarr = sis2arr(leapCount)
leapSdec = leapSarr[0]
leapSsid = leapSarr[1]
leapSb24 = sid2b24(leapSsid)
leapSb24col = piecewiseColor(leapSsid % 24 / 24)
leapSdecCol = piecewiseColor(leapSdec % 90000 / 90000)
monofonts = "Menlo, Monaco, Consolas, monospace"
leapSb24css = ({background: leapSb24col, fontFamily: monofonts})
leapSb24hsl = () => textcolor(leapSb24, leapSb24css)
leapSdecHsl = () => textcolor(leapSdec, leapSdecCol)
leapSsidHsl = textcolor(leapSsid % 24, leapSb24col)
b24hod = sid2b24(hmsinput[0])
b24hodHsl = textcolor(sid2b24(hmsinput[0]), ({background: piecewiseColor(hmsinput[0] / 24), fontFamily: monofonts}))
hmsTick = ((hmsinput[0] * 60 + hmsinput[1]) * 60 + hmsinput[2]) * 25
hmsB9b24 = tick2b9b24(hmsTick)
hmsTodHsl = textcolor(hmsB9b24[0], piecewiseColor(hmsTick / 2160000))
hmsSecHsl = hmsB9b24[1] && textcolor(hmsB9b24[1], ({background: piecewiseColor(hmsTick % 2160 / 2160), fontFamily: monofonts}))
hmsSidHsl = hmsB9b24[2] && textcolor(hmsB9b24[2], ({background: piecewiseColor(hmsTick % 24 / 24), fontFamily: monofonts}))
// hour minute second: one b25 Ogham digit (hours), then a b6 counting
// rod and a b10 digit for minutes and again for seconds, then a b24 sid
// digit if the time doesn't land on a whole second. hmsTick counts
// 1/24 seconds: 86400 per hour, 1440 per minute, 24 per second.
oghamDigits = [" ", ..."ᚁᚂᚃᚄᚅᚆᚇᚈᚉᚊᚋᚌᚍᚎᚏᚐᚑᚒᚓᚔᚕᚖᚗᚘ"]
rodDigits = ["𝍠", "𝍮", "𝍯", "𝍰", "𝍱", "𝍭"]
// The triplet below the counting rod table is the current tod in the Dec
// time zone selected beneath it (hmsTzo, in dd; 1 dd = 9000 s). It ticks
// once per Dec second (960 ms), which divides a day evenly, so each tick
// lands on a whole second and the triplet needs no sid digit.
hmsNow = Generators.observe(notify => {
  let timer;
  const step = () => {
    notify(Date.now());
    timer = setTimeout(step, 960 - Date.now() % 960);
  };
  step();
  return () => clearTimeout(timer);
})
hmsZoneSec = (Math.floor((hmsNow % 864e5 + 864e5) % 864e5 / 960) + hmsTzo * 9000) % 90000
hmsParts = ({
  hour: Math.floor(hmsZoneSec / 3600),
  minute: Math.floor(hmsZoneSec % 3600 / 60),
  second: hmsZoneSec % 60,
})
// The site's .mono stack (asset/style.css).
hmsMonoFonts = "Baekil, FreeMonoSym, Menlo, Monaco, Consolas, monospace"
hmsSpan = (text, frac) => textcolor(text, ({background: piecewiseColor(frac), fontFamily: hmsMonoFonts}))
decHmsHsl = () => {
  const {hour, minute, second} = hmsParts
  return htl.html`<span class="nowrap">${[
    hmsSpan(htl.html`<span class="ogham">${oghamDigits[hour]}</span>`, hour / 25),
    hmsSpan(htl.html`<span class="countingrod">${rodDigits[Math.floor(minute / 10)]}</span>${minute % 10}`, minute / 60),
    hmsSpan(htl.html`<span class="countingrod">${rodDigits[Math.floor(second / 10)]}</span>${second % 10}`, second / 60),
  ]}</span>`
}
// The same triplet as b10 numbers of h, m, and s, each zero padded to two
// digits (the Dec form pads itself: a rod and a digit per part).
hmsHourHsl = () => hmsSpan(String(hmsParts.hour).padStart(2, "0"), hmsParts.hour / 25)
hmsMinuteHsl = () => hmsSpan(String(hmsParts.minute).padStart(2, "0"), hmsParts.minute / 60)
hmsSecondHsl = () => hmsSpan(String(hmsParts.second).padStart(2, "0"), hmsParts.second / 60)
leapTod = (zeroTime + leapCount / 86400) % 1
leapDecidayTod = (leapTod * 10).toFixed(4)
leapTodHsl = () => textcolor(leapDecidayTod, piecewiseColor(leapTod))
longPiece = piecewiseColor(lonInput / 1000)
longInputHsl = textcolor(lonInput, longPiece)
longFloor = Math.floor(lonInput / 100)
saveFloor = (longFloor + 1) % 10
longFloorHsl = () => textcolor(longFloor, piecewiseColor(longFloor / 10))
saveFloorHsl = () => textcolor(saveFloor, piecewiseColor(saveFloor / 10))
currFloor = longTest ? saveFloor : longFloor
currFloorHsl = () => textcolor(currFloor, piecewiseColor(currFloor / 10))
longAda = (zeroAda + longFloor / 10) % zeroNdaysInYear
saveAda = (zeroAda + saveFloor / 10) % zeroNdaysInYear
longDate = Math.floor(longAda)
longDateHsl = () => textcolor(longDate, piecewiseColor(longDate / zeroNdaysInYear))
minuDateHsl = () => textcolor(dstspan[0], piecewiseColor(dstspan[0] / zeroNdaysInYear))
subsDateHsl = () => textcolor(dstspan[1], piecewiseColor(dstspan[1] / zeroNdaysInYear))
// A literal "<" next to an inline ${…} in markdown is read by htl as the start of an HTML tag
// ("invalid binding"), so the bracket is built here and "<" is interpolated as text.
lt = "<"
dstBracketHsl = () => htl.html`<span>[${minuDateHsl()}${lt}${longDateHsl()}${lt}${subsDateHsl()}]</span>`
longTime = longAda % 1
saveTime = saveAda % 1
longTest = dstspan[0] < longDate && longDate < dstspan[1]
longTimeHsl = () => textcolor(longTime.toFixed(5).slice(2), piecewiseColor(longTime))
saveTimeHsl = () => textcolor(saveTime.toFixed(5).slice(2), piecewiseColor(saveTime))
currTime = longTest ? saveTime : longTime
currTimeHsl = () => textcolor(currTime.toFixed(5).slice(2), piecewiseColor(currTime))
eot = getEot(leapSecondDate)
astTzo = eot + lonInput
astTzoHsl = textcolor(astTzo.toFixed(4), piecewiseColor((astTzo + 1000) % 1000 / 1000))
eotHsl = textcolor(eot.toFixed(4), piecewiseColor((eot + 1000) % 1000 / 1000))
eotSum = (zeroTime * 1000 + astTzo + 1000) % 1000
eotSumHsl = textcolor(eotSum.toFixed(4), piecewiseColor(eotSum / 1000))
// https://observablehq.com/@mcmcclur/adaptive-plotter
function build_samples(f, a, b, opts = {}) {
  let { N = 9, max_depth = 6 } = opts;
  let dx = (b - a) / N;
  let root_intervals = Array.from({ length: N }).map(
    (_, i) => new Interval(a + i * dx, a + (i + 1) * dx, 0)
  );
  root_intervals.forEach((I) => {
    I.fa = f(I.a);
    I.fb = f(I.b);
  });
  root_intervals.reverse();
  let stack = root_intervals;
  let cnt = 0;
  let pts = [];
  let nodeRight, nodeLeft;
  while (stack.length > 0 && cnt++ < 100000) {
    let node = stack.pop();
    if (test(f, node, opts)) {
      let midpoint = node.midpoint;
      let new_depth = node.depth + 1;
      if (new_depth <= max_depth) {
        let a_left = node.a;
        let b_left = midpoint;
        nodeLeft = new Interval(a_left, b_left, new_depth);
        nodeLeft.fa = f(a_left);
        nodeLeft.fb = f(b_left);
        node.left = nodeLeft;
        let a_right = midpoint;
        let b_right = node.b;
        nodeRight = new Interval(a_right, b_right, new_depth);
        nodeRight.fa = f(a_left);
        nodeRight.fb = f(b_left);
        node.right = nodeRight;
        stack.push(nodeRight);
        stack.push(nodeLeft);
      } else {
        pts.push(node.a);
      }
    } else {
      pts.push(node.a);
    }
  }
  pts.push(b);
  //  pts = pts.map(x => ({ x: x, y: f(x) }));
  pts = pts.map((x) => [x, f(x)]);
  if (opts.show_roots) {
    let function_roots = [];
    pts.forEach(function (o, i) {
      if (i < pts.length - 1 && Math.sign(o.y) != Math.sign(pts[i + 1].y)) {
        function_roots.push((o.x + pts[i + 1].x) / 2);
      }
    });
    pts.function_roots = function_roots;
  }
  return pts;
}
function test(f, I, opts = {}) {
  let { angle_tolerance = 0.01, check_roots = false } = opts;
  let a = I.a;
  let b = I.b;
  let dx2 = (b - a) / 2;
  let m = (a + b) / 2;
  let fm = f(m);
  I.midpoint = m;
  I.f_mid = fm;
  if (check_roots && Math.sign(I.fa) != Math.sign(I.fb)) {
    return true;
  }
  let alpha = Math.atan((I.f_mid - I.fa) / dx2);
  let beta = Math.atan((I.fb - I.f_mid) / dx2);
  return Math.abs(alpha - beta) > angle_tolerance;
}
class Interval {
  constructor(a, b, depth) {
    this.a = a;
    this.b = b;
    this.depth = depth;
  }
}
colors = ({
  night: "#719fb6",
  day: "#ffe438",
  grid: "#4b6a79",
  ocean: "lightblue",
  land: "#f5f1dc",
  sun: "#ffe438"
})
// Resolves once the cell with this label is near the viewport, so plots far
// below the fold are drawn only when the reader gets close to them.
function whenVisible(id, margin = "600px") {
  const element = document.getElementById(id);
  if (!element) return Promise.resolve();
  return new Promise(resolve => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        observer.disconnect();
        resolve();
      }
    }, {rootMargin: margin});
    observer.observe(element);
  });
}
// https://observablehq.com/@parlant/editable-table
function createTable(data, options) {
  let table = html`<table class="editable-table"></table>`;
  table.innerHTML = xss.filterXSS(tableify.default(data));
  makeTableEditable(table, options);
  return table;
}
table.setAttribute("class", "table")
tableify = import("https://cdn.jsdelivr.net/npm/tableify@1.1.1/+esm")
xss = import("https://cdn.jsdelivr.net/npm/xss@1.0.14/+esm")
// The bar's hue is the Dec color of the value; theme files set --cell-s and --cell-l
function createCellDiv(value, max, color) {
  return `<div style="
    background: hsl(${d3.hsl(piecewiseColor(color)).h}, var(--cell-s, 100%), var(--cell-l, 87%));
    width: ${Math.abs(value) / max}%;
    float: left;
    padding: 0px 0px 0px 2px;
    text-indent: 2px;
    box-sizing: border-box;
    overflow: visible;
    white-space: nowrap;
    display: flex;
    justify-content: start;">${Math.round(value)}</div>`
}
liveTable = observeTable(table)
function makeTableEditable(table, options) {
  const defaults = {headerEditable: false, appendRows: true};
  options = options === undefined ? {} : options;
  for (let key in defaults) {
    options[key] = options[key] === undefined ? defaults[key] : options[key];
  }
  return Generators.observe((_notify) => {
    const navigate = (event) => {
      const cell = event.target;
      const row = cell.closest('tr');
      const table = row.closest('table');
      const isBody = row.parentNode.tagName === 'TBODY';
      const isHeader = row.parentNode.tagName === 'THEAD';
      const colIndex = cell.cellIndex;
      const colCount = row.cells.length;
      const rowIndex = row.rowIndex;
      const rowCount = table.rows.length;
      const headStop = options.headerEditable ? 0 : 1;
      let direction = null;
      let x = colIndex;
      let y = rowIndex;
      if (![
      // https://www.freecodecamp.org/news/javascript-keycode-list-keypress-event-key-codes#heading-a-full-list-of-key-event-values
        8, 9, 13, 16, 17, 18, 27, 33, 34, 35, 36, 37, 38, 39, 40, 46, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 109, 189
      ].includes(event.which)) {
        event.preventDefault();
      }
      else {
      switch(event.code) {
        // Tab cycles through the table, adding new rows as needed.
        case 'Tab':
          event.preventDefault();
          if (event.altKey || event.shiftKey) {
            direction = -1;
            if (x - 1 < 0) {
              if (y - 1 < headStop) break;
              x = colCount - 1;
              y = y - 1;
            } else {
              x = x - 1;
            }
          } else {
            direction = 1;
            if (x + 1 === colCount) {
              x = 0;
              y = y + 1;
            } else {
              x = x + 1;
            }
          }
          break;
        // Plain Enter navigates downwards.
        // Shift + Enter or Alt + Enter goes up to the cell above.
        case 'Enter':
          event.preventDefault();
          if (event.altKey || event.shiftKey) {
            direction = -1;
            x = x;
            y = y - 1;
          }
          else {
            direction = 1;
            x = x;
            y = y + 1;
          }
          break;
        // The arrow keys allow you to navigate through cells.
        // No new rows are added.
        case 'ArrowUp':
        case 'ArrowDown':
        case 'ArrowLeft':
        case 'ArrowRight':
        case 'Enter':
          if (!event.altKey) break;
          event.preventDefault();
          switch(event.code) {
            case 'ArrowUp':
              direction = -1;
              y = Math.max(y - 1, headStop);
              break;
            case 'ArrowDown':
              direction = 1;
              y = Math.min(y + 1, rowCount - 1);
              break;
            case 'ArrowLeft':
              direction = -1;
              x = Math.max(x - 1, 0);
              break;
            case 'ArrowRight':
              direction = 1;
              x = Math.min(x + 1, colCount - 1);
              break;
          }
          break;
      }
      if (direction !== null) {
        let nextRow;
        if (y === rowCount) {
          nextRow = options.appendRows ? addRowRelativeTo(row, direction) : row;
        } else {
          nextRow = table.rows[y];
        }
        let nextCell = nextRow.cells[x];
        focusCell(nextCell);
      }
    };
    }
    table.addEventListener("keydown", navigate, false);
    if (table.rows.length > 0) {
      for (let row of table.rows) {
        if (!options.headerEditable && row.rowIndex === 0) continue;
        for (let cell of row.cells) {
          let cellValue = cell.innerText
          cell.innerHTML = `<div style="
            width: ${Math.abs(cellValue) / (cell.cellIndex === 2 ? 2.5 : 10)}%;
            float: left;
            padding: 0px 0px 0px 2px;
            text-indent: 2px;
            box-sizing: border-box;
            overflow: visible;
            white-space: nowrap;
            display: flex;
            justify-content: start;">${cellValue}</div>`
        if (cell.cellIndex === 3) continue;
          cell.contentEditable = true;
        }
      }
    }
    return () => table.removeEventListener("keydown", navigate);
  });
}
function observeTable(table) {
  return Generators.observe((notify) => {
    const keyinput = (event) => notify(parseTableData(table));
    table.addEventListener("input", keyinput, false);
    notify(parseTableData(table));
    return () => window.removeEventListener("input", keyinput);
  });
}
function parseTableData(table) {
  const header = [];
  const data = [];
  for (let row of table.rows) {
    const rowIndex = row.rowIndex;
    const isHeader = row.parentNode.tagName === 'THEAD' && rowIndex === 0;
    let obj = {};
    for (let cell of row.cells) {
      const head = header[cell.cellIndex];
      if (isHeader) {
        header.push(cell.innerText);
      } else {
        obj[head] = cell.innerText;
      }
    }
    if (!isHeader) data.push(obj);
  }
  return JSON.parse(JSON.stringify(data));
}
function focusCell(td) {
  const s = window.getSelection();
  const r = document.createRange();
  // The cell may hold a value bar <div>, so put the caret after its last text node
  let textNode = td;
  while (textNode.lastChild) textNode = textNode.lastChild;
  if (textNode === td || textNode.nodeType !== Node.TEXT_NODE) textNode = null;
  const i = textNode ? textNode.length : 0;
  td.focus();
  if (textNode) {
    r.setStart(textNode, i);
    r.setEnd(textNode, i);
  } else {
    r.selectNode(td);
  }
  s.removeAllRanges();
  s.addRange(r);
}
function addRowRelativeTo(tr, direction) {
  const newTr = document.createElement('tr');
  const insertPosition = direction == 1 ? 'afterend' : 'beforebegin';
  tr.insertAdjacentElement(insertPosition, newTr);
  for (let _td of Array.from(tr.children)) {
    const newTd = document.createElement('td');
    newTd.appendChild(document.createTextNode(''));
    newTd.contentEditable = true;
    newTr.appendChild(newTd);
  }
  return newTr;
}
// https://observablehq.com/@observablehq/text-color-annotations-in-markdown
rstbtn = d3.create('button').html('Reset').attr("id", "rstbtn").attr("class", "btn btn-quarto");
// https://observablehq.com/@recifs/add-a-class-to-an-observable-input--support
function labelToggle(inputType, inputLabel, inputValue, inputId) {
  const input = inputType({label: inputLabel, value: inputValue});
  input.setAttribute("id", inputId);
  return input;
}
timezones = FileAttachment("../../asset/timezones.json").json()
zones = topojson.feature(timezones, timezones.objects.timezones).features
mesh = topojson.mesh(timezones, timezones.objects.timezones)
zonecolor = d3.scaleSequential(d3.interpolateRdBu).domain([-12, 14])
coor = [[[-18, -89.98], [-18, 89.98], [18, 89.98], [18, -89.98], [-18, -89.98], ]]
deczones = [...Array(10).keys()].map(
  i => ({
    "type": "Feature",
    "geometry": {
      "type": "Polygon",
      "coordinates": [coor[0].map(t => [t[0]+36*i, t[1]])]
      },
    "properties": []
  })
)
hsla10 = [
  `hsla(0,   100%, 50%, 100%)`, // red
  `hsla(36,  100%, 50%, 100%)`, // orange
  `hsla(60,  100%, 50%, 100%)`, // yellow
  `hsla(80,  100%, 50%, 100%)`, // lime
  `hsla(120, 100%, 50%, 100%)`, // green
  `hsla(180, 100%, 50%, 100%)`, // cyan
  `hsla(208, 100%, 50%, 100%)`, // azure
  `hsla(240, 100%, 50%, 100%)`, // blue
  `hsla(276, 100%, 50%, 100%)`, // violet
  `hsla(300, 100%, 50%, 100%)`, // magenta
  `hsla(0,   100%, 50%, 100%)`, // red
]
borders = topojson.mesh(countries, countries.objects.countries, (a, b) => a !== b)
countries = fetch("https://cdn.jsdelivr.net/npm/world-atlas@2/countries-50m.json").then(response => response.json())
// https://observablehq.com/@mootari/range-slider
function interval(range = [], options = {}) {
  const [min = 0, max = 1] = range;
  const {
    step = .001,
    label = null,
    value = [min, max],
    collide = true,
    format = ([start, end]) => `${start}=${end}\u2212${Math.abs(start-end)}`,
    color,

    theme,

  } = options;
  // Same markup as an Inputs.range form (label, then an input div with
  // the value box and the track), so the class: slider rules size and
  // line it up with the range inputs: the output takes the number box's
  // place and the two-thumb slider takes the range track's.
  const $range = rangeInput({min, max, value: [value[0], value[1]], step, collide, color, width: "100%", theme});
  const $output = htl.html`<output class="interval-output">`;
  const $view = htl.html`<form class="oi-3a86ea interval-form" onsubmit=${e => e.preventDefault()}>
${label == null ? '' : htl.html`<label>${label}`}
<div class="oi-3a86ea-input">${$output}${$range}</div>
  `;
  const update = () => {
    const content = format([$range.value[0], $range.value[1]]);
    if(typeof content === 'string') $output.value = content;
    else {
      while($output.lastChild) $output.lastChild.remove();
      $output.appendChild(content);
    }
  };
  $range.oninput = update;
  update();
  return Object.defineProperty($view, 'value', {
    get: () => $range.value,
    set: ([a, b]) => {
      $range.value = [a, b];
      update();
    },
  });
}
function randomScope(prefix = 'scope-') {
  return prefix + (performance.now() + Math.random()).toString(32).replace('.', '-');
}
cssLength = v => v == null ? null : typeof v === 'number' ? `${v}px` : `${v}`
function rangeInput(options = {}) {
  const {
    min = 0,
    max = 100,
    step = 'any',
    value: defaultValue = [min, max],
    color,
    collide = true,
    width,
    theme = theme_Flat,
  } = options;
  const controls = {};
  const scope = randomScope();
  const clamp = (a, v, b) => v < a ? a : v > b ? b : v;
  const dom = htl.html`<div class=${`${scope} range-slider`} style=${{
    color,
    width: cssLength(width),
  }}>
    ${controls.track = htl.html`<div class="range-track">
      ${controls.zone = htl.html`<div class="range-track-zone">
        ${controls.range = htl.html`<div class="range-select" tabindex=0>
          ${controls.min = htl.html`<div class="thumb thumb-min" tabindex=0>`}
          ${controls.max = htl.html`<div class="thumb thumb-max" tabindex=0>`}
        `}
      `}
    `}
    ${htl.html`<style>${theme.replace(/:scope\b/g, '.'+scope)}`}
  </div>`;
  let value = [], changed = false;
  Object.defineProperty(dom, 'value', {
    get: () => [...value],
    set: ([a, b]) => {
      value = sanitize(a, b);
      updateRange();
    },
  });
  // Stays detached, only used to sanitize values while avoiding floating point issues.
  const input = htl.html`<input type=range ${{min, max, step}}>`;
  const sanitize = (a, b) => {
    a = isNaN(a) ? min : ((input.value = a), input.valueAsNumber);
    b = isNaN(b) ? max : ((input.value = b), input.valueAsNumber);
    return [Math.min(a, b), Math.max(a, b)];
  }
  const updateRange = () => {
    const ratio = v => (v - min) / (max - min);
    dom.style.setProperty('--range-min', `${ratio(value[0]) * 100}%`);
    dom.style.setProperty('--range-max', `${ratio(value[1]) * 100}%`);
  };
  const dispatch = name => {
    dom.dispatchEvent(new Event(name, {bubbles: true}));
  };
  const setValue = (vmin, vmax) => {
    const [pmin, pmax] = value;
    value = sanitize(vmin, vmax);
    updateRange();
    // Only dispatch if values have changed.
    if(pmin === value[0] && pmax === value[1]) return;
    dispatch('input');
    changed = true;
  };
  setValue(...defaultValue);
  // Mousemove handlers.
  const handlers = new Map([
    [controls.min, (dt, ov) => {
      const v = ov[0] + dt * (max - min);
      setValue(collide ? clamp(min, v, ov[1]) : v, ov[1]);
    }],
    [controls.max, (dt, ov) => {
      const v = ov[1] + dt * (max - min);
      setValue(ov[0], collide ? clamp(ov[0], v, max) : v);
    }],
    [controls.range, (dt, ov) => {
      const d = ov[1] - ov[0];
      const v = clamp(min, ov[0] + dt * (max - min), max - d);
      setValue(v, v + d);
    }],
  ]);
  // Returns client offset object.
  const pointer = e => e.touches ? e.touches[0] : e;
  // Note: Chrome defaults "passive" for touch events to true.
  const on  = (e, fn) => e.split(' ').map(e => document.addEventListener(e, fn, {passive: false}));
  const off = (e, fn) => e.split(' ').map(e => document.removeEventListener(e, fn, {passive: false}));
  let initialX, initialV, target, dragging = false;
  function handleDrag(e) {
    // Gracefully handle exit and reentry of the viewport.
    if(!e.buttons && !e.touches) {
      handleDragStop();
      return;
    }
    dragging = true;
    const w = controls.zone.getBoundingClientRect().width;
    e.preventDefault();
    handlers.get(target)((pointer(e).clientX - initialX) / w, initialV);
  }
  function handleDragStop(e) {
    off('mousemove touchmove', handleDrag);
    off('mouseup touchend', handleDragStop);
    if(changed) dispatch('change');
  }
  invalidation.then(handleDragStop);
  dom.ontouchstart = dom.onmousedown = e => {
    dragging = false;
    changed = false;
    if(!handlers.has(e.target)) return;
    on('mousemove touchmove', handleDrag);
    on('mouseup touchend', handleDragStop);
    e.preventDefault();
    e.stopPropagation();
    target = e.target;
    initialX = pointer(e).clientX;
    initialV = value.slice();
  };
  controls.track.onclick = e => {
    if(dragging) return;
    const r = controls.zone.getBoundingClientRect();
    const t = clamp(0, (pointer(e).clientX - r.left) / r.width, 1);
    const v = min + t * (max - min);
    const [vmin, vmax] = value, d = vmax - vmin;
    changed = false;
    if(v < vmin) setValue(v, v + d);
    else if(v > vmax) setValue(v - d, v);
    if(changed) dispatch('change');
  };
  return dom;
}
theme_Flat = `
/* Options */
:scope {
  color: #3b99fc;
  width: 240px;
}

:scope {
  position: relative;
  display: inline-block;
  --thumb-size: 15px;
  --thumb-radius: calc(var(--thumb-size) / 2);
  padding: var(--thumb-radius) 0;
  margin: 2px;
  vertical-align: middle;
}
:scope .range-track {
  box-sizing: border-box;
  position: relative;
  height: 7px;
  background-color: hsl(0, 0%, 80%);
  overflow: visible;
  border-radius: 4px;
  padding: 0 var(--thumb-radius);
}
:scope .range-track-zone {
  box-sizing: border-box;
  position: relative;
}
:scope .range-select {
  box-sizing: border-box;
  position: relative;
  left: var(--range-min);
  width: calc(var(--range-max) - var(--range-min));
  cursor: ew-resize;
  background: currentColor;
  height: 7px;
  border: inherit;
}
/* Expands the hotspot area. */
:scope .range-select:before {
  content: "";
  position: absolute;
  width: 100%;
  height: var(--thumb-size);
  left: 0;
  top: calc(2px - var(--thumb-radius));
}
:scope .range-select:focus,
:scope .thumb:focus {
  outline: none;
}
:scope .thumb {
  box-sizing: border-box;
  position: absolute;
  width: var(--thumb-size);
  height: var(--thumb-size);

  background: #fcfcfc;
  top: -4px;
  border-radius: 100%;
  border: 1px solid hsl(0,0%,55%);
  cursor: default;
  margin: 0;
}
:scope .thumb:active {
  box-shadow: inset 0 var(--thumb-size) #0002;
}
:scope .thumb-min {
  left: calc(-1px - var(--thumb-radius));
}
:scope .thumb-max {
  right: calc(-1px - var(--thumb-radius));
}
`
```

``` {ojs}
//| echo: false
//| output: false
//| class: clock
//| label: posclock
// https://observablehq.com/@d3/simple-clock
// https://observablehq.com/@drio/lets-build-an-analog-clock
posclock = {
  // Read the time directly instead of through the cells that update every
  // beat, so the clock is drawn once and only its hands move.
  const zone = long2zone(location[0]);
  const readDote = () => unix2dote(Date.now(), zone);
  const readExact = dote => dote[0] % 1;
  let hands, label;
  const clockRadius = 200,
    margin = 50,
    w = (clockRadius + margin) * 2,
    h = (clockRadius + margin) * 2,
    hourHandLength = (2 * clockRadius) / 3,
    minuteHandLength = clockRadius,
    secondHandLength = clockRadius - 12,
    secondHandBalance = 30,
    secondTickStart = clockRadius,
    secondTickLength = -10,
    hourTickStart = clockRadius,
    hourTickLength = -18,
    secondLabelRadius = clockRadius + 16,
    secondLabelYOffset = 5,
    hourLabelRadius = clockRadius - 40,
    hourLabelYOffset = 7,
    radians = Math.PI / 180;
  const ten = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 10]);
  const sto = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 100]);
  const handData = [
    {
      type: "hour",
      value: 0,
      length: -hourHandLength,
      scale: ten
    },
    {
      type: "minute",
      value: 0,
      length: -minuteHandLength,
      scale: sto
    },
    {
      type: "second",
      value: 0,
      length: -secondHandLength,
      scale: sto,
      balance: secondHandBalance
    }
  ];
  function drawClock() {
    // create all the clock elements
    updateData(); //draw them in the correct starting position
    const face = svg
      .append("g")
      .attr("id", "clock-face")
      .attr("transform", `translate(${[w / 2, h / 2]})`);
    // add marks for seconds
    face
      .selectAll(".second-tick")
      .data(d3.range(0, 100))
      .enter()
      .append("line")
      .attr("class", "second-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", secondTickStart)
      .attr("y2", secondTickStart + secondTickLength)
      .attr("transform", d => `rotate(${sto(d)})`);
    // and labels...
    face
      .selectAll(".second-label")
      .data(d3.range(0, 100, 5))
      .enter()
      .append("text")
      .attr("class", "second-label")
      .attr("text-anchor", "middle")
      .attr("x", d => secondLabelRadius * Math.sin(sto(d) * radians))
      .attr(
        "y",
        d =>
          -secondLabelRadius * Math.cos(sto(d) * radians) + secondLabelYOffset
      )
      .text(d => d);
    // ... and hours
    face
      .selectAll(".hour-tick")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("line")
      .attr("class", "hour-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", hourTickStart)
      .attr("y2", hourTickStart + hourTickLength)
      .attr("transform", d => `rotate(${ten(d)})`);
    face
      .selectAll(".hour-label")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("text")
      .attr("class", "hour-label")
      .attr("text-anchor", "middle")
      .attr("x", d => hourLabelRadius * Math.sin(ten(d) * radians))
      .attr(
        "y",
        d => -hourLabelRadius * Math.cos(ten(d) * radians) + hourLabelYOffset
      )
      .text(d => d);
    hands = face.append("g").attr("id", "clock-hands");
    hands
      .selectAll("line")
      .data(handData)
      .enter()
      .append("line")
      .attr("class", d => d.type + "-hand")
      .attr("x1", 0)
      .attr("y1", d => d.balance || 0)
      .attr("x2", 0)
      .attr("y2", d => d.length)
      .attr("transform", d => `rotate(${d.scale(d.value)})`);
    face
      .append("g")
      .attr("id", "face-overlay")
      .append("circle")
      .attr("class", "hands-cover")
      .attr("x", 0)
      .attr("y", 0)
      .attr("r", clockRadius / 20);
  }
  function moveHands(transition) {
    const sel = hands.selectAll("line").data(handData);
    (transition ? sel.transition().ease(d3.easeElastic.period(0.5)) : sel)
      .attr("transform", d => `rotate(${d.scale(d.value)})`);
  }
  function updateData() {
    const dote = readDote(), exact = readExact(dote), time = exact.toFixed(5).slice(2);
    handData[0].value = !fancySecondsOFF ? Math.floor(exact * 10) : time[0];
    handData[1].value = !fancySecondsOFF ? Math.floor(exact * 10 % 1 * 100) : time.slice(1, 3);
    handData[2].value = !fancySecondsOFF ? exact * 10 % 1 * 100 % 1 * 100 : time.slice(3, 5);
    const text = `+${time}-${dote[1]}`;
    if (label && text !== label.text()) label.text(text);
  }
  const svg = d3
    .create("svg")
    .attr("viewBox", [0, 0, w, h])
    .style("max-width", `${width / 2.1}px`)
    .attr("class", "analogclock")
    .attr("id", "topclock");
  label = svg
    .append("text")
    .attr("x", clockRadius + margin)
    .attr("y", clockRadius * 2 + margin * 2.1)
    .attr("text-anchor", "middle")
    .attr("font-size", 32)
    .attr("font-family", "monospace");
  drawClock();
  updateData();
  // Animation: sweep the hands every frame, or tick them at the start of every
  // beat when fancy seconds are off. Pause while the clock is off-screen.
  let frame, timer;
  function start() {
    stop();
    if (!fancySecondsOFF) {
      const loop = () => {
        updateData();
        moveHands(false);
        frame = requestAnimationFrame(loop);
      };
      loop();
    } else {
      const step = () => {
        updateData();
        moveHands(true);
        timer = setTimeout(step, 864 - Date.now() % 864);
      };
      step();
    }
  }
  function stop() {
    cancelAnimationFrame(frame);
    clearTimeout(timer);
  }
  const observer = new IntersectionObserver(([entry]) =>
    entry.isIntersecting ? start() : stop()
  );
  observer.observe(svg.node());
  invalidation.then(() => {
    stop();
    observer.disconnect();
  });
  return svg.node();
}
```

``` {ojs}
//| echo: false
//| output: false
//| class: clock
//| label: negclock
// https://observablehq.com/@d3/simple-clock
// https://observablehq.com/@drio/lets-build-an-analog-clock
negclock = {
  // Read the time directly instead of through the cells that update every
  // beat, so the clock is drawn once and only its hands move.
  const zone = long2zone(location[0]);
  const readDote = () => unix2dote(Date.now(), zone);
  const readExact = dote => (1 - dote[0] % 1) % 1;
  let hands, label;
  const clockRadius = 200,
    margin = 50,
    w = (clockRadius + margin) * 2,
    h = (clockRadius + margin) * 2,
    hourHandLength = (2 * clockRadius) / 3,
    minuteHandLength = clockRadius,
    secondHandLength = clockRadius - 12,
    secondHandBalance = 30,
    secondTickStart = clockRadius,
    secondTickLength = -10,
    hourTickStart = clockRadius,
    hourTickLength = -18,
    secondLabelRadius = clockRadius + 16,
    secondLabelYOffset = 5,
    hourLabelRadius = clockRadius - 40,
    hourLabelYOffset = 7,
    radians = Math.PI / 180;
  const ten = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 10]);
  const sto = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 100]);
  const handData = [
    {
      type: "hour",
      value: 0,
      length: -hourHandLength,
      scale: ten
    },
    {
      type: "minute",
      value: 0,
      length: -minuteHandLength,
      scale: sto
    },
    {
      type: "second",
      value: 0,
      length: -secondHandLength,
      scale: sto,
      balance: secondHandBalance
    }
  ];
  function drawClock() {
    // create all the clock elements
    updateData(); //draw them in the correct starting position
    const face = svg
      .append("g")
      .attr("id", "clock-face")
      .attr("transform", `translate(${[w / 2, h / 2]})`);
    // add marks for seconds
    face
      .selectAll(".second-tick")
      .data(d3.range(0, 100))
      .enter()
      .append("line")
      .attr("class", "second-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", secondTickStart)
      .attr("y2", secondTickStart + secondTickLength)
      .attr("transform", d => `rotate(${sto(d)})`);
    // and labels...
    face
      .selectAll(".second-label")
      .data(d3.range(0, 100, 5))
      .enter()
      .append("text")
      .attr("class", "second-label")
      .attr("text-anchor", "middle")
      .attr("x", d => secondLabelRadius * Math.sin(sto(d) * radians))
      .attr(
        "y",
        d =>
          -secondLabelRadius * Math.cos(sto(d) * radians) + secondLabelYOffset
      )
      .text(d => d);
    // ... and hours
    face
      .selectAll(".hour-tick")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("line")
      .attr("class", "hour-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", hourTickStart)
      .attr("y2", hourTickStart + hourTickLength)
      .attr("transform", d => `rotate(${ten(d)})`);
    face
      .selectAll(".hour-label")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("text")
      .attr("class", "hour-label")
      .attr("text-anchor", "middle")
      .attr("x", d => hourLabelRadius * Math.sin(ten(d) * radians))
      .attr(
        "y",
        d => -hourLabelRadius * Math.cos(ten(d) * radians) + hourLabelYOffset
      )
      .text(d => d);
    hands = face.append("g").attr("id", "clock-hands");
    hands
      .selectAll("line")
      .data(handData)
      .enter()
      .append("line")
      .attr("class", d => d.type + "-hand")
      .attr("x1", 0)
      .attr("y1", d => d.balance || 0)
      .attr("x2", 0)
      .attr("y2", d => d.length)
      .attr("transform", d => `rotate(${d.scale(d.value)})`);
    face
      .append("g")
      .attr("id", "face-overlay")
      .append("circle")
      .attr("class", "hands-cover")
      .attr("x", 0)
      .attr("y", 0)
      .attr("r", clockRadius / 20);
  }
  function moveHands(transition) {
    const sel = hands.selectAll("line").data(handData);
    (transition ? sel.transition().ease(d3.easeElastic.period(0.5)) : sel)
      .attr("transform", d => `rotate(${d.scale(d.value)})`);
  }
  function updateData() {
    const dote = readDote(), exact = readExact(dote), time = exact.toFixed(5).slice(2);
    handData[0].value = !fancySecondsOFF ? Math.floor(exact * 10) : time[0];
    handData[1].value = !fancySecondsOFF ? Math.floor(exact * 10 % 1 * 100) : time.slice(1, 3);
    handData[2].value = !fancySecondsOFF ? exact * 10 % 1 * 100 % 1 * 100 : time.slice(3, 5);
    const text = `-${time}-${dote[1]}`;
    if (label && text !== label.text()) label.text(text);
  }
  const svg = d3
    .create("svg")
    .attr("viewBox", [0, 0, w, h])
    .style("max-width", `${width / 2.1}px`)
    .attr("class", "analogclock")
    .attr("id", "midclock");
  label = svg
    .append("text")
    .attr("x", clockRadius + margin)
    .attr("y", clockRadius * 2 + margin * 2.1)
    .attr("text-anchor", "middle")
    .attr("font-size", 32)
    .attr("font-family", "monospace");
  drawClock();
  updateData();
  // Animation: sweep the hands every frame, or tick them at the start of every
  // beat when fancy seconds are off. Pause while the clock is off-screen.
  let frame, timer;
  function start() {
    stop();
    if (!fancySecondsOFF) {
      const loop = () => {
        updateData();
        moveHands(false);
        frame = requestAnimationFrame(loop);
      };
      loop();
    } else {
      const step = () => {
        updateData();
        moveHands(true);
        timer = setTimeout(step, 864 - Date.now() % 864);
      };
      step();
    }
  }
  function stop() {
    cancelAnimationFrame(frame);
    clearTimeout(timer);
  }
  const observer = new IntersectionObserver(([entry]) =>
    entry.isIntersecting ? start() : stop()
  );
  observer.observe(svg.node());
  invalidation.then(() => {
    stop();
    observer.disconnect();
  });
  return svg.node();
}
```

``` {ojs}
//| echo: false
//| output: false
//| class: clock
//| label: dotclock
// https://observablehq.com/@d3/simple-clock
// https://observablehq.com/@drio/lets-build-an-analog-clock
dotclock = {
  const clockRadius = 200,
    margin = 50,
    w = (clockRadius + margin) * 2,
    h = (clockRadius + margin) * 2,
    hourHandLength = (2 * clockRadius) / 3,
    minuteHandLength = clockRadius,
    secondHandLength = clockRadius - 12,
    secondHandBalance = 30,
    secondTickStart = clockRadius,
    secondTickLength = -10,
    hourTickStart = clockRadius,
    hourTickLength = -18,
    secondLabelRadius = clockRadius + 16,
    secondLabelYOffset = 5,
    hourLabelRadius = clockRadius - 40,
    hourLabelYOffset = 7,
    radians = Math.PI / 180;
  const ten = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 10]);
  const sto = d3
    .scaleLinear()
    .range([0, 360])
    .domain([0, 100]);
  const handData = [
    {
      type: "hour",
      value: 0,
      length: -hourHandLength,
      scale: ten
    },
    {
      type: "minute",
      value: 0,
      length: -minuteHandLength,
      scale: sto
    },
    {
      type: "second",
      value: 0,
      length: -secondHandLength,
      scale: sto,
      balance: secondHandBalance
    }
  ];
  function drawClock() {
    // create all the clock elements
    updateData(); //draw them in the correct starting position
    const face = svg
      .append("g")
      .attr("id", "clock-face")
      .attr("transform", `translate(${[w / 2, h / 2]})`);
    // add marks for seconds
    face
      .selectAll(".second-tick")
      .data(d3.range(0, 100))
      .enter()
      .append("line")
      .attr("class", "second-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", secondTickStart)
      .attr("y2", secondTickStart + secondTickLength)
      .attr("transform", d => `rotate(${sto(d)})`);
    // and labels...
    face
      .selectAll(".second-label")
      .data(d3.range(0, 100, 5))
      .enter()
      .append("text")
      .attr("class", "second-label")
      .attr("text-anchor", "middle")
      .attr("x", d => secondLabelRadius * Math.sin(sto(d) * radians))
      .attr(
        "y",
        d =>
          -secondLabelRadius * Math.cos(sto(d) * radians) + secondLabelYOffset
      )
      .text(d => d);
    // ... and hours
    face
      .selectAll(".hour-tick")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("line")
      .attr("class", "hour-tick")
      .attr("x1", 0)
      .attr("x2", 0)
      .attr("y1", hourTickStart)
      .attr("y2", hourTickStart + hourTickLength)
      .attr("transform", d => `rotate(${ten(d)})`);
    face
      .selectAll(".hour-label")
      .data(d3.range(0, 10, 1))
      .enter()
      .append("text")
      .attr("class", "hour-label")
      .attr("text-anchor", "middle")
      .attr("x", d => hourLabelRadius * Math.sin(ten(d) * radians))
      .attr(
        "y",
        d => -hourLabelRadius * Math.cos(ten(d) * radians) + hourLabelYOffset
      )
      .text(d => d);
    const hands = face.append("g").attr("id", "clock-hands");
    hands
      .selectAll("line")
      .data(handData)
      .enter()
      .append("line")
      .attr("class", d => d.type + "-hand")
      .attr("x1", 0)
      .attr("y1", d => d.balance || 0)
      .attr("x2", 0)
      .attr("y2", d => d.length)
      .attr("transform", d => `rotate(${d.scale(d.value)})`);
    face
      .append("g")
      .attr("id", "face-overlay")
      .append("circle")
      .attr("class", "hands-cover")
      .attr("x", 0)
      .attr("y", 0)
      .attr("r", clockRadius / 20);
  }
  function updateData() {
    handData[0].value = selTimeCmd[0];
    handData[1].value = selTimeCmd.slice(1, 3);
    handData[2].value = selTimeCmd.slice(3, 5);
  }
  const svg = d3
    .create("svg")
    .attr("viewBox", [0, 0, w, h])
    .style("max-width", `${width / 2.1}px`)
    .attr("class", "analogclock")
    .attr("id", "topclock");
  svg
    .append("text")
    .text(selTimeCmd)
    .attr("x", clockRadius + margin)
    .attr("y", clockRadius * 2 + margin * 2.1)
    .attr("text-anchor", "middle")
    .attr("font-size", 32)
    .attr("font-family", "monospace");
  // The hands only change when the selected hour does, which reruns this cell.
  drawClock();
  return svg.node();
}
```

``` {ojs}
//| echo: false
//| output: false
//| class: clock
//| label: sunclock
// https://observablehq.com/@ldgrp/apple-watch-solar-dial-simulation
sunclock = {
  const radius = 200;
  const width = radius * 2;
  const height = radius * 2;
  //let _minutes = 0;
  const svg = d3
    .create("svg")
    .attr("id", "btmclock")
    .attr("viewBox", [0, 0, width, height])
    .style("margin-top", "1px")
    .style("max-width", "200px");
  const face = svg
    .append("g")
    .attr("transform", `translate(${width / 2}, ${height / 2})`);
  for (const angle of angles) {
    const arc = d3
      .arc()
      .innerRadius(0)
      .outerRadius(radius)
      .startAngle(angle.start)
      .endAngle(angle.end);
    face.append("path").attr("d", arc).attr("fill", angle.color);
  }
  const sun = face
    .append("circle")
    .attr("r", 15)
    .attr("cx", 125 * -sin(astDegMapHalf))
    .attr("cy", 125 * cos(astDegMapHalf))
    .style("fill", "white");
  const ringContainer = svg
    .append("g")
    .attr("transform", `translate(${width / 2}, ${height / 2})`);
  const ring = ringContainer
    .append("circle")
    .attr("r", 125)
    .style("opacity", 0.2)
    .style("fill", "transparent")
    .style("stroke", "white")
    .style("stroke-width", 3);
  const events = [
    data.astronomicalSunrise,
    data.astronomicalSunset,
    data.nauticalSunrise,
    data.nauticalSunset,
    data.civilSunrise,
    data.civilSunset,
    data.sunrise,
    data.sunset,
    data.solarNoon
  ];
  for (const e of events) {
    ringContainer
      .append("circle")
      .attr("r", 5)
      .attr("cx", 125 * Math.sin(e))
      .attr("cy", 125 * -Math.cos(e))
      .style("opacity", 0.4)
      .style("fill", "white");
  }
  const digitalClock = svg
    .append("g")
    .attr(
      "transform",
      `translate(${width / 2 + 45 * sin(astDegMapHalf)}, ${
        height / 2 + 45 * -cos(astDegMapHalf)
      })`
    );
  const digitalClockBase = digitalClock
    .append("circle")
    .attr("r", 100)
    .style("opacity", 0.21)
    .style("fill", "white");
//  const digitalClockTicks = digitalClock
//    .selectAll(".digital-clock-tick")
//    .data(d3.range(0, 60))
//    .enter()
//    .append("line")
//    .attr("class", "digital-clock-tick")
//    .attr("x1", 0)
//    .attr("x2", 0)
//    .attr("y1", 100 - 5)
//    .attr("y2", 100 - 10)
//    .attr("stroke", (d) => (d > seconds ? "black" : "white"))
//    .attr("stroke-width", "3")
//    .attr("stroke-linecap", "round")
//    .style("mix-blend-mode", "luminance")
//    .style("opacity", 0.6)
//    .attr("transform", (d) => `rotate(${180 + d * 6})`);
  const clockText = digitalClock
    .append("text")
    .attr("y", 25)
    .attr("fill", "white")
    .attr("text-anchor", "middle")
    .attr("font-family", "Helvetica, Arial, sans-serif")
    .style("opacity", 1)
    .attr("font-weight", 600)
    .attr("font-size", "75px")
    .text(astDecMapPlot.toFixed(3).slice(2));
  const ticks = face
    .selectAll(".tick")
    .data(d3.range(0, 20))
    .enter()
    .append("line")
    .attr("class", "tick")
    .attr("x1", 0)
    .attr("x2", 0)
    .attr("y1", radius - 5)
    .attr("y2", radius - 20)
    .attr("stroke", "white")
    .attr("stroke-width", "3")
    .attr("stroke-linecap", "round")
    .style("mix-blend-mode", "screen")
    .style("opacity", 1)
    .attr("transform", (d) => `rotate(${d * 18})`);
  const minuteTicks = face
    .selectAll(".tick")
    .data(d3.range(0, 200))
    .enter()
    .append("line")
    .attr("class", "tick")
    .attr("x1", 0)
    .attr("x2", 0)
    .attr("y1", radius - 5)
    .attr("y2", radius - 15)
    .attr("stroke", "white")
    .attr("stroke-width", "2")
    .attr("stroke-linecap", "round")
    .style("mix-blend-mode", "screen")
    .style("opacity", 0.6)
    .attr("transform", (d) => `rotate(${d * 2})`);
  const hourLabels = face
    .selectAll(".hour-label")
    .data(d3.range(0, 10))
    .enter()
    .append("text")
    .attr("class", "hour-label")
    .attr("x", (d) => 160 * -Math.sin(toRadians((d / 10) * 360)))
    .attr("y", (d) => 160 * Math.cos(toRadians((d / 10) * 360)) + 12)
    .attr("fill", "white")
    .attr("text-anchor", "middle")
    .attr("font-family", "Helvetica, Arial, sans-serif")
    .attr("font-weight", 600)
    .attr("font-size", "38px")
    .style("opacity", 0.7)
    .text((d) => (String((d + 5) % 10)));
  return svg.node();
}
minutesAndSeconds = {
  while (true) {
    await Promises.delay(1000);
    const date = new Date();
    yield {
      minutes: date.getHours() * 60 + date.getMinutes(),
      seconds: date.getSeconds()
    };
  }
}
function minutesTo12HourTime(minutes) {
  const decidays = minutes / 144 % 10
  return decidays.toFixed(2);
}
viewof date = Inputs.date({ label: "Date", value: Date.now() })
JD = getJulianDate(date)
T = (JD - 2451545.0) / 36525
sun_geometric_mean_longitude = 280.46646 + 36000.76983 * T + 0.0003032 * T ** 2
sun_mean_anomaly = 357.52911 + 35999.05029 * T - 0.0001537 * T ** 2
earth_eccentricity_orbit = 0.016708634 - 0.000042037 * T - 0.0000001267 * T ** 2
sun_equation_of_the_center = (1.914602 - 0.004817 * T - 0.000014 * T ** 2) * sin(sun_mean_anomaly) + (0.019993 - 0.000101 * T) * sin(2 * sun_mean_anomaly) + 0.000289 * sin(3 * sun_mean_anomaly)
sun_true_longitude = sun_geometric_mean_longitude + sun_equation_of_the_center
sun_true_anomaly = sun_mean_anomaly + sun_equation_of_the_center
omega = 125.04 - 1934.136 * T
sun_aparrent_longitude = sun_true_longitude - 0.00569 - 0.00478 * sin(omega)
sun_ecliptic_obliquity = 23 + (26 + (21.448 - 46.815 * T - 0.00059 * T ** 2 + 0.001813 * T ** 3) / 60) / 60
sun_ecliptic_obliquity_corrected = sun_ecliptic_obliquity + 0.00256 * cos(omega)
sun_right_ascension = Math.atan2(
  cos(sun_ecliptic_obliquity_corrected) * sin(sun_aparrent_longitude),
  cos(sun_aparrent_longitude)
)
sun_declination = Math.asin(
  sin(sun_ecliptic_obliquity_corrected) * sin(sun_aparrent_longitude)
)
y = Math.tan(toRadians(sun_ecliptic_obliquity_corrected) / 2) ** 2
equation_of_time = toDegrees(
  y * sin(2 * (sun_geometric_mean_longitude)) -
    2 * earth_eccentricity_orbit * sin((sun_mean_anomaly)) +
    4 * earth_eccentricity_orbit * y * sin((sun_mean_anomaly)) * cos(2 * (sun_geometric_mean_longitude)) -
    (1 / 2) * y ** 2 * sin(4 * (sun_geometric_mean_longitude)) -
    (5 / 4) * earth_eccentricity_orbit ** 2 * sin(2 * (sun_mean_anomaly))
) * 4
hour_angle = shaDegrMapPlot
sun_transit = solarNoonMinu
sun_rise = sun_transit - hour_angle * 4
sun_set = sun_transit + hour_angle * 4
sun_duration = sun_set - sun_rise
sun_civil_rise = sun_transit - (hour_angle + 6) * 4
sun_nautical_rise = sun_transit - (hour_angle + 12) * 4
sun_astronomical_rise = sun_transit - (hour_angle + 18) * 4
sun_civil_set = sun_transit + (hour_angle + 6) * 4
sun_nautical_set = sun_transit + (hour_angle + 12) * 4
sun_astronomical_set = sun_transit + (hour_angle + 18) * 4
data = ({
  astronomicalSunrise:
    toRadians((sun_astronomical_rise / 1440) * 360) + Math.PI,
  nauticalSunrise: toRadians((sun_nautical_rise / 1440) * 360) + Math.PI,
  civilSunrise: toRadians((sun_civil_rise / 1440) * 360) + Math.PI,
  sunrise: toRadians((sun_rise / 1440) * 360) + Math.PI,
  sunset: toRadians((sun_set / 1440) * 360) + Math.PI,
  civilSunset: toRadians((sun_civil_set / 1440) * 360) + Math.PI,
  nauticalSunset: toRadians((sun_nautical_set / 1440) * 360) + Math.PI,
  astronomicalSunset: toRadians((sun_astronomical_set / 1440) * 360) + Math.PI,
  solarNoon: toRadians((sun_transit / 1440) * 360) + Math.PI,
  dayLength: sun_duration
})
angles = [
  {
    start: data.astronomicalSunrise,
    end: data.nauticalSunrise,
    color: "rgb(17,49,86)"
  },
  {
    start: data.nauticalSunrise,
    end: data.civilSunrise,
    color: "rgb(23,61,112)"
  },
  { start: data.civilSunrise, end: data.sunrise, color: "rgb(35,85,155)" },
  { start: data.sunrise, end: data.sunset, color: "rgb(70,155,245)" },
  { start: data.sunset, end: data.civilSunset, color: "rgb(35,85,155)" },
  {
    start: data.civilSunset,
    end: data.nauticalSunset,
    color: "rgb(23,61,112)"
  },
  {
    start: data.nauticalSunset,
    end: data.astronomicalSunset,
    color: "rgb(17,49,86)"
  },
  {
    start: data.astronomicalSunset,
    end: data.astronomicalSunrise + Math.PI * 2,
    color: "rgb(10,34,58)"
  }
]
getJulianDate = (timestamp) => {
  return new Date(timestamp) / 86400000 + 2440587.5;
}
sin = (x) => Math.sin(toRadians(x))
cos = (x) => Math.cos(toRadians(x))
solarNoonTurn = (9.55 + selectedZone / 10 - lonTurnMapPlot - eotTurnMapPlot + .5) % 1
solarNoonMinu = solarNoonTurn * 1440
majwid = Math.min(5879, width) // majorized width
// https://observablehq.com/@harrystevens/circles-angles-and-right-triangles
daradius = 100
daheight = 250
dacenter = [ daradius + 38, daheight / 2 ]
geometric = require("geometric@2")
daangle = dayArcInput * .36 / 2
daend = geometric.pointTranslate(dacenter, -daangle + 90, daradius)
daend1 = geometric.pointTranslate(dacenter, daangle + 90, daradius)
// https://observablehq.com/@mattdzugan/population-by-time-zone-creating-a-dataset
```

``` {ojs}
//| echo: false
//| output: false
html`
<style>
.colorNight {
  background: #416f86;
  color: white;
  padding: 0px 2px 0px 4px;
  border-radius: 4px;
}
.colorDay {
  background: #ffe438;
  color: black;
  padding: 0px 3px 0px 4px;
  border-radius: 4px;
}
.colorBkg {
  background: ${window.darkmode ? "black" : "white"};
  color: ${window.darkmode ? "white" : "black"};
  padding: 0px 5px;
  border-radius: 4px;
}
.color0 {
  background: #ff0000;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color1by8640 {
  background: hsl(${h1by8640} 100% 50%);
  color: ${yiq(`hsl(${h1by8640}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color1 {
  background: hsl(300 100% 50%);
  color: ${yiq(`hsl(300, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color2 {
  background: hsl(280 100% 50%);
  color: ${yiq(`hsl(280, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color3 {
  background: hsl(240 100% 50%);
  color: ${yiq(`hsl(240, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color4 {
  background: hsl(200 100% 50%);
  color: ${yiq(`hsl(200, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color5 {
  background: hsl(180 100% 50%);
  color: ${yiq(`hsl(180, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color583 {
  background: hsl(129.88235294117646 100% 50%);
  color: ${yiq(`hsl(129.88235294117646, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color6 {
  background: hsl(120 100% 50%);
  color: ${yiq(`hsl(120, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color7 {
  background: hsl(80 100% 50%);
  color: ${yiq(`hsl(80, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color8 {
  background: hsl(60 100% 50%);
  color: ${yiq(`hsl(60, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color9 {
  background: hsl(40 100% 50%);
  color: ${yiq(`hsl(40, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color375 {
  background: hsl(${hues[0.375]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.375]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color0083 {
  background: hsl(${hues[0.0083]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.0083]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color0166 {
  background: hsl(${hues[0.0166]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.0166]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color55by24 {
  background: hsl(${hues[.0229]} 100% 50%);
  color: ${yiq(`hsl(${hues[.0229]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color125 {
  background: hsl(${hues[.125]} 100% 50%);
  color: ${yiq(`hsl(${hues[.125]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color025 {
  background: hsl(${hues[0.025]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.025]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color26by100 {
  background: #d6ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color27by100 {
  background: #cfff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color72by100 {
  background: #4400ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color88by100 {
  background: #e400ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color045by365 {
  background: #ffb900;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color103by365 {
  background: #c2ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color184by365 {
  background: #00f7ff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color245by365 {
  background: #0048ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color299by365 {
  background: #b300ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color349by365 {
  background: #ff007c;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color081by366 {
  background: #f1ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color122by365 {
  background: #82ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color364by365, .color365by366 {
  background: #ff000b;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color287 {
  background: hsl(${hues[0.287]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.287]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color333 {
  background: hsl(${hues[0.333]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.333]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color0333 {
  background: hsl(${hues[0.0333]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.0333]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color0416 {
  background: hsl(${hues[0.0416]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.0416]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color429 {
  background: hsl(${hues[0.429]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.429]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color05 {
  background: hsl(${hues[0.05]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.05]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color533 {
  background: hsl(${hues[0.533]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.533]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color969 {
  background: hsl(${hues[0.969]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.969]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.color999 {
  background: hsl(${hues[0.999]} 100% 50%);
  color: ${yiq(`hsl(${hues[0.999]}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
${[[24, 24], [9, 9], [25, 25], [6, 6]].flatMap(([n, base]) => d3.range(1, n).map(i => `.color${i}by${base}`)).map(c => {
  const [i, base] = c.slice(6).split("by").map(Number), hex = d3.color(piecewiseColor(i / base)).formatHex();
  return `${c} {
  background: ${hex};
  color: ${yiq(hex) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}`}).join("\n")}
.color1by320 {
  background: hsl(${h1by320} 100% 50%);
  color: ${yiq(`hsl(${h1by320}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.colorD121 {
  background: hsl(${hD121} 100% 50%);
  color: ${yiq(`hsl(${hD121}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.colorD268 {
  background: hsl(${hD268} 100% 50%);
  color: ${yiq(`hsl(${hD268}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.colorD305 {
  background: hsl(${hD305} 100% 50%);
  color: ${yiq(`hsl(${hD305}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.colorD306 {
  background: hsl(${hD306} 100% 50%);
  color: ${yiq(`hsl(${hD306}, 100%, 50%)`) > 0.51 ? "black" : "white"};
  padding: 0px .5px;
  border-radius: 4px;
}
.posneg {
  position: relative;
  top: ${width < 770 ? 274 : width < 780 ? 264 : width < 790 ? 254 : width < 800 ? 244 : width < 810 ? 234 : width < 816 ? 228 : width < 819 ? 218 : width < 823 ? 188 : width < 825 ? 168 : width < 830 ? 162 : width < 840 ? 154 : width < 848 ? 134 : width < 850 ? 124 : width < 851 ? 114 : width < 852 ? 112 : width < 854 ? 110 : width < 856 ? 108 : width < 858 ? 106 : width < 860 ? 104 : width < 862 ? 102 : width < 864 ? 100 : width < 865 ? 84 : width < 866 ? 72 : width < 872 ? 70 : width < 874 ? 68 : width < 876 ? 66 : width < 878 ? 64 : width < 888 ? 62 : width < 890 ? 60 : width < 892 ? 58 : width < 894 ? 56 : width < 896 ? 54 : width < 898 ? 52 : width < 900 ? 46 : width < 907 ? 52 : width < 913 ? 56 : width < 918 ? 58 : width < 923 ? 60 : width < 933 ? 68 : width < 943 ? 78 : width < 973 ? 88 : width < 978 ? 68 : width < 985 ? 44 : width < 988 ? 42 : width < 992 ? 40 : width < 993 ? 148 : width < 1005 ? 154 : width < 1020 ? 148 : width < 1045 ? 142 : width < 1070 ? 124 : width < 1075 ? 112 : width < 1080 ? 108 : width < 1086 ? 96 : width < 1088 ? 87 : width < 1090 ? 78 : width < 1093 ? 64 : width < 1095 ? 38 : width < 1100 ? 36 : width < 1110 ? 22 : width < 1120 ? 18 : width < 1130 ? 12 : width < 1140 ? 14 : width < 1150 ? 16 : width < 1160 ? 18 : width < 1170 ? 20 : width < 1180 ? 24 : width < 1185 ? 26 : width < 1190 ? 28 : width < 1195 ? 30 : width < 1200 ? 32 : width < 1221 ? 28 : width < 1224 ? 10 : width < 1226 ? -26 : width < 1231 ? -24 : width < 1234 ? -31 : width < 1237 ? -37 : width < 1239 ? -40 : width < 1241 ? -42 : width < 1243 ? -40 : width < 1245 ? -38 : width < 1246 ? -46 : width < 1247 ? -48 : width < 1250 ? -50 : width < 1300 ? -52 : width < 5600 ? -54 : -width / 104}px;
}
</style>
`
```

<style>
html, body {
    max-width: 100%;
}
div.cell:has(svg.barclock) {
  margin-top: -12px;
}
div.cell:has(form#formEl) {
  max-width: 100%;
  margin-top: -8px;
}
form#formEl * {
  max-width: 100%;
}
svg.barclock {
  width: 100%;
  overflow: visible;
}
.tickLabel, .tickLabel1, .tickLabel2, .timeLabel {
  font-family: monospace;
  text-anchor: middle;
}
.timeLabel {
  text-anchor: start;
}
.timeBar, .timeBarFull, .timeBarFullN {
  x: 1px;
  height: 25px;
  rx: 5px;
  stroke: #aaa;
}
.tickDek, .tickDotd, .tickDotd1, .tickC, .tickC1, .tickM, .tickM1, .tickB, .tickB1 {
  stroke: none;
  fill: #666;
  width: 1px;
}
.analogclock {
  stroke: #000;
  font-family: "HelveticaNeue-Light", "Helvetica Neue Light", "Helvetica Neue", Helvetica, Arial, "Lucida Grande", sans-serif;
  overflow: visible;
}
.analogclock #rim {
  fill: none;
  stroke: #999;
  stroke-width: 3px;
}
.analogclock .second-hand {
  stroke-width: 3;
}
.analogclock .minute-hand {
  stroke-width: 8;
  stroke-linecap: round;
}
.analogclock .hour-hand {
  stroke-width: 12;
  stroke-linecap: round;
}
.analogclock .hands-cover {
  stroke-width: 3;
  fill: #fff;
}
.analogclock .second-tick {
  stroke-width: 3;
  fill: #000;
}
.analogclock .hour-tick {
  stroke-width: 8; // same as the minute hand
}
.analogclock .second-label {
  font-size: 22px;
}
.analogclock .hour-label {
  font-size: 32px
}
.clocks * {
  overflow: visible;
  margin: -10px 0px 10px 0px;
  padding: 0px;
  text-align: center;
}
div.cell-output:has(#daylightapp) {
  overflow: visible;
}
#daylightapp {
  overflow: visible;
  max-width: 100%;
}
#daylightapp * {
  overflow: visible;
}
#solar-system * {
  overflow: visible;
}
#timezonepopstackedbar {
  overflow: visible;
}
.togs div {
  display: flex;
}
.togs div form {
  max-width: 180px;
}
.togs div form label {
  max-width: 120px;
}
.togs div form:nth-child(1) {
  margin-right: 8px;
}
.togs div form:nth-child(2) label {
  max-width: 110px;
}
.togs input[type=checkbox] {
  margin-top: 8px;
}
/* Observable Inputs give forms a 13px top and bottom margin on phones
   (< 480px); drop it around the stacked bar charts' toggles and the map
   toggles so the controls sit close to what they control. */
.togs form.oi-3a86ea, div#toggles form.oi-3a86ea {
  margin: 0;
}
/* Observable Inputs give forms a 13px top and bottom margin on phones
   (< 480px); drop it around the stacked bar charts' toggles and the map
   toggles so the controls sit close to what they control. */
.togs form.oi-3a86ea, div#toggles form.oi-3a86ea {
  margin: 0;
}
/* Observable Inputs give forms a 13px top and bottom margin on phones
   (< 480px); drop it around the stacked bar charts' toggles and the map
   toggles so the controls sit close to what they control. */
.togs form.oi-3a86ea, div#toggles form.oi-3a86ea {
  margin: 0;
}
div:has(form#formEl) {
  overflow: visible;
  position: relative;
  z-index: 1;
}
form#formEl div {
  max-width: 100%;
  position: relative;
  z-index: 1;
}
div.cell-output:has(#formEl) {
  margin-top: 0px;
  overflow: visible;
}
#daylightapp, #btmclock, #btmbar  {
  overflow: visible;
  position: relative;
  z-index: 99;
}
@media (max-width: 767.98px) {
  #onlymargin {
    display: none;
  }
}
div#distmap {
  display: flex;
  justify-content: center;
  overflow-x: visible;
}
div#maptable {
  display: flex;
  justify-content: center;
  overflow-x: visible;
  line-height: 1.5;
  padding-bottom: 9px;
}
#projselect > div {
  margin-top: -4px;
}
#maptable table * {
  font-size: 18px;
  padding: 0px 5px 0px 5px;
}
@media (max-width: 425px) {
  #maptable table th {
    font-size: 17px;
  }
}
@media (max-width: 405px) {
  #maptable table th {
    font-size: 16px;
  }
}
div#maptable form {
  padding: 0px;
}
#projselect {
  overflow: visible;
}
div#projselect > div, div#sizeinput > div, div#speedinput > div,  div#yawinput > div, div#pitchinput > div, div#rollinput > div {
  overflow-x: clip;
}
/* Map controls: compact in the margin, slider layout in the flow */
@media (min-width: 992px) {
  div#sizeinput label, div#yawinput label, div#pitchinput label, div#rollinput label {
    width: 45px;
  }
  #sizeinput input[type="number"], #yawinput input[type="number"], #pitchinput input[type="number"], #rollinput input[type="number"] {
    width: 58px;
  }
  #sizeinput input[type="range"], #yawinput input[type="range"], #pitchinput input[type="range"], #rollinput input[type="range"]  {
    width: 72%;
  }
}
@media (max-width: 991.98px) {
  .marginInputs form > label {
    width: 100px;
  }
}
button#rstbtn:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, .08);
  text-decoration: none;
  transform: translateY(-1px);
}
#sizeinput #yawinput #pitchinput #rollinput {
  display: flex;
  align-items: center;
  justify-content: center;
}
div#toggles {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: nowrap;
  margin-top: 4px;
  margin-bottom: -9px;
}
div#toggles * {
  overflow: visible;
}
div#toggles form.oi-3a86ea-toggle#bordertoggle {
  width: 85px;
}
div#toggles form.oi-3a86ea-toggle#bordertoggle > label {
  width: 48px;
}
div#toggles form.oi-3a86ea-toggle#gridtoggle {
  width: 65px;
}
div#toggles form.oi-3a86ea-toggle#gridtoggle > label {
  width: 29px;
}
div#toggles form.oi-3a86ea-toggle#suntoggle {
  width: 60px;
}
div#toggles form.oi-3a86ea-toggle#suntoggle > label {
  width: 26px;
}
div#toggles form.oi-3a86ea-toggle#utctoggle {
  width: 65px;
}
div#toggles form.oi-3a86ea-toggle#utctoggle > label {
  width: 30px;
}
div#toggles form.oi-3a86ea-toggle > label {
  margin-top: -4px;
}
div#toggles input.oi-3a86ea-input[type="checkbox"] {
  margin-top: 1px;
}
div#toggles button#rstbtn {
  overflow: visible;
  margin-top: -6px;
}
div.cell:has(.barclock) * {
  pointer-events: none;
}
.sundot {
  position: relative;
  z-index: 99;
  margin-top: -42px !important;
}
div#eotplot div div svg g g text, div#sdaplot div div svg g g text {
  color: black;
}
mjx-container[jax="CHTML"][display="true"] {
  margin-top: 0px;
  }
#dayarcdiagram, #hemipopstackedbar {
  overflow: visible;
}
/* The day arc svg is `width` wide but only draws within ~260px of its
   left edge; capping it keeps it from widening the page on phones. */
#dayarcdiagram svg {
  max-width: 100%;
}
.stackedbar g[aria-label="tip"] text {
  color: black;
}
.overflowtable {
  overflow-x: auto !important;
  overflow-y: hidden;
  margin-bottom: 10px;
}
#tbl-time td, #tbl-time th {
  white-space: nowrap;
}
/* Gap between the right-aligned q column and the left-aligned d columns. */
#tbl-time :is(td, th):is(:nth-child(3), :nth-child(4)) {
  padding-left: 4em;
}
/* Gaps between the digit pairs (instead of empty spacer columns). */
:is(#tbl-b24, #tbl-b9) :is(td, th):is(:nth-child(3), :nth-child(5), :nth-child(7)) {
  padding-left: 3.5rem;
}
div.equationgroup {
  margin-top: -9px;
  margin-bottom: -8px;
  overflow: visible;
}
/* Range inputs (class: slider): the same rules as on /dec — a 100px
   label column, a 110px number box, and a track that fills the rest of
   a form capped at 500px, all on one row. */
div.slider {
  max-width: 100%;
  overflow-x: visible;
}
div.slider form {
  width: 100%;
  max-width: 500px;
  overflow-x: visible;
}
div.slider label {
  width: 100px;
}
div.slider input[type="number"] {
  width: 110px;
  margin-left: 2px;
}
form.oi-3a86ea {
  flex-wrap: nowrap;
}
/* The dst interval input (dstinput) is laid out like a range input:
   its span output takes the place and size of the number box, so it ends
   where the box above it ends, and its two-thumb track lines up with the
   track above it. */
div.slider output.interval-output {
  width: 110px;
  margin-left: 2px;
  flex-shrink: 1.5;
  /* As much horizontal padding and border as the number box (2 + 2 on
     each side), so both shrink by the same amount on phones; all of it
     on the left, so the text ends flush with the box above. */
  padding: 1px 0 1px 8px;
  border: 0;
  /* Right-anchored: when phones shrink the box below the text, the text
     spills left into the short "Span" label column, not onto the track. */
  display: flex;
  justify-content: flex-end;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
div.slider .interval-form .range-slider {
  min-width: 0;
  flex-shrink: 1;
  margin: 0 0 0 6.5px;
}
/* Shape and Ticks radio inputs (class: radio) share one row, each
   label sized to its text; the row wraps only if it can't fit. */
div.radiorow {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  column-gap: 1.5rem;
}
div.radiorow > div.radio form {
  width: auto;
  max-width: none;
  margin-bottom: 0;
}
div.radiorow > div.radio form > label {
  width: auto;
  margin-right: 0.5em;
}
#sozu {
  text-align: center;
}
</style>

<script src="/asset/mapcontrols.js"></script>

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-cgpm2026resolution5" class="csl-entry">

General Conference on Weights and Measures (CGPM). 2026+228. *Resolution
5 of the 28th CGPM (2026): On the Technical Actions Needed to Ensure the
Continuity of UTC*. International Bureau of Weights and Measures (BIPM).
<https://doi.org/10.59161/CGPM2026RES5E>.

</div>

<div id="ref-hinnant2021date" class="csl-entry">

Hinnant, Howard. 2021+185.
*<span class="nocase"><code>chrono</code></span>-Compatible Low-Level
Date Algorithms*. <https://howardhinnant.github.io/date_algorithms>.

</div>

</div>

[1] [Hinnant, Howard](https://howardhinnant.github.io).
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="September 1, 2021">2021+185</span>. *`chrono`-Compatible
Low-Level Date Algorithms*.
<https://howardhinnant.github.io/date_algorithms.html>.
