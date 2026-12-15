# Decalendar
Martin Laptev
2026+285

- [Decalendar](#decalendar)
- [Day of year (doy)](#sec-doy)
- [Day of dek (doX)](#sec-dox)
  - [Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
    (DoX <span class="color0">0</span> to
    <span class="color9">9</span>)](#schedule-l-dox-0-to-9)
- [Liminal interconnecting margin (lim)](#sec-lim)
  - [Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
    (⬠<span class="color360by365">72</span> and
    ⬠<span class="color0">0</span>)](#schedule-l-72-and-0)
  - [Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
    (<span class="tool" data-bs-toggle="tooltip"
    data-bs-title="day">d</span><span class="color360by366">360</span>
    to <span class="tool" data-bs-toggle="tooltip"
    data-bs-title="day">d</span><span class="color365by366">365</span>
    and <span class="tool" data-bs-toggle="tooltip"
    data-bs-title="day">d</span><span class="color0">0</span> to
    <span class="tool" data-bs-toggle="tooltip"
    data-bs-title="day">d</span><span class="color005by365">5</span>)](#schedule-l-d360-to-d365-and-d0-to-d5)
  - [Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
    (DoX <span class="color1">1</span> to
    <span class="color0">0</span>)](#schedule-l-dox-1-to-0)
  - [Schedule <span class="color28by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>
    (DoX <span class="color0">0</span> to
    <span class="color9">9</span>)](#schedule-x-dox-0-to-9)
  - [Schedule <span class="color07by32 tool" data-bs-toggle="tooltip"
    data-bs-title="duotrigesimal F is decimal 7 or binary 00111">F</span>
    (DoX <span class="color0">0</span> to
    <span class="color9">9</span>)](#schedule-f-dox-0-to-9)
- [Mixed integer doy (mid)](#sec-mid)
  - [Common year examples of doy with or without an acute accent or a
    vinculum](#common-year-examples-of-doy-with-or-without-an-acute-accent-or-a-vinculum)
  - [Leap year examples of doy with or without a double acute accent or
    a vinculum and a grave
    accent](#leap-year-examples-of-doy-with-or-without-a-double-acute-accent-or-a-vinculum-and-a-grave-accent)
  - [Base32](#b32)
- [Federal holiday observance](#sec-fho)
- [Day of hect (doC)](#sec-doh)
- [Segmented regression model](#sec-srm)
- [Segmented regression model](#sec-srm)
- [Segmented regression model](#sec-srm)
- [Day of era (doe)](#sec-doe)
- [Year of era (yoe)](#sec-yoe)
- [Civil from days](#sec-cfd)
- [Day of week (doW)](#sec-dow)
  - [Playing card suit](#sec-pcs)
- [Day of month (do🝱)](#sec-dom)
- [Month of year (🝱oy)](#sec-moy)
  - [Object Oriented Programming](#sec-oop)
- [Misaligned unit difference (mud)](#sec-mud)
- [Day of bimester (doB)](#sec-dob)
- [Lunar year length (lyl)](#sec-lyl)
- [Lunar intercalation difference (lid)](#sec-lid)
- [Spin orbit interval (soi)](#sec-soi)
- [Decarean year length](#sec-dyl)
- [Venus](#venus)
  - [Venusian extracalation difference (ved)](#sec-ved)
- [Summary](#tldr)
- [Next](#next)
- [Cite](#cite)
- [Glossary](#glos)

<div id="topdatenav" class="datenav">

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

# Decalendar

My website serves as a demonstration of both the
[Quarto](https://quarto.org) publishing📤system and the [Dec](../../dec)
measurement📐system
(<a href="#dec" id="decmeasurementsystem" class="tool"
data-bs-toggle="tooltip" data-bs-title="Dec measurement system">Đ</a>).
I use several clever hacks to get Quarto to display all of the dates on
my website in the <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year+day format. Knowing
the basics of the Dec calendar🗓️(Decalendar) will help you to understand
the [filter](https://quarto.org/docs/extensions/filters.html) and
[include](https://quarto.org/docs/output-formats/html-basics.html#includes)
articles in the [Quarto section](../../quarto) of my site.

Among its many features, Quarto offers support for the
[Observable](https://observablehq.com/) data visualization system.
Observable is my top choice for interactive graphics. You can interact
with the two Observable [calendar
plots](https://observablehq.com/@observablehq/plot-calendar)
below⬇️using the adjacent Observable
[inputs](https://observablehq.com/documentation/inputs/overview). The
[scrubber](https://observablehq.com/@mbostock/scrubber)🧽input is a
great place to start because it cycles🔄through every value of the
[range](https://observablehq.com/@observablehq/input-range)🎚️inputs
beneath it.

# Day of year (doy)

To activate the scrubber input, press the “Play”▶️button adjacent to the
range inputs. Upon activation, the box around the selected day in each
plot will move back and forth between the first “day of year”
(<a href="#doy" id="dayofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>),
<a href="#d" id="day" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span>, and the last
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>, which is either
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by365">364</span> or
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span>. To
insert or remove <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span>, use the
“Year length”
[radio](https://observablehq.github.io/framework/inputs/radio#:~:text=allows%20the%20user%20to%20choose%20one%20of%20a%20given%20set%20of%20values)📻input
to set the number of days in the year.

The insertion of <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> shifts
306 dates, <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${march1doyColor} to
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${december31doyColor}, in the [Gregorian
calendar](https://en.wikipedia.org/wiki/Gregorian_calendar#:~:text=the%20calendar%20used%20in%20most%20parts%20of%20the%20world)
by 1 day, but does not change the order of any
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates, because
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> is the
last day of any <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> leap year and is always
followed by <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> of the subsequent
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year
(<a href="#y" id="year" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a>+1). The “Year length” radio input also
changes the value of the negative “Day of year” range input by 1 day.

Similarly, the “[Coordinated Universal
Time](https://en.wikipedia.org/wiki/Coordinated_Universal_Time#:~:text=the%20primary%20time%20standard%20globally%20used%20to%20regulate%20clocks%20and%20time)
(<a href="#utc" id="coordinateduniversaltime" class="tool"
data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a>)
[offset](https://en.wikipedia.org/wiki/UTC_offset#:~:text=the%20difference%20in%20hours%20and%20minutes%20between%20Coordinated%20Universal%20Time%20(UTC)%20and%20the%20standard%20time%20at%20a%20particular%20place)”
radio input shifts the Gregorian calendar date selected by the “Month”
and “Day of month” range inputs by 1 day. If the “[Color
scheme](https://en.wikipedia.org/wiki/Color_scheme#:~:text=a%20combination%20of%202%20or%20more%20colors%20used%20in%20aesthetic%20or%20practical%20design)”
radio input is set to “Month” instead of “Day”, the
“<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offset” radio input
will also rotate the Dec colors🎨(Decolors) inside the
[cells](https://observablehq.com/plot/marks/cell) of both calendar plots
by 1 day.

From the perspective of
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, month Decolors are only
useful if we want to compare the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> and Gregorian calendars. In
contrast, day Decolors can help us organize days into groups of 100
called <span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundreds of days">hect</span>
(<a href="#baekil" id="hectoday" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a>) and groups of 10 named
dek (<a href="#x" id="xun" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>), after the Chinese
[xún](https://en.wikipedia.org/wiki/Chinese_calendar#:~:text=into%20nine%2D%20or-,ten%2Dday%20weeks,-known%20as%20x%C3%BAn).
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> defines [meteorological
seasons](https://en.wikipedia.org/wiki/Season#Meteorological:~:text=reckoned%20by%20temperature)
in terms of <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a> and uses
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a> in place of Gregorian calendar
months and weeks.

The “Plot layout” radio input pivots the calendar plots by a quarter
[turn](https://en.wikipedia.org/wiki/Turn_%28angle%29#:~:text=the%20Greek%20letter,to%20one%20turn),
interchanging the horizontal (↔) and vertical (↕) axes. The axis labels
indicate that <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a> and “days of dek”
(<a href="#dox" id="dayofxun" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a>) are analogous to weeks and “days of
week”
(<a href="#dow" id="dayofweek" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>). If we multiply an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> ${layoInput ? “↔” : “↕”} axis
label by ten and add it to a
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> ${layoInput ? “↕” : “↔”} axis label,
we get a “positive integer
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>”
(<a href="#pid" id="positiveintegerdoy" class="tool"
data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>) cell value:
${dotyInputDekColor} × 10 + ${dotyInputDodColor} = ${dotyInputColor}.

<div id="calobservable">

``` {ojs}
//| echo: false
//| label: leapscrubvert
// https://observablehq.com/@tophtucker/horizontal-inputs
viewof leapscrub = Inputs.form([
  Inputs.radio(new Map([["365", false], ["366", true]]), {label: "Year length", value: loadLeap}),
  Inputs.radio(new Map([["Positive", false], ["Negative", true]]), {label: "UTC offset", value: negtzo}),
  Inputs.radio(new Map([["Day", false], ["Month", true]]), {label: "Color scheme", value: false}),
  Inputs.radio(new Map([["Vertical", false], ["Horizontal", true]]), {label: "Plot layout", value: vertic}),
  Scrubber(numbers, {autoplay: false, alternate: true, delay: 86.4, loopDelay: 864, format: y => "", inputStyle: "display:none;"}),
  ],
  {
    template: (inputs) => htl.html`
      <div style="display: flex; flex-wrap: wrap">${inputs}</div>
    `
})
```

``` {ojs}
//| echo: false
//| label: calsliders
//| class: sliders
viewof dotyInput = Inputs.range([0, 364 + leapInput], {value: 306, step: 1, label: "Day of year"});
viewof dotyInput1 = transformInput(
  Inputs.range([-365 - leapInput, -1], {step: 1, label: "Day of year"}),
  {bind: viewof dotyInput, transform: subN, invert: addN}
);
viewof monthInput = transformInput(
  Inputs.range([1, 12], {step: 1, label: "Month"}),
  {bind: viewof dotyInput, transform: doty2month, invert: month2doty}
);
viewof dotmInput = transformInput(
  Inputs.range([1, 31], {step: 1, label: "Day of month"}),
  {bind: viewof dotyInput, transform: doty2dotm, invert: (x => Math.floor(( 153 * (
    viewof monthInput.value > 2
    ? viewof monthInput.value - 3
    : viewof monthInput.value + 9) + 2
  ) / 5 + x - 1 + nOffInput
) % nDaysInput)});
```

<div id="calplots" class="column-page">

``` {ojs}
//| echo: false
//| className: calplot
//| label: decplot
decPlot = Plot.plot({
  padding: 0,
  width: layoInput ? 1080 : 360,
  height: layoInput ? 240 : 630,
  className: "calplot",
  title: "Decalendar",
  marginTop: coloInput && layoInput ? -2 : !coloInput && layoInput ? -22 : -3,
  marginLeft: coloInput && !layoInput ? 36 : !coloInput && !layoInput ? 24 : 31,
  marginRight: coloInput && !layoInput ? 36 : !coloInput && !layoInput ? 24 : 31,
  marginBottom: coloInput && layoInput ? 34 : !coloInput && layoInput ? 37 : 32,
  y: layoInput ? {
    tickSize: 0,
    label: "Day of dek    ",
    domain: [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    ticks: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    tickPadding: -7,
    labelOffset: 25,
  } : {interval: 1, ticks: 18, label: "Dek", type: "band", tickSize: 0, tickPadding: -2, labelOffset: 32},
  x: layoInput ? {interval: 1, ticks: 18, label: "Dek", type: "band", tickSize: 0, labelOffset: 32} : {
    tickSize: 0,
    label: "       Day of dek",
    domain: [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    ticks: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    tickPadding: -2,
    labelOffset: 32,
  },
  style: { fontSize: "21px", overflow: "visible"},
  color: {
    range: motyColors,
    domain: moty,
  },
  marks: [
    Plot.cell(dates, {
      x: (d, i) => layoInput ? Math.floor(i / 10) : i % 10,
      y: (d, i) => layoInput ? i % 10 : Math.floor(i / 10),
      fill: (d, i) => coloInput ? months[(new Date(d.getTime() - nOffInput * 86400000)).getUTCMonth()] : leapInput ? leaps[i] : comms[i],
      stroke: (d, i) => i === dotyInput ? "black" : "none",
      strokeDasharray: "5,2",
      strokeWidth: 3,
      inset: 0.5,
    }),
    layoInput ? Plot.axisX({
      ticks: d3.range(0, 37, 2),
      fill: (d, i) => leapInput ? dekLeapColors[d] : dekCommColors[d],
      textStroke: "black",
      textStrokeWidth: 1,
      tickSize: 0,
      tickPadding: coloInput ? -2 : 0, 
    }) : Plot.axisY({
      ticks: d3.range(0, 37, 2),
      fill: (d, i) => leapInput ? dekLeapColors[d] : dekCommColors[d],
      textStroke: "black",
      textStrokeWidth: 1,
      tickSize: 0,
      tickPadding: coloInput ? -24 : -26,
      labelOffset: coloInput ? 17 : 16,
    }),
    coloInput ? Plot.text(dates, {
      x: (d, i) => layoInput ? Math.floor(i / 10 + (i < 190 ? 1 : 0)) : 6,
      y: (d, i) => layoInput ? -1 : Math.floor(i / 10 + (i < 190 ? 1 : 0)),
      text: d => d.getUTCDate() === 7 ? months[d.getUTCMonth()].slice(0, 3) : "",
      dx: layoInput ? -4 : 129,
      dy:  layoInput ? -4 : 0,
      frameAnchor: layoInput ? "left" : "right",
      monospace: true,
      fontSize: "20px"}) : null,
    Plot.ruleY([layoInput ? dotyInput % 10 : Math.floor(dotyInput / 10)], {stroke: "black", strokeWidth: 2, dy: !coloInput && layoInput ? 10 : layoInput ? 9 : 8, x1: 0, x2: layoInput ? 36 : 9}),
    Plot.ruleY([layoInput ? dotyInput % 10 : Math.floor(dotyInput / 10)], {stroke: "black", strokeWidth: 2, dy:  !coloInput && layoInput ? -10 :layoInput ? -9 : -8, x1: 0, x2: layoInput ? 36 : 9}),
    Plot.ruleX([layoInput ? Math.floor(dotyInput / 10) : dotyInput % 10], {stroke: "black", strokeWidth: 2, dx: coloInput && !layoInput ? 13 : layoInput ? 13.5 : 14, y1: 0, y2: layoInput ? 9 : 36}),
    Plot.ruleX([layoInput ? Math.floor(dotyInput / 10) : dotyInput % 10], {stroke: "black", strokeWidth: 2, dx:  coloInput && !layoInput ? -13 : layoInput ? -13.5 : -14, y1: 0, y2: layoInput ? 9 : 36}),
    Plot.text(dates, {
      x: (d, i) => layoInput ? Math.floor(i / 10) : i % 10,
      y: (d, i) => layoInput ? i % 10 : Math.floor(i / 10),
      fill: (d, i) => coloInput && (i < 31 + nOffInput || i > 213 + nOffInput) ? "white" : !coloInput && (i < 20 || i > 199) ? "white" : "black",
      channels: {
        dayOfYear: {
          value: (d, i) => i,
          label: "Day of year"
        },
        month: {
          value: d => (new Date(d.getTime() - nOffInput * 86400000)).getUTCMonth() + 1,
          label: "Month"
        },
        dayOfMonth: {
          value: d => (new Date(d.getTime() - nOffInput * 86400000)).getUTCDate(),
          label: "Day of month"
        },
        week: {
          value: d => d3.utcWeek.count(d3.utcYear((new Date(d.getTime() - nOffInput * 86400000))), (new Date(d.getTime() - nOffInput * 86400000))),
          label: "Week"
        },
        dayOfWeek: {
          value: d => (new Date(d.getTime() - nOffInput * 86400000)).getUTCDay(),
          label: "Day of week"
        },
      },
      tip: {
        format: {
          dayOfYear: true,
          month: true,
          dayOfMonth: true,
          week: true,
          dayOfWeek: true,
          x: false,
          y: false,
          fill: false,
          text: false
        }
      },
      text: (d, i) => String(i),
      label: "Day of year",
      monospace: true,
      fontSize: "13px"})
  ]
})
```

``` {ojs}
//| echo: false
//| className: calplot
//| label: greplot
grePlot = Plot.plot({
  padding: 0,
  width: layoInput ? 1080 : 220,
  height: layoInput ? 180 : 810,
  title: "Gregorian calendar",
  className: "calplot",
  marginTop: layoInput ? 2 : -2,
  marginBottom: 40,
  marginLeft: 33,
  y: layoInput ? {tickFormat: Plot.formatWeekday("en", "short"), tickSize: 0,
      domain: [-1, 0, 1, 2, 3, 4, 5, 6],
      ticks: [0, 1, 2, 3, 4, 5, 6],
      tickPadding: -3 + (leapInput && dotwInput === "Sat") * 5,
      label: null,
  } : {interval: 1, 
       ticks: 26, label: "Week", type: "band", tickSize: 0, tickPadding: -20, labelOffset: 21},
  x: layoInput ? {interval: 1, ticks: 26, label: "Week", type: "band", tickSize: 0, tickPadding: 2, labelOffset: 36} : {
    tickFormat: Plot.formatWeekday("en", "narrow"), 
    tickSize: 0,
    domain: [-1, 0, 1, 2, 3, 4, 5, 6],
    ticks: [0, 1, 2, 3, 4, 5, 6],
    tickPadding: -11 + (leapInput && dotwInput === "Sat") * 5,
    label: "     Day of week",
    labelOffset: 22 + (leapInput && dotwInput === "Sat") * 5,
  },
  style: { fontSize: "20px", overflow: "visible"},
  color: {
    range: motyColors,
    domain: moty,
    className: "cal",
  },
  marks: [
    Plot.cell(datesCal, {
      x: d => layoInput ? d3.utcWeek.count(d3.utcYear(d), d) : d.getUTCDay(),
      y: d => layoInput ? d.getUTCDay() : d3.utcWeek.count(d3.utcYear(d), d),
      fill: (d, i) => coloInput ? months[d.getUTCMonth()] : leapInput ? leaps[(i + 365 - 59 + nOffInput) % (365 + leapInput)] : comms[(i + 365 - 59 + nOffInput) % (365 + leapInput)],
      stroke: (d, i) => ((i + 365 - 59 + nOffInput) % (365 + leapInput)) === dotyInput ? "black" : "none",
      strokeDasharray: "5,2",
      strokeWidth: 2.5,
      inset: .5,
    }),
    Plot.text(datesCal, {
      x: d => layoInput ? d3.utcWeek.count(d3.utcYear(d), d) : 6,
      y: d => layoInput ? -1 : d3.utcWeek.count(d3.utcYear(d), d),
      text: d => d.getUTCDate() === 7 ? months[d.getUTCMonth()].slice(0, 3) : "",
      dx: layoInput ? 9 : 48,
      dy: layoInput ? -3 : 0,
      frameAnchor: layoInput ? "left" : "right",
      monospace: true,
      fontSize: "20px"}),
    Plot.ruleY(layoInput ? seldow : selwee, {stroke: "black", strokeWidth: 2, dy: layoInput ? -8.5 : -7, x1: 0, x2: layoInput ? 52 + (leapInput && dotwInput === "Sat") : 6}),
    Plot.ruleY(layoInput ? seldow : selwee, {stroke: "black", strokeWidth: 2, dy: layoInput ? 8.5 : 7, x1: 0, x2: layoInput ? 52 + (leapInput && dotwInput === "Sat") : 6}),
    Plot.ruleX(layoInput ? selwee : seldow, {stroke: "black", strokeWidth: 2, dx: 9.5, y1: 0, y2: layoInput ? 6 : 52 + (leapInput && dotwInput === "Sat")}),
    Plot.ruleX(layoInput ? selwee : seldow, {stroke: "black", strokeWidth: 2, dx: -9.5, y1: 0, y2: layoInput ? 6 : 52 + (leapInput && dotwInput === "Sat")}),
    Plot.text(datesCal, {
      x: layoInput ? d => d3.utcWeek.count(d3.utcYear(d), d) : {
        label: "Day of week",
        value: d => d.getUTCDay(),
      },
      y: layoInput ? {
        label: "Day of week",
        value: d => d.getUTCDay(),
      } : d => d3.utcWeek.count(d3.utcYear(d), d),
      fill: (d, i) => coloInput && (i < 90 + leapInput || i > 272 + leapInput) ? "white" : !coloInput && (i < 79 - nOffInput + leapInput || i > 258 - nOffInput + leapInput) ? "white" : "black",
      text: d => d.getUTCDate(),
      channels: {
        dayOfYear: {
          value: (d, i) => (i + 365 - 59 + nOffInput) % (365 + leapInput),
          label: "Day of year"
        },
        month: {
          value: d => d.getUTCMonth() + 1,
          label: "Month"
        },
        dayOfMonth: {
          value: d => d.getUTCDate(),
          label: "Day of month"
        },
      },
      tip: {
        format: {
          dayOfYear: true,
          month: true,
          dayOfMonth: true,
          x: true,
          y: true,
          fill: false,
          text: false,
        }
      },
      monospace: true,
      fontSize: "13px"})
  ]
})
```

</div>

<span class="radiotitle">First <span class="tool"
data-bs-toggle="tooltip" data-bs-title="day of week">doW</span> of the
Gregorian calendar year</span>

``` {ojs}
//| echo: false
//| label: centerradio
//| className: radiobuttons
viewof dotwInput = Inputs.radio([
  "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat",
  ], {value: gregBoyDotwStr})
```

</div>

There are two range inputs labeled “Day of year” because every
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> can be expressed as either a
positive or a negative integer. The
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> is the number of
days that have passed in the year, the [absolute
value](https://en.wikipedia.org/wiki/Absolute_value#:~:text=non%2Dnegative%29-,magnitude%20of,measured%20without%20regard%20to%20its%20sign,-.%20Namely%2C)
of the “negative integer
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>”
(<a href="#nid" id="negativeintegerdoy" class="tool"
data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>) is the number of
days left in the year, and their
[difference](https://en.wikipedia.org/wiki/Subtraction#Notation_and_terminology:~:text=The%20result%20is%20the%20difference)
is the “end of year”
(<a href="#eoy" id="endofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>), which can be either
<span class="color364by365">365</span> or
<span class="color365by366">366</span>.

<div id="equationgroup00" class="equationgroup">

<span id="eq-pid">
pid = X × 10 + doX   (1)
</span>

<span id="eq-nid">
nid = pid − eoy   (2)
</span>

</div>

The distinction between
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> can be explained in
terms of [computer
programming](https://en.wikipedia.org/wiki/Computer_programming#:~:text=the%20composition%20of%20sequences%20of%20instructions%2C%20called%20programs%2C%20that%20computers%20can%20follow%20to%20perform%20tasks).
If we think of a year as an
[array](https://en.wikipedia.org/wiki/Array_(data_structure)#Element_identifier_and_addressing_formulas:~:text=a%20data%20structure%20consisting%20of%20a%20collection%20of%20elements%20(values%20or%20variables)%2C%20of%20same%20memory%20size%2C%20each%20identified%20by%20at%20least%20one%20array%20index)
and each day as an array element, a
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> is the number of elements in the
array, <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> is a [positive
index](https://en.wikipedia.org/wiki/Zero-based_numbering#:~:text=a%20way%20of%20numbering%20in%20which%20the%20initial%20element%20of%20a%20sequence%20is%20assigned%20the%20index%C2%A00),
and <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> is a [negative
index](https://en.wikipedia.org/wiki/Array_slicing#:~:text=specify%20an%20offset%20from%20the%20end%20of%20the%20array).
Array
[indexes](https://en.wikipedia.org/wiki/Array_(data_structure)#Element_identifier_and_addressing_formulas:~:text=individual%20objects%20are%20selected%20by%20an%20index)
can be used to obtain specific array elements individually via indexing
or in groups via [array
slicing](https://en.wikipedia.org/wiki/Array_slicing#:~:text=an%20operation%20that%20extracts%20a%20subset%20of%20elements%20from%20an%20array).

The year+day <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date format is short for
<span class="nowrap">year+day/<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a></span>.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> truncates dates because the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> is not needed to specify a date,
remains constant for 366, 1095, or 2555
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, has only 2 possible values:
<span class="color364by365">365</span> or
<span class="color365by366">366</span>, and can be obtained either from
the <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> via
<a href="#eq-nid" class="quarto-xref">Equation 2</a> above or by passing
Year <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a> to
<a href="#eq-leap" class="quarto-xref">Equation 4</a> and then its
result to <a href="#eq-eoy" class="quarto-xref">Equation 5</a> below.

<div id="equationgroup01" class="equationgroup">

<span id="eq-modulus">
$$
\text{dividend} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} \text{modulus} = \text{dividend} - \text{modulus} \times \left\lfloor\dfrac{\text{dividend}}{\text{modulus}}\right\rfloor
 \qquad(3)$$
</span>

<span id="eq-leap">
$$
\text{leap}=\begin{cases}
  1&{\begin{alignedat}{2}
    \text{if}\\&(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}}{}&4&{}=0\\
    \href{https://en.wikipedia.org/wiki/Logical_conjunction}{\land}\\&(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}}{}&100&{}\neq0\\
    \href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor}\\&(\text{y} + 1)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}}{}&400&{}=0
  \end{alignedat}}\\\\
  0&{\text{otherwise}}\end{cases}
 \qquad(4)$$
</span>

<span id="eq-eoy">
eoy = 365 + leap   (5)
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
function leap(year = 0)
    year += 1
    year % 4 == 0 && year % 100 != 0 || year % 400 == 0
end
```

    leap (generic function with 2 methods)

``` julia
leap(2019)
```

    true

``` julia
leap(2020)
```

    false

### Observable JavaScript

``` {ojs}
function leap(year = 0) {
  year += 1;
  return year % 4 === 0 && year % 100 !== 0 || year % 400 === 0;
}
leap(2019)
leap(2020)
```

### Python

``` python
def leap(year=0):
    year += 1
    return year % 4 == 0 and year % 100 != 0 or year % 400 == 0
leap(2019)
```

    True

``` python
leap(2020)
```

    False

### R

``` r
leap <- function(year = 0) {
  year <- year + 1
  year %% 4 == 0 & year %% 100 != 0 | year %% 400 == 0
}
leap(2019)
```

    [1] TRUE

``` r
leap(2020)
```

    [1] FALSE

</div>

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> categorizes each date as a
[countdown](https://en.wikipedia.org/wiki/Countdown#:~:text=a%20sequence%20of%20backward%20counting%20to%20indicate%20the%20time%20remaining%20before%20an%20event%20is%20scheduled%20to%20occur)
or countup date, depending on whether the date counts **up** the days
**since** Year <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a> or counts **down** the days **until** Year
<a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a>+1. The current year+day
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> date,
<span class="nowrap">${decYearColor()}<span class="mono">+</span>${decDotyPadColor()}</span>,
informs us that Year ${decYearColor()} began ${decDotyColor()}
${decDotyDays} ago, whereas its countdown equivalent,
<span class="nowrap">${nextYearColor()}−${TminusPaddedColor()}</span>,
tells us that Year ${nextYearColor()} will begin in ${TminusColor()}
${TminusDays}.

<div id="equationgroup02" class="equationgroup">

<span id="eq-updown">
$$\text{y}+\dfrac{\text{pid}}{\text{eoy}} = \text{y} + 1 + \dfrac{\text{nid}}{\text{eoy}} \qquad(6)$$
</span>

</div>

Both <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a> can be useful. If
we wanted to add 285 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> to the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> selected below, for example to
predict when a pregnant🤰woman will give birth to a baby👩‍🍼(Jukic et al.
2013+215), we should add 285 to the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> if it is less than
80 in a common year or less than 81 in a leap year, but otherwise we
should add 1 to the year and add 285 to the
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>: ${easyDoyColor} +
285 = ${easySumColor}.

``` {ojs}
//| echo: false
//| label: boundsliders
//| class: sliders
//| code-copy: false
Inputs.bind(Inputs.range([0, 364 + leapInput], {step: 1, label: "Day of year"}), viewof dotyInput)
Inputs.bind(Inputs.range([-365 - leapInput, -1], {step: 1, label: "Day of year"}), viewof dotyInput1)
```

Every <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>,
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a>, and
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> has an associated Decolor that can be
expressed as a
[hexadecimal](https://en.wikipedia.org/wiki/Web_colors#Hex_triplet:~:text=hexadecimal%20number%20used%20in%20HTML%2C%20CSS%2C%20SVG%2C%20and%20other%20computing%20applications%20to%20represent%20colors)
(<a href="#hex" id="hexadecimal" class="tool" data-bs-toggle="tooltip"
data-bs-title="hexadecimal">hex</a>), “[hue saturation
lightness](https://en.wikipedia.org/wiki/HSL_and_HSV#:~:text=the%20two%20most%20common%20cylindrical%2Dcoordinate%20representations%20of%20points%20in%20an%20RGB%20color%20model)”
(<a href="#hsl" id="huesaturationlightness" class="tool"
data-bs-toggle="tooltip"
data-bs-title="hue saturation lightness">HSL</a>), or
“[<span class="color0">red</span> <span class="color4">green</span>
<span class="color7">blue</span>](https://en.wikipedia.org/wiki/RGB_color_model#:~:text=an%20additive%20color%20model)”
(<a href="#rgb" id="redgreenblue" class="tool" data-bs-toggle="tooltip"
data-bs-title="red green blue">RGB</a>) triplet. Use the “Day of year”
range inputs above to choose from the ${nDaysInput}
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a>, 37
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, and 10
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> that can be displayed in
<a href="#tbl-color" class="quarto-xref">Table 1</a> below and compare
their corresponding
[hue](https://en.wikipedia.org/wiki/Hue#:~:text=an%20angular%20position%20around%20a%20central%20or%20neutral%20point%20or%20axis%20on%20a%20color%20space%20coordinate%20diagram)
degrees (<a href="#hdeg" class="tool" data-bs-toggle="tooltip"
data-bs-title="HSL or HSV degrees">h°</a>) and
<a href="#hex" class="tool" data-bs-toggle="tooltip"
data-bs-title="hexadecimal">hex</a> and
<a href="#rgb" class="tool" data-bs-toggle="tooltip"
data-bs-title="red green blue">RGB</a> triplets.

<table>
<colgroup>
<col style="width: 38%" />
<col style="width: 11%" />
<col style="width: 8%" />
<col style="width: 8%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 11%" />
</colgroup>
<thead>
<tr>
<th></th>
<th></th>
<th><a href="#hdeg" class="tool" data-bs-toggle="tooltip"
data-bs-title="HSL or HSV degrees">h°</a></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="hexadecimal">hex</span></th>
<th><span class="color0">red</span></th>
<th><span class="color4">green</span></th>
<th><span class="color7">blue</span></th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a></td>
<td>${dotyInputColor1}</td>
<td>${dotyInputColor2}</td>
<td>${dotyInputColor3}</td>
<td>${dotyInputColor4}</td>
<td>${dotyInputColor5}</td>
<td>${dotyInputColor6}</td>
</tr>
<tr>
<td><a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a></td>
<td>${dotyInputDekColor1}</td>
<td>${dotyInputDekColor2}</td>
<td>${dotyInputDekColor3}</td>
<td>${dotyInputDekColor4}</td>
<td>${dotyInputDekColor5}</td>
<td>${dotyInputDekColor6}</td>
</tr>
<tr>
<td><a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a></td>
<td>${dotyInputDodColor1}</td>
<td>${dotyInputDodColor2}</td>
<td>${dotyInputDodColor3}</td>
<td>${dotyInputDodColor4}</td>
<td>${dotyInputDodColor5}</td>
<td>${dotyInputDodColor6}</td>
</tr>
</tbody>
</table>

The [radio](https://observablehq.com/@observablehq/input-radio) input
beneath the plots selects the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> for
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${january1doyColor()}, the first day of the
Gregorian calendar year. Changing the
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${january1doyColor()}
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> shifts every Gregorian calendar date
by 1 to 6 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> without affecting Decalendar. A leap year
that begins on the last
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>,
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color6by7">6</span>,
has an extra “week of year”
(<a href="#woy" id="weekofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>), but its first and last
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>, Weeks 0 and 53, each contribute
only 1 day to the year.

Even though weeks determine the shape of the Gregorian calendar plot,
its cell values are “days of month”
(<a href="#dom" id="dayofmonth" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a>). We can uniquely identify🪪a
specific day in any year with a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>, rather than a
month and a <a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>. Except for
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> in leap
years, every year has the same
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a>, and months, but not
the same weeks. It takes 5, 6, 7, 11, or 12 years for a
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${january1doyColor()}
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> to recur.

The number of forms that the Gregorian calendar can take, 14, is the
product of 7 <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> and 2 year lengths. If we set aside
an extra copy of a printed🖨️Gregorian calendar on
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${january1doyColor()}, we would have to wait 6,
11, 12, 28, or 40 years to use it. We can make the leap year form of
Decalendar apply to any year by putting a [multiplication
sign](https://en.wikipedia.org/wiki/Multiplication_sign) above the
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> in
<span class="color0">36<span class="acutegrave">5̽</span></span>.

In <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>,
<span class="color0">36<span class="acutegrave">5̽</span></span> stands
for <span class="color0">365</span>×`leap`, where `leap` is the
[left-hand
side](https://en.wikipedia.org/wiki/Sides_of_an_equation#:~:text=the%20expression%20on%20the%20left%20of%20the%20%22%3D%22%20is%20the%20left%20side%20of%20the%20equation)
of <a href="#eq-leap" class="quarto-xref">Equation 4</a>. If `leap` is
1, Year <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a> is a leap year and
<span class="color0">36<span class="acutegrave">5̽</span></span> is
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span>, the
last day of Year <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a>. If `leap` is 0, Year
<a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a> is a common year and
<span class="color0">36<span class="acutegrave">5̽</span></span> is
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span>, the first day of
Year <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="year">y</a>+1. This approach unites the common and leap
year forms of Decalendar into a [perennial
calendar](https://en.wikipedia.org/wiki/Perennial_calendar#:~:text=a%20calendar%20that%20applies%20to%20any%20year%2C%20keeping%20the%20same%20dates)
that can be reused♻️every year.

# Day of dek (doX)

As opposed to a week, an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> can be split evenly into either
5 pairs of days or 2 equal halves called “pentadays of dek”
(<a href="#pox" id="pentadayofxun" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of dek">PoX</a>). Likewise, a common year can
be divided evenly into 73 groups of 5 days called “pentadays”
(<a href="#p" id="pentaday" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>):
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a><span class="color0">0</span> to
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color360by365">72</span>. The
last <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a> of a leap year,
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color365by366">73</span>,
consists of the final day of the leap year,
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span>, and the
first 4 days of the subsequent year:
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> to
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color003">3</span>.

In the context of a common year,
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color0">73</span> is
synonymous with <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color0">0</span> of the
succeeding year. To obtain the current
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a>, we divide the current
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> by 5 and then use
the [floor
function](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions#:~:text=the%20function%20that%20takes%20a%20real%20number%20x%20as%20input%20and%20returns%20the%20greatest%20integer%20less%20than%20or%20equal%20to%20x)
as in <a href="#eq-poy" class="quarto-xref">Equation 10</a> to discard
the [fractional
part](https://en.wikipedia.org/wiki/Fractional_part#:~:text=the%20excess%20beyond%20that%20number%27s%20integer%20part)
of the quotient: ${decPentColor} = <a
href="https://en.wikipedia.org/wiki/Fractional_part#:~:text=the%20excess%20beyond%20that%20number%27s%20integer%20part"
class="nounder">⌊</a>${decDotyColor()} / 5<a
href="https://en.wikipedia.org/wiki/Fractional_part#:~:text=the%20excess%20beyond%20that%20number%27s%20integer%20part"
class="nounder">⌋</a>. If we divide a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> or a
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> by 5, the remainder will be its
corresponding “day of pentaday”
(<a href="#dop" id="dayofpentaday" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of pentaday">doP</a>): ${decDotpColor} =
${decDotyColor()}
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
5.

<div id="equationgroup03" class="equationgroup">

<span id="eq-xun">
$$\text{X} = \left\lfloor\dfrac{\text{pid}}{10}\right\rfloor \qquad(7)$$
</span> <span id="eq-dox">
$$\text{doX} = \text{pid} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 10 \qquad(8)$$
</span> <span id="eq-pox">
$$\text{PoX} = \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doX} \> 4\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]} \qquad(9)$$
</span> <span id="eq-poy">
$$\text{⬠} = \left\lfloor\dfrac{\text{pid}}{5}\right\rfloor \qquad(10)$$
</span> <span id="eq-dop">
$$\text{doP = doX} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 5 \qquad(11)$$
</span>

</div>

In <a href="#fig-zero" class="quarto-xref">Diagram 1</a> below, each row
is a <a href="#pox" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday of dek">PoX</a> and each square node is a
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a>.
<a href="#fig-zero" class="quarto-xref">Diagram 1</a> visualizes
Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
a <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedule that plans for
exactly 219 work days per year, which is about an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> more than the 208 to 210 work
days per year provisioned by a [four-day
workweek](https://en.wikipedia.org/wiki/Four-day_workweek#:~:text=an%20arrangement%20where%20a%20workplace%20or%20place%20of%20education%20has%20its%20employees%20or%20students%20work%20or%20attend%20school%2C%20college%20or%20university%20over%20the%20course%20of%20four%20days%20per%20week).
Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
designates <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color1">1</span>,
<span class="color2">2</span>, <span class="color3">3</span>,
<span class="color6">6</span>, <span class="color7">7</span>, and
<span class="color8">8</span> as work days and
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span>,
<span class="color4">4</span>, <span class="color5">5</span>, and
<span class="color9">9</span> as rest days.

<div class="centered">

### Schedule <span class="color14by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> (<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span> to <span class="color9">9</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-8.svg"
style="width:9.35in;height:8.37in" loading="lazy" />

# Liminal interconnecting margin (lim)

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> identifies groups of days
between <a href="#dop" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of pentaday">DoP</a> <span class="color0">0</span>
and <span class="color8">4</span> as “pentaday interquintile ranges”
(<a href="#pir" id="pentadayinterquintilerange" class="tool"
data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile ranges">Pir</a>):
<a href="#dop" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of pentaday">DoP</a> <span class="color2">1</span>,
<span class="color4">2</span>, and <span class="color6">3</span>.
Similarly, the days betwixt
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span> and
<span class="color9">9</span> are “dek interdecile ranges”
(<a href="#xir" id="xuninterdecilerange" class="tool"
data-bs-toggle="tooltip" data-bs-title="dek interdecile ranges">Xir</a>).
The names for <a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile range">Pir</a> and
<a href="#xir" class="tool" data-bs-toggle="tooltip"
data-bs-title="dek interdecile range">Xir</a> are inspired by the terms
[quintile](https://en.wiktionary.org/wiki/quintile#:~:text=quantiles%20which%20divide%20an%20ordered%20sample%20population%20into%20five%20equally%20numerous%20subsets),
[decile](https://en.wikipedia.org/wiki/Decile#:~:text=nine%20values%20that%20divide%20the%20sorted%20data%20into%20ten%20equal%20parts),
and [interquartile
range](https://en.wikipedia.org/wiki/Interquartile_range#:~:text=a%20measure%20of%20statistical%20dispersion).
If we follow Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
a <a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile range">Pir</a> is to a
[workweek](https://en.wikipedia.org/wiki/Workweek_and_weekend#:~:text=the%20part%20of%20the%20seven%2Dday%20week%20devoted%20to%20working)
as a <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a> is to a week and as an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> is to a
[fortnight](https://en.wikipedia.org/wiki/Fortnight#:~:text=a%20unit%20of%20time%20equal%20to%2014%20days).

The pair of days between two
<a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile ranges">Pir</a> is called a
“[liminal](https://en.wikipedia.org/wiki/Liminality#:~:text=the%20quality%20of%20ambiguity%20or%20disorientation%20that%20occurs%20in%20the%20middle%20stage%20of%20a%20rite%20of%20passage)
interconnecting margin”
(<a href="#lim" id="liminalinterconnectingmargin" class="tool"
data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a>). The last
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a> of a common year,
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color364by365">73</span>, comprises
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by365">364</span> and
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> and is synonymous
with <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color364by365">0</span> of the subsequent year. In a leap
year, <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color364by366">73</span> consists of
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by366">364</span> and
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> and
overlaps with <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color365by366">74</span>, which is composed of
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> and
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> and is equivalent
to <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color365by366">0</span> of the ensuing year.

Except for <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color365by366">74</span>, every even-numbered
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a> is the border
that separates two <a href="#xir" class="tool" data-bs-toggle="tooltip"
data-bs-title="dek interdecile ranges">Xir</a>. With the exception of
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color364by365">73</span>, every odd-numbered
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a> is flanked by the
two <a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile ranges">Pir</a> within each
<a href="#xir" class="tool" data-bs-toggle="tooltip"
data-bs-title="dek interdecile range">Xir</a>.
<a href="#fig-zerocomm" class="quarto-xref">Diagram 2</a> below shows
the final five <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> of a common year and the first five
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> of the following year, which
include the last day of
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color359by365">72</span>,
<a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile range">Pir</a>
<span class="color361by365">72</span>,
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color364by365">0</span>,
<a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile range">Pir</a>
<span class="color001">0</span>, and the first day of
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">Lim</a>
<span class="color004">1</span>.

<div class="centered">

### Schedule <span class="color14by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> (<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color360by365">72</span> and <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a><span class="color0">0</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-18.svg"
style="width:11.14in;height:7.95in" loading="lazy" />

The diagrams above illustrate that the transition from a common year
preserves the alternating pattern of two-day
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margins">lim</a> and three-day
<a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile ranges">Pir</a>. After 4 or 8
years, this pattern is interrupted by
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margins">Lim</a>
<span class="color364by366">73</span> and
<span class="color365by366">74</span> at the end of a leap year. In
<a href="#fig-zeroleap" class="quarto-xref">Diagram 3</a> below, this
interruption manifests as an extra
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> per row which puts
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by366">364</span>
alongside <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color365by366">365</span> and
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color004">4</span> beside
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color005by365">5</span> in a
two-by-two grid.

<div class="centered">

### Schedule <span class="color14by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> (<span class="tool" data-bs-toggle="tooltip" data-bs-title="day">d</span><span class="color360by366">360</span> to <span class="tool" data-bs-toggle="tooltip" data-bs-title="day">d</span><span class="color365by366">365</span> and <span class="tool" data-bs-toggle="tooltip" data-bs-title="day">d</span><span class="color0">0</span> to <span class="tool" data-bs-toggle="tooltip" data-bs-title="day">d</span><span class="color005by365">5</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-16.svg"
style="width:11.98in;height:4.09in" loading="lazy" />

According to Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
<a href="#pir" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday interquintile ranges">Pir</a> only contain work
days and <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margins">lim</a> are solely made
up of rest days. When we follow Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
a <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a> is the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> analog of a weekend. To
make <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margins">lim</a> appear more like
weekends we can start from
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">DoX</a> <span class="color1">1</span> instead
of <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">DoX</a> <span class="color0">0</span> as in
<a href="#fig-one" class="quarto-xref">Diagram 4</a> below, which
displays its <a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margin">lim</a> as a two-by-two
square on the right like
<a href="#lim" class="tool" data-bs-toggle="tooltip"
data-bs-title="liminal interconnecting margins">Lim</a>
<span class="color364by366">73</span> and
<span class="color004">1</span> in
<a href="#fig-zeroleap" class="quarto-xref">Diagram 3</a> above.

<div class="centered">

### Schedule <span class="color14by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> (<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color1">1</span> to <span class="color0">0</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-14.svg"
style="width:9.35in;height:5.28in" loading="lazy" />

The order of <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> in
<a href="#fig-one" class="quarto-xref">Diagram 4</a> is different from
all of the previous diagrams, but all of the diagrams above show
Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
because the categorization of
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> as work or rest days remains
unchanged. If we left
[rotate](https://en.wikipedia.org/wiki/Circular_shift#:~:text=moving%20the%20final%20entry%20to%20the%20first%20position%2C%20while%20shifting%20all%20other%20entries%20to%20the%20next%20position%2C%20or%20by%20performing%20the%20inverse%20operation)
(↺) the <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> categories of Schedule
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
by 1 day, we get the Schedule <span class="color28by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedule:
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> ↺
1 = <span class="color28by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>.
Schedule <span class="color28by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>
groups rest days at the end of each
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a>.

<div class="centered">

### Schedule <span class="color28by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span> (<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span> to <span class="color9">9</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-12.svg"
style="width:9.35in;height:5.28in" loading="lazy" />

If we adhere to Schedule <span class="color28by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>,
there will be 4 consecutive work days during any transition from a leap
year. To limit the number of consecutive work days to 3, we could right
rotate (↻) Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
and obtain Schedule <span class="color07by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal F is decimal 7 or binary 00111">F</span>:
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span> ↻
1 = <span class="color07by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal F is decimal 7 or binary 00111">F</span>.
Unlike Schedule <span class="color28by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal X is decimal 28 or binary 11100">X</span>,
Schedules <span class="color07by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal F is decimal 7 or binary 00111">F</span>
and <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
handle yearly transitions gracefully and always provision exactly 219
work days per year.

<div class="centered">

### Schedule <span class="color07by32 tool" data-bs-toggle="tooltip" data-bs-title="duotrigesimal F is decimal 7 or binary 00111">F</span> (<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span> to <span class="color9">9</span>)

</div>

<img src="index_files/figure-commonmark/mermaid-figure-10.svg"
style="width:8.25in;height:4.41in" loading="lazy" />

There are 32 <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedules which can be
expressed as a five-bit (<span class="tool" data-bs-toggle="tooltip"
data-bs-title="five-bit">5b</span>)
[binary](https://en.wikipedia.org/wiki/Binary_number#:~:text=only%20two%20symbols%20for%20the%20natural%20numbers%3A%20typically%200%20%28zero%29%20and%201%20%28one%29)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="binary">[base](https://en.wikipedia.org/wiki/Radix#:~:text=the%20number%20of%20unique%20digits)2</span>)
sequence. Of these 32 binary sequences, 8 are
[palindromes](https://en.wikipedia.org/wiki/Palindrome#:~:text=reads%20the%20same%20backwards%20as%20forwards).
If a <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedule can be represented
by a <span class="tool" data-bs-toggle="tooltip"
data-bs-title="five-bit">5b</span> palindrome such as
<span class="color14by32">01110</span>, we can identify its work and
rest days by the last digit of an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> with an [acute
accent](https://en.wikipedia.org/wiki/Acute_accent#:~:text=a%20diacritic%20used%20in%20many%20modern%20written%20languages%20with%20alphabets%20based%20on%20the%20Latin%2C%20Cyrillic%2C%20and%20Greek%20scripts)
(<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="acute">d́</span></a>) in common years or a double acute accent
(<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="doubleacute">d̋</span></a>) in leap years.

# Mixed integer doy (mid)

We can sum an <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> with 1 to get an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="acute">d́</span></a>,
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="acute">d́</span></a> =
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> + 1, or with 2 to
get an <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="doubleacute">d̋</span></a>:
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="doubleacute">d̋</span></a> =
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> + 2.
<a href="#tbl-vincommon" class="quarto-xref">Table 2</a> below displays
the <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a>,
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a>,
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a>, and “mixed integer
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a>”
(<a href="#mid" id="mixedintegerdoy" class="tool"
data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year">mid</a>) of the first and
last 11 days of a common year. We can use the last digit of any
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a> that is derived from
an <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> to discern between
the work and rest days of any of the 32
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> <span class="tool"
data-bs-toggle="tooltip" data-bs-title="five-bit">5b</span> schedules in
common years.

The horizontal line above all but the last digit of each
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span
class="overline">m̅i̅</span>d</a> in
<a href="#tbl-vincommon" class="quarto-xref">Table 2</a> is called a
[vinculum](https://en.wikipedia.org/wiki/Vinculum_(symbol)#:~:text=a%20horizontal%20line%20used%20in%20mathematical%20notation%20for%20various%20purposes).
In <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, a vinculum negates any
digit beneath it. A negated zero is equal to zero:
<span class="color0">-0</span> =
<span class="color0"><span class="overline">0̅</span></span> =
<span class="color0">0</span>. Day
<span class="color364by365">-1</span>,
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by365"><span class="overline">1̅</span></span>,
and <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color364by365"><span class="overline">1̅</span>9</span>
all denote the last day of the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year:
<span class="color364by365">-1</span> =
<span class="color364by365"><span class="overline">1̅</span></span> =
<span class="color364by365"><span class="overline">1̅</span>9</span> =
-10 + 9. The current
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> countdown date can be
written as ${nextYearColor()}−${TminusPaddedColor()},
${nextYearColor()}+<span class="overline">${TminusPaddedColor()}</span>,
${nextYearColor()}+<span class="overline">${decNixAbsColor()}</span>${decDoxNidMidColor()},
or
${nextYearColor()}+<span class="overline">${decNihAbsColor()}</span>${decDohNidMidPadColor()}.

<div class="centered">

### Common year examples of <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> with or without an acute accent or a vinculum

</div>

<div class="d-block d-xl-none">

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 23%" />
<col style="width: 26%" />
<col style="width: 26%" />
</colgroup>
<thead>
<tr>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0">-365</span></td>
<td><span class="color0 nowrap">-36<span
class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color5">5</span></span></td>
</tr>
<tr>
<td><span class="color001">1</span></td>
<td><span class="color001">-364</span></td>
<td><span class="color001 nowrap">-36<span
class="acute">3́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color6">6</span></span></td>
</tr>
<tr>
<td><span class="color002">2</span></td>
<td><span class="color002">-363</span></td>
<td><span class="color002 nowrap">-36<span
class="acute">2́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color7">7</span></span></td>
</tr>
<tr>
<td><span class="color003">3</span></td>
<td><span class="color003">-362</span></td>
<td><span class="color003 nowrap">-36<span
class="acute">1́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color8">8</span></span></td>
</tr>
<tr>
<td><span class="color004">4</span></td>
<td><span class="color004">-361</span></td>
<td><span class="color004 nowrap">-36<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color9">9</span></span></td>
</tr>
<tr>
<td><span class="color005by365">5</span></td>
<td><span class="color005by365">-360</span></td>
<td><span class="color005by365 nowrap">-35<span
class="acute">9́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color0">0</span></span></td>
</tr>
<tr>
<td><span class="color006">6</span></td>
<td><span class="color006">-359</span></td>
<td><span class="color006 nowrap">-35<span
class="acute">8́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color1">1</span></span></td>
</tr>
<tr>
<td><span class="color007">7</span></td>
<td><span class="color007">-358</span></td>
<td><span class="color007 nowrap">-35<span
class="acute">7́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color2">2</span></span></td>
</tr>
<tr>
<td><span class="color008by365">8</span></td>
<td><span class="color008by365">-357</span></td>
<td><span class="color008by365 nowrap">-35<span
class="acute">6́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color3">3</span></span></td>
</tr>
<tr>
<td><span class="color009">9</span></td>
<td><span class="color009">-356</span></td>
<td><span class="color009 nowrap">-35<span
class="acute">5́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color4">4</span></span></td>
</tr>
<tr>
<td><span class="color010">10</span></td>
<td><span class="color010">-355</span></td>
<td><span class="color010 nowrap">-35<span
class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color5">5</span></span></td>
</tr>
<tr>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
</tr>
<tr>
<td><span class="color354by365">354</span></td>
<td><span class="color354by365">-11</span></td>
<td><span class="color354by365 nowrap">-1<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color345by365">2̅</span></span><span
class="color9">9</span></span></td>
</tr>
<tr>
<td><span class="color355by365">355</span></td>
<td><span class="color355by365">-10</span></td>
<td><span class="color355by365">-<span
class="acute">9́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color0">0</span></span></td>
</tr>
<tr>
<td><span class="color356by365">356</span></td>
<td><span class="color356by365">-9</span></td>
<td><span class="color356by365">-<span
class="acute">8́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color1">1</span></span></td>
</tr>
<tr>
<td><span class="color357by365">357</span></td>
<td><span class="color357by365">-8</span></td>
<td><span class="color357by365">-<span
class="acute">7́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color2">2</span></span></td>
</tr>
<tr>
<td><span class="color358by365">358</span></td>
<td><span class="color358by365">-7</span></td>
<td><span class="color358by365">-<span
class="acute">6́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color3">3</span></span></td>
</tr>
<tr>
<td><span class="color359by365">359</span></td>
<td><span class="color359by365">-6</span></td>
<td><span class="color359by365">-<span
class="acute">5́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color4">4</span></span></td>
</tr>
<tr>
<td><span class="color360by365">360</span></td>
<td><span class="color360by365">-5</span></td>
<td><span class="color360by365">-<span
class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color5">5</span></span></td>
</tr>
<tr>
<td><span class="color361by365">361</span></td>
<td><span class="color361by365">-4</span></td>
<td><span class="color361by365">-<span
class="acute">3́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color6">6</span></span></td>
</tr>
<tr>
<td><span class="color362by365">362</span></td>
<td><span class="color362by365">-3</span></td>
<td><span class="color362by365">-<span
class="acute">2́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color7">7</span></span></td>
</tr>
<tr>
<td><span class="color363by365">363</span></td>
<td><span class="color363by365">-2</span></td>
<td><span class="color363by365">-<span
class="acute">1́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color8">8</span></span></td>
</tr>
<tr>
<td><span class="color364by365">364</span></td>
<td><span class="color364by365">-1</span></td>
<td><span class="color364by365">-<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color9">9</span></span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-none d-xl-block">

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 13%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a></th>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0">-365</span></td>
<td><span class="color0 nowrap">-36<span
class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color5">5</span></span></td>
<td><span class="color354by365">354</span></td>
<td><span class="color354by365">-11</span></td>
<td><span class="color354by365">-1<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color345by365">2̅</span></span><span
class="color9">9</span></span></td>
</tr>
<tr>
<td><span class="color001">1</span></td>
<td><span class="color001">-364</span></td>
<td><span class="color001">-36<span class="acute">3́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color6">6</span></span></td>
<td><span class="color355by365">355</span></td>
<td><span class="color355by365">-10</span></td>
<td><span class="color355by365">-<span
class="acute">9́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color0">0</span></span></td>
</tr>
<tr>
<td><span class="color002">2</span></td>
<td><span class="color002">-363</span></td>
<td><span class="color002">-36<span class="acute">2́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color7">7</span></span></td>
<td><span class="color356by365">356</span></td>
<td><span class="color356by365">-9</span></td>
<td><span class="color356by365">-<span
class="acute">8́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color1">1</span></span></td>
</tr>
<tr>
<td><span class="color003">3</span></td>
<td><span class="color003">-362</span></td>
<td><span class="color003">-36<span class="acute">1́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color8">8</span></span></td>
<td><span class="color357by365">357</span></td>
<td><span class="color357by365">-8</span></td>
<td><span class="color357by365">-<span
class="acute">7́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color2">2</span></span></td>
</tr>
<tr>
<td><span class="color004">4</span></td>
<td><span class="color004">-361</span></td>
<td><span class="color004">-36<span class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color360by365">3̅7̅</span></span><span
class="color9">9</span></span></td>
<td><span class="color358by365">358</span></td>
<td><span class="color358by365">-7</span></td>
<td><span class="color358by365">-<span
class="acute">6́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color3">3</span></span></td>
</tr>
<tr>
<td><span class="color005by365">5</span></td>
<td><span class="color005by365">-360</span></td>
<td><span class="color005by365">-35<span
class="acute">9́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color0">0</span></span></td>
<td><span class="color359by365">359</span></td>
<td><span class="color359by365">-6</span></td>
<td><span class="color359by365">-<span
class="acute">5́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color4">4</span></span></td>
</tr>
<tr>
<td><span class="color006">6</span></td>
<td><span class="color006">-359</span></td>
<td><span class="color006">-35<span class="acute">8́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color1">1</span></span></td>
<td><span class="color360by365">360</span></td>
<td><span class="color360by365">-5</span></td>
<td><span class="color360by365">-<span
class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color5">5</span></span></td>
</tr>
<tr>
<td><span class="color007">7</span></td>
<td><span class="color007">-358</span></td>
<td><span class="color007">-35<span class="acute">7́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color2">2</span></span></td>
<td><span class="color361by365">361</span></td>
<td><span class="color361by365">-4</span></td>
<td><span class="color361by365">-<span
class="acute">3́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color6">6</span></span></td>
</tr>
<tr>
<td><span class="color008by365">8</span></td>
<td><span class="color008by365">-357</span></td>
<td><span class="color008by365">-35<span
class="acute">6́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color3">3</span></span></td>
<td><span class="color362by365">362</span></td>
<td><span class="color362by365">-3</span></td>
<td><span class="color362by365">-<span
class="acute">2́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color7">7</span></span></td>
</tr>
<tr>
<td><span class="color009">9</span></td>
<td><span class="color009">-356</span></td>
<td><span class="color009">-35<span class="acute">5́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color4">4</span></span></td>
<td><span class="color363by365">363</span></td>
<td><span class="color363by365">-2</span></td>
<td><span class="color363by365">-<span
class="acute">1́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color8">8</span></span></td>
</tr>
<tr>
<td><span class="color010">10</span></td>
<td><span class="color010">-355</span></td>
<td><span class="color010">-35<span class="acute">4́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color005by365">3̅6̅</span></span><span
class="color5">5</span></span></td>
<td><span class="color364by365">364</span></td>
<td><span class="color364by365">-1</span></td>
<td><span class="color364by365">-<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color355by365">1̅</span></span><span
class="color9">9</span></span></td>
</tr>
</tbody>
</table>

</div>

In a common year, the last digits of
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a> run antiparallel to each other like
complementary strands of [deoxyribonucleic
acid](https://en.wikipedia.org/wiki/DNA#:~:text=a%20polymer%20composed%20of%20two%20polynucleotide%20chains%20that%20coil%20around%20each%20other%20to%20form%20a%20double%20helix)🧬,
but in place of
[adenine](https://en.wikipedia.org/wiki/Adenine#:~:text=a%20purine%20nucleotide%20base%20that%20is%20found%20in%20DNA)
to
[thymine](https://en.wikipedia.org/wiki/Thymine#:~:text=one%20of%20the%20four%20nucleotide%20bases%20in%20the%20nucleic%20acid%20of%20DNA)
and
[cytosine](https://en.wikipedia.org/wiki/Cytosine#:~:text=one%20of%20the%20four%20nucleotide%20bases%20found%20in%20DNA)
to
[guanine](https://en.wikipedia.org/wiki/Guanine#:~:text=one%20of%20the%20four%20main%20nucleotide%20bases),
the pattern is <span class="color0">0</span> to
<span class="color5"><span class="acute">4́</span></span>,
<span class="color1">1</span> to
<span class="color4"><span class="acute">3́</span></span>,
<span class="color2">2</span> to
<span class="color3"><span class="acute">2́</span></span>,
<span class="color3">3</span> to
<span class="color2"><span class="acute">1́</span></span>,
<span class="color4">4</span> to
<span class="color1"><span class="acute">0́</span></span>, and so on.
The final digits of <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="doubleacute">d̋</span></a> follow the same pattern in leap years:
<span class="color0">0</span> to
<span class="color6"><span class="doubleacute">4̋</span></span>,
<span class="color1">1</span> to
<span class="color5"><span class="doubleacute">3̋</span></span>,
<span class="color2">2</span> to
<span class="color4"><span class="doubleacute">2̋</span></span>,
<span class="color3">3</span> to
<span class="color3"><span class="doubleacute">1̋</span></span>,
<span class="color4">4</span> to
<span class="color2"><span class="doubleacute">0̋</span></span>, and so
on.

The last digits of <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> and
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a> are misaligned by 4
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in leap years and by 5
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in common years.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> maintains the appearance of
a misalignment of 5 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in leap years by adding 1 to each
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span
class="overline">m̅i̅</span>d</a> and placing a [grave
accent](https://en.wikipedia.org/wiki/Grave_accent#:~:text=a%20diacritical%20mark%20used%20to%20varying%20degrees%20in%20French%2C%20Dutch%2C%20Portuguese%2C%20Italian%2C%20Catalan%20and%20many%20other%20Western%20European%20languages)
over its final digit:
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span
class="overline">m̅i̅</span>d</a> + 1 =
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span
class="overline">m̅i̅</span><span class="grave">d̀</span></a>. In general,
actual <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> such as
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a> or
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a> are 1 or 2 less than their apparent
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> counterparts:
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="acute">d́</span></a>,
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="doubleacute">d̋</span></a>, or
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span><span class="grave">d̀</span></a>.

<div class="centered">

### Leap year examples of <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> with or without a double acute accent or a vinculum and a grave accent

</div>

<div class="d-block d-xl-none">

<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 22%" />
<col style="width: 26%" />
<col style="width: 27%" />
</colgroup>
<thead>
<tr>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="doubleacute">d̋</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span><span class="grave">d̀</span></a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0">-366</span></td>
<td><span class="color0">-36<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
</tr>
<tr>
<td><span class="color001">1</span></td>
<td><span class="color001">-365</span></td>
<td><span class="color001">-36<span
class="doubleacute">3̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color6"><span
class="grave">6̀</span></span></span></td>
</tr>
<tr>
<td><span class="color002">2</span></td>
<td><span class="color002">-364</span></td>
<td><span class="color002">-36<span
class="doubleacute">2̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color7"><span
class="grave">7̀</span></span></span></td>
</tr>
<tr>
<td><span class="color003">3</span></td>
<td><span class="color003">-363</span></td>
<td><span class="color003">-36<span
class="doubleacute">1̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color8"><span
class="grave">8̀</span></span></span></td>
</tr>
<tr>
<td><span class="color004">4</span></td>
<td><span class="color004">-362</span></td>
<td><span class="color004">-36<span
class="doubleacute">0̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color9"><span
class="grave">9̀</span></span></span></td>
</tr>
<tr>
<td><span class="color005by366">5</span></td>
<td><span class="color005by366">-361</span></td>
<td><span class="color005by366">-35<span
class="doubleacute">9̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
</tr>
<tr>
<td><span class="color006">6</span></td>
<td><span class="color006">-360</span></td>
<td><span class="color006">-35<span
class="doubleacute">8̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color1"><span
class="grave">1̀</span></span></span></td>
</tr>
<tr>
<td><span class="color007">7</span></td>
<td><span class="color007">-359</span></td>
<td><span class="color007">-35<span
class="doubleacute">7̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color2"><span
class="grave">2̀</span></span></span></td>
</tr>
<tr>
<td><span class="color008by366">8</span></td>
<td><span class="color008by366">-358</span></td>
<td><span class="color008by366">-35<span
class="doubleacute">6̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color3"><span
class="grave">3̀</span></span></span></td>
</tr>
<tr>
<td><span class="color009">9</span></td>
<td><span class="color009">-357</span></td>
<td><span class="color009">-35<span
class="doubleacute">5̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color4"><span
class="grave">4̀</span></span></span></td>
</tr>
<tr>
<td><span class="color010">10</span></td>
<td><span class="color010">-356</span></td>
<td><span class="color010">-35<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
</tr>
<tr>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
</tr>
<tr>
<td><span class="color355by366">355</span></td>
<td><span class="color355by366">-11</span></td>
<td><span class="color355by366">-<span
class="doubleacute">9̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
</tr>
<tr>
<td><span class="color356by366">356</span></td>
<td><span class="color356by366">-10</span></td>
<td><span class="color356by366">-<span
class="doubleacute">8̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color1"><span
class="grave">1̀</span></span></span></td>
</tr>
<tr>
<td><span class="color357by366">357</span></td>
<td><span class="color357by366">-9</span></td>
<td><span class="color357by366">-<span
class="doubleacute">7̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color2"><span
class="grave">2̀</span></span></span></td>
</tr>
<tr>
<td><span class="color358by366">358</span></td>
<td><span class="color358by366">-8</span></td>
<td><span class="color358by366">-<span
class="doubleacute">6̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color3"><span
class="grave">3̀</span></span></span></td>
</tr>
<tr>
<td><span class="color359by366">359</span></td>
<td><span class="color359by366">-7</span></td>
<td><span class="color359by366">-<span
class="doubleacute">5̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color4"><span
class="grave">4̀</span></span></span></td>
</tr>
<tr>
<td><span class="color360by366">360</span></td>
<td><span class="color360by366">-6</span></td>
<td><span class="color360by366">-<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
</tr>
<tr>
<td><span class="color361by366">361</span></td>
<td><span class="color361by366">-5</span></td>
<td><span class="color361by366">-<span
class="doubleacute">3̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color6"><span
class="grave">6̀</span></span></span></td>
</tr>
<tr>
<td><span class="color362by366">362</span></td>
<td><span class="color362by366">-4</span></td>
<td><span class="color362by366">-<span
class="doubleacute">2̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color7"><span
class="grave">7̀</span></span></span></td>
</tr>
<tr>
<td><span class="color363by366">363</span></td>
<td><span class="color363by366">-3</span></td>
<td><span class="color363by366">-<span
class="doubleacute">1̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color8"><span
class="grave">8̀</span></span></span></td>
</tr>
<tr>
<td><span class="color364by366">364</span></td>
<td><span class="color364by366">-2</span></td>
<td><span class="color364by366">-<span
class="doubleacute">0̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color9"><span
class="grave">9̀</span></span></span></td>
</tr>
<tr>
<td><span class="color365by366">365</span></td>
<td><span class="color365by366">-1</span></td>
<td><span class="color365by366">-<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color0">0̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-none d-xl-block">

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 13%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="doubleacute">d̋</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span><span class="grave">d̀</span></a></th>
<th><a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a></th>
<th><a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">ni<span
class="doubleacute">d̋</span></a></th>
<th><a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span><span class="grave">d̀</span></a></th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0">0</span></td>
<td><span class="color0">-366</span></td>
<td><span class="color0">-36<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
<td><span class="color355by366">355</span></td>
<td><span class="color355by366">-11</span></td>
<td><span class="color355by366">-<span
class="doubleacute">9̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
</tr>
<tr>
<td><span class="color001">1</span></td>
<td><span class="color001">-365</span></td>
<td><span class="color001">-36<span
class="doubleacute">3̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color6"><span
class="grave">6̀</span></span></span></td>
<td><span class="color356by366">356</span></td>
<td><span class="color356by366">-10</span></td>
<td><span class="color356by366">-<span
class="doubleacute">8̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color1"><span
class="grave">1̀</span></span></span></td>
</tr>
<tr>
<td><span class="color002">2</span></td>
<td><span class="color002">-364</span></td>
<td><span class="color002">-36<span
class="doubleacute">2̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color7"><span
class="grave">7̀</span></span></span></td>
<td><span class="color357by366">357</span></td>
<td><span class="color357by366">-9</span></td>
<td><span class="color357by366">-<span
class="doubleacute">7̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color2"><span
class="grave">2̀</span></span></span></td>
</tr>
<tr>
<td><span class="color003">3</span></td>
<td><span class="color003">-363</span></td>
<td><span class="color003">-36<span
class="doubleacute">1̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color8"><span
class="grave">8̀</span></span></span></td>
<td><span class="color358by366">358</span></td>
<td><span class="color358by366">-8</span></td>
<td><span class="color358by366">-<span
class="doubleacute">6̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color3"><span
class="grave">3̀</span></span></span></td>
</tr>
<tr>
<td><span class="color004">4</span></td>
<td><span class="color004">-362</span></td>
<td><span class="color004">-36<span
class="doubleacute">0̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color361by365">3̅7̅</span></span><span class="color9"><span
class="grave">9̀</span></span></span></td>
<td><span class="color359by366">359</span></td>
<td><span class="color359by366">-7</span></td>
<td><span class="color359by366">-<span
class="doubleacute">5̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color4"><span
class="grave">4̀</span></span></span></td>
</tr>
<tr>
<td><span class="color005by366">5</span></td>
<td><span class="color005by366">-361</span></td>
<td><span class="color005by366">-35<span
class="doubleacute">9̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
<td><span class="color360by366">360</span></td>
<td><span class="color360by366">-6</span></td>
<td><span class="color360by366">-<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
</tr>
<tr>
<td><span class="color006">6</span></td>
<td><span class="color006">-360</span></td>
<td><span class="color006">-35<span
class="doubleacute">8̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color1"><span
class="grave">1̀</span></span></span></td>
<td><span class="color361by366">361</span></td>
<td><span class="color361by366">-5</span></td>
<td><span class="color361by366">-<span
class="doubleacute">3̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color6"><span
class="grave">6̀</span></span></span></td>
</tr>
<tr>
<td><span class="color007">7</span></td>
<td><span class="color007">-359</span></td>
<td><span class="color007">-35<span
class="doubleacute">7̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color2"><span
class="grave">2̀</span></span></span></td>
<td><span class="color362by366">362</span></td>
<td><span class="color362by366">-4</span></td>
<td><span class="color362by366">-<span
class="doubleacute">2̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color7"><span
class="grave">7̀</span></span></span></td>
</tr>
<tr>
<td><span class="color008by366">8</span></td>
<td><span class="color008by366">-358</span></td>
<td><span class="color008by366">-35<span
class="doubleacute">6̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color3"><span
class="grave">3̀</span></span></span></td>
<td><span class="color363by366">363</span></td>
<td><span class="color363by366">-3</span></td>
<td><span class="color363by366">-<span
class="doubleacute">1̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color8"><span
class="grave">8̀</span></span></span></td>
</tr>
<tr>
<td><span class="color009">9</span></td>
<td><span class="color009">-357</span></td>
<td><span class="color009">-35<span
class="doubleacute">5̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color4"><span
class="grave">4̀</span></span></span></td>
<td><span class="color364by366">364</span></td>
<td><span class="color364by366">-2</span></td>
<td><span class="color364by366">-<span
class="doubleacute">0̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color356by366">1̅</span></span><span class="color9"><span
class="grave">9̀</span></span></span></td>
</tr>
<tr>
<td><span class="color010">10</span></td>
<td><span class="color010">-356</span></td>
<td><span class="color010">-35<span
class="doubleacute">4̋</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color006">3̅6̅</span></span><span class="color5"><span
class="grave">5̀</span></span></span></td>
<td><span class="color365by366">365</span></td>
<td><span class="color365by366">-1</span></td>
<td><span class="color365by366">-<span
class="acute">0́</span></span></td>
<td><span class="nowrap"><span class="overline"><span
class="color0">0̅</span></span><span class="color0"><span
class="grave">0̀</span></span></span></td>
</tr>
</tbody>
</table>

</div>

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> accents are first in the
[order of
operations](https://en.wikipedia.org/wiki/Order_of_operations#:~:text=a%20collection%20of%20conventions%20about%20which%20arithmetic%20operations%20to%20perform%20first%20in%20order%20to%20evaluate%20a%20given%20mathematical%20expression).
The absolute value of an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> is increased by an
acute accent (<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="acute">d́</span></a>) and decreased by a grave accent
(<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span
class="grave">d̀</span></a>), but the opposite is true for
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year"><span
class="overline">m̅i̅</span>d</a>. The main purpose of
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> accents is to change the
appearance of the final digit of an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> or
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span
class="overline">m̅i̅</span>d</a> so that it can be used just like the
last digit of a <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> for
work-or-rest-day classification.

The Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
rule for categorization of work and rest days can be summarized as <a
href="https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise"
class="nounder">[</a><a href="#dop" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of pentaday">doP</a> ∈
{<span class="color2">1</span>,<span class="color4">2</span>,<span class="color6">3</span>}<a
href="https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise"
class="nounder">]</a>, where ∈ means “is an element of” and
{<span class="color2">1</span>,<span class="color4">2</span>,<span class="color6">3</span>}
is Set <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
a
[set](https://en.wikipedia.org/wiki/Set_(mathematics)#:~:text=a%20set%20is-,a%20collection%20of%20different%20things,-%5B1%5D)
which contains all of the
<a href="#dop" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of pentaday">doP</a> that are Schedule
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
work days. The Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
rule applies to the last digit of the <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span class="overline">m̅i̅</span>d</span>
or <span class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span class="acute">d́</span></span>
in common years, of the <span class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year"><span class="overline">m̅i̅</span><span class="grave">d̀</span></span>
or <span class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">ni<span class="doubleacute">d̋</span></span>
in leap years, or of the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> in all years.

## Base32

Schedule <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
can be expressed in <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[duotrigesimal](https://en.wiktionary.org/wiki/duotrigesimal#:~:text=Based%20upon%20the%20number%20thirty%2Dtwo)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal">base32</span>) as
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
in
[decimal](https://en.wikipedia.org/wiki/Decimal#:~:text=a%20numeral%20system%20that%20uses%20ten%20as%20its%20radix%20%28base%29)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="decimal">base10</span>) as
<span class="color14by32">14</span>, or in <span class="tool"
data-bs-toggle="tooltip" data-bs-title="binary">base2</span> as
<span class="color14by32">01110</span>, where 0 is a rest day and 1 is a
work day. Any of the 32
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> <span class="tool"
data-bs-toggle="tooltip" data-bs-title="five-bit">5b</span> schedules
can be represented by a single letter of the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> base32 (<span class="tool"
data-bs-toggle="tooltip" data-bs-title="Dec base32">b32</span>)
alphabet. All 32 of the <span class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec base32">b32</span> letters are listed in
<a href="#tbl-b32" class="quarto-xref">Table 4</a> below alongside their
base10 (<span class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</span>) and base2 (<span class="tool"
data-bs-toggle="tooltip" data-bs-title="Dec base2">b2</span>)
equivalents.

<div class="d-block d-xl-none">

<table>
<colgroup>
<col style="width: 10%" />
<col style="width: 14%" />
<col style="width: 25%" />
<col style="width: 10%" />
<col style="width: 14%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr>
<td><span class="color0">A</span></td>
<td><span class="color0">0</span></td>
<td><span class="color0">00000</span></td>
<td><span class="color16by32">N</span></td>
<td><span class="color16by32">16</span></td>
<td><span class="color16by32">10000</span></td>
</tr>
<tr>
<td><span class="color01by32"><span class="acute">Á</span></span></td>
<td><span class="color01by32">1</span></td>
<td><span class="color01by32">00001</span></td>
<td><span class="color17by32">O</span></td>
<td><span class="color17by32">17</span></td>
<td><span class="color17by32">10001</span></td>
</tr>
<tr>
<td><span class="color02by32">B</span></td>
<td><span class="color02by32">2</span></td>
<td><span class="color02by32">00010</span></td>
<td><span class="color18by32"><span class="acute">Ó</span></span></td>
<td><span class="color18by32">18</span></td>
<td><span class="color18by32">10010</span></td>
</tr>
<tr>
<td><span class="color03by32">C</span></td>
<td><span class="color03by32">3</span></td>
<td><span class="color03by32">00011</span></td>
<td><span class="color19by32">P</span></td>
<td><span class="color19by32">19</span></td>
<td><span class="color19by32">10011</span></td>
</tr>
<tr>
<td><span class="color04by32">D</span></td>
<td><span class="color04by32">4</span></td>
<td><span class="color04by32">00100</span></td>
<td><span class="color20by32">Q</span></td>
<td><span class="color20by32">20</span></td>
<td><span class="color20by32">10100</span></td>
</tr>
<tr>
<td><span class="color05by32">E</span></td>
<td><span class="color05by32">5</span></td>
<td><span class="color05by32">00101</span></td>
<td><span class="color21by32">R</span></td>
<td><span class="color21by32">21</span></td>
<td><span class="color21by32">10101</span></td>
</tr>
<tr>
<td><span class="color06by32"><span class="acute">É</span></span></td>
<td><span class="color06by32">6</span></td>
<td><span class="color06by32">00110</span></td>
<td><span class="color22by32">S</span></td>
<td><span class="color22by32">22</span></td>
<td><span class="color22by32">10110</span></td>
</tr>
<tr>
<td><span class="color07by32">F</span></td>
<td><span class="color07by32">7</span></td>
<td><span class="color07by32">00111</span></td>
<td><span class="color23by32">T</span></td>
<td><span class="color23by32">23</span></td>
<td><span class="color23by32">10111</span></td>
</tr>
<tr>
<td><span class="color08by32">G</span></td>
<td><span class="color08by32">8</span></td>
<td><span class="color08by32">01000</span></td>
<td><span class="color24by32">U</span></td>
<td><span class="color24by32">24</span></td>
<td><span class="color24by32">11000</span></td>
</tr>
<tr>
<td><span class="color09by32">H</span></td>
<td><span class="color09by32">9</span></td>
<td><span class="color09by32">01001</span></td>
<td><span class="color25by32"><span class="acute">Ú</span></span></td>
<td><span class="color25by32">25</span></td>
<td><span class="color25by32">11001</span></td>
</tr>
<tr>
<td><span class="color10by32">I</span></td>
<td><span class="color10by32">10</span></td>
<td><span class="color10by32">01010</span></td>
<td><span class="color26by32">V</span></td>
<td><span class="color26by32">26</span></td>
<td><span class="color26by32">11010</span></td>
</tr>
<tr>
<td><span class="color11by32"><span class="acute">Í</span></span></td>
<td><span class="color11by32">11</span></td>
<td><span class="color11by32">01011</span></td>
<td><span class="color27by32">W</span></td>
<td><span class="color27by32">27</span></td>
<td><span class="color27by32">11011</span></td>
</tr>
<tr>
<td><span class="color12by32">J</span></td>
<td><span class="color12by32">12</span></td>
<td><span class="color12by32">01100</span></td>
<td><span class="color28by32">X</span></td>
<td><span class="color28by32">28</span></td>
<td><span class="color28by32">11100</span></td>
</tr>
<tr>
<td><span class="color13by32">K</span></td>
<td><span class="color13by32">13</span></td>
<td><span class="color13by32">01101</span></td>
<td><span class="color29by32">Y</span></td>
<td><span class="color29by32">29</span></td>
<td><span class="color29by32">11101</span></td>
</tr>
<tr>
<td><span class="color14by32">L</span></td>
<td><span class="color14by32">14</span></td>
<td><span class="color14by32">01110</span></td>
<td><span class="color30by32"><span class="acute">Ý</span></span></td>
<td><span class="color30by32">30</span></td>
<td><span class="color30by32">11110</span></td>
</tr>
<tr>
<td><span class="color15by32">M</span></td>
<td><span class="color15by32">15</span></td>
<td><span class="color15by32">01111</span></td>
<td><span class="color31by32">Z</span></td>
<td><span class="color31by32">31</span></td>
<td><span class="color31by32">11111</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-none d-xl-block">

<table>
<colgroup>
<col style="width: 5%" />
<col style="width: 7%" />
<col style="width: 12%" />
<col style="width: 5%" />
<col style="width: 7%" />
<col style="width: 12%" />
<col style="width: 5%" />
<col style="width: 7%" />
<col style="width: 12%" />
<col style="width: 5%" />
<col style="width: 7%" />
<col style="width: 12%" />
</colgroup>
<tbody>
<tr>
<td><span class="color0">A</span></td>
<td><span class="color0">0</span></td>
<td><span class="color0">00000</span></td>
<td><span class="color08by32">G</span></td>
<td><span class="color08by32">8</span></td>
<td><span class="color08by32">01000</span></td>
<td><span class="color16by32">N</span></td>
<td><span class="color16by32">16</span></td>
<td><span class="color16by32">10000</span></td>
<td><span class="color24by32">U</span></td>
<td><span class="color24by32">24</span></td>
<td><span class="color24by32">11000</span></td>
</tr>
<tr>
<td><span class="color01by32"><span class="acute">Á</span></span></td>
<td><span class="color01by32">1</span></td>
<td><span class="color01by32">00001</span></td>
<td><span class="color09by32">H</span></td>
<td><span class="color09by32">9</span></td>
<td><span class="color09by32">01001</span></td>
<td><span class="color17by32">O</span></td>
<td><span class="color17by32">17</span></td>
<td><span class="color17by32">10001</span></td>
<td><span class="color25by32"><span class="acute">Ú</span></span></td>
<td><span class="color25by32">25</span></td>
<td><span class="color25by32">11001</span></td>
</tr>
<tr>
<td><span class="color02by32">B</span></td>
<td><span class="color02by32">2</span></td>
<td><span class="color02by32">00010</span></td>
<td><span class="color10by32">I</span></td>
<td><span class="color10by32">10</span></td>
<td><span class="color10by32">01010</span></td>
<td><span class="color18by32"><span class="acute">Ó</span></span></td>
<td><span class="color18by32">18</span></td>
<td><span class="color18by32">10010</span></td>
<td><span class="color26by32">V</span></td>
<td><span class="color26by32">26</span></td>
<td><span class="color26by32">11010</span></td>
</tr>
<tr>
<td><span class="color03by32">C</span></td>
<td><span class="color03by32">3</span></td>
<td><span class="color03by32">00011</span></td>
<td><span class="color11by32"><span class="acute">Í</span></span></td>
<td><span class="color11by32">11</span></td>
<td><span class="color11by32">01011</span></td>
<td><span class="color19by32">P</span></td>
<td><span class="color19by32">19</span></td>
<td><span class="color19by32">10011</span></td>
<td><span class="color27by32">W</span></td>
<td><span class="color27by32">27</span></td>
<td><span class="color27by32">11011</span></td>
</tr>
<tr>
<td><span class="color04by32">D</span></td>
<td><span class="color04by32">4</span></td>
<td><span class="color04by32">00100</span></td>
<td><span class="color12by32">J</span></td>
<td><span class="color12by32">12</span></td>
<td><span class="color12by32">01100</span></td>
<td><span class="color20by32">Q</span></td>
<td><span class="color20by32">20</span></td>
<td><span class="color20by32">10100</span></td>
<td><span class="color28by32">X</span></td>
<td><span class="color28by32">28</span></td>
<td><span class="color28by32">11100</span></td>
</tr>
<tr>
<td><span class="color05by32">E</span></td>
<td><span class="color05by32">5</span></td>
<td><span class="color05by32">00101</span></td>
<td><span class="color13by32">K</span></td>
<td><span class="color13by32">13</span></td>
<td><span class="color13by32">01101</span></td>
<td><span class="color21by32">R</span></td>
<td><span class="color21by32">21</span></td>
<td><span class="color21by32">10101</span></td>
<td><span class="color29by32">Y</span></td>
<td><span class="color29by32">29</span></td>
<td><span class="color29by32">11101</span></td>
</tr>
<tr>
<td><span class="color06by32"><span class="acute">É</span></span></td>
<td><span class="color06by32">6</span></td>
<td><span class="color06by32">00110</span></td>
<td><span class="color14by32">L</span></td>
<td><span class="color14by32">14</span></td>
<td><span class="color14by32">01110</span></td>
<td><span class="color22by32">S</span></td>
<td><span class="color22by32">22</span></td>
<td><span class="color22by32">10110</span></td>
<td><span class="color30by32"><span class="acute">Ý</span></span></td>
<td><span class="color30by32">30</span></td>
<td><span class="color30by32">11110</span></td>
</tr>
<tr>
<td><span class="color07by32">F</span></td>
<td><span class="color07by32">7</span></td>
<td><span class="color07by32">00111</span></td>
<td><span class="color15by32">M</span></td>
<td><span class="color15by32">15</span></td>
<td><span class="color15by32">01111</span></td>
<td><span class="color23by32">T</span></td>
<td><span class="color23by32">23</span></td>
<td><span class="color23by32">10111</span></td>
<td><span class="color31by32">Z</span></td>
<td><span class="color31by32">31</span></td>
<td><span class="color31by32">11111</span></td>
</tr>
</tbody>
</table>

</div>

<a href="#tbl-b32" class="quarto-xref">Table 4</a> above shows that the
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="the Dec base32">b32</span> alphabet includes the 26
letters of the [English
alphabet](https://en.wikipedia.org/wiki/English_alphabet#:~:text=a%20Latin%2Dscript%20alphabet%20consisting%20of%2026%C2%A0letters)
and combines the 6
[vowels](https://en.wikipedia.org/wiki/Vowel#:~:text=a%20speech%20sound%20pronounced%20without%20any%20stricture%20in%20the%20vocal%20tract),
<span class="color0">A</span>, <span class="color05by32">E</span>,
<span class="color10by32">I</span>, <span class="color17by32">O</span>,
<span class="color24by32">U</span>, and
<span class="color29by32">Y</span>, with acute accents
( <span class="acuteexample">́</span>) to create 6 additional accented
letters, <span class="color01by32"><span class="acute">Á</span></span>,
<span class="color06by32"><span class="acute">É</span></span>,
<span class="color11by32"><span class="acute">Í</span></span>,
<span class="color18by32"><span class="acute">Ó</span></span>,
<span class="color25by32"><span class="acute">Ú</span></span>, and
<span class="color30by32"><span class="acute">Ý</span></span>, for a
total of 32 letters. The 6 new letters are included immediately after
their unaccented antecedents as per the order of the English alphabet.

<div class="column-margin">

<div id="fingerbinarysvg" class="hand">

<img src="../../asset/Hand_apaumy_couped_base32.svg" loading="lazy" />

</div>

<span class="handlabel">[Wikimedia](https://commons.wikimedia.org/wiki/File:Hand_apaumy_couped.svg)</span>

<div id="fingerbinarygif" class="hand">

<img src="../../asset/Finger_binary.gif" loading="lazy" />

</div>

<span class="handlabel">[Wikimedia](https://commons.wikimedia.org/wiki/File:Finger_binary.gif)</span>

</div>

# Federal holiday observance

If we need more work days than those provided by Schedule
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>,
we can switch to the Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> ten-bit (<span class="tool"
data-bs-toggle="tooltip" data-bs-title="ten-bit">10b</span>) schedule by
following Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
on even-numbered <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a> and Schedule
<span class="color15by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
on odd-numbered <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>. Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
provides 1 extra work day per
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> and 36 additional work days per
year without modifying the yearly transition shown in Diagrams
<a href="#fig-zerocomm" class="quarto-xref">2</a> and
<a href="#fig-zeroleap" class="quarto-xref">3</a> above.

In contrast to weekly schedules,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedules like
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
and <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
produce a consistent🎯number of work days every year. While Days
<span class="color364by365">364</span>,
<span class="color365by366">365</span>, and
<span class="color0">0</span> can be work or rest days in the Gregorian
calendar, these days are always rest days if we comply with Schedule
<span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
or <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>.
Therefore, Schedules <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
and <span class="color14by32 tool" data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
do not require any holidays to smooth the transition between years.

There are 11 United States (US) [Federal
holidays](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/).
US Federal holidays that fall on a Gregorian calendar rest day,
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color0 tool"
data-bs-toggle="tooltip" data-bs-title="Sunday">0</span> or
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color6by7 tool"
data-bs-toggle="tooltip" data-bs-title="Saturday">6</span>, are observed
on the nearest Gregorian calendar work day:
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color1by7 tool"
data-bs-toggle="tooltip" data-bs-title="Monday">1</span> or
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color5by7 tool"
data-bs-toggle="tooltip" data-bs-title="Friday">5</span>. Rather than
apply this rule to Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span>
and move holidays from
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">DoX</a> <span class="color0">0</span> to
<span class="color1">1</span>, <span class="color4">4</span> to
<span class="color3">3</span>, <span class="color5">5</span> to
<span class="color6">6</span>, or <span class="color9">9</span> to
<span class="color8">8</span>, we can switch between
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedules as needed.

Over the course of a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> quadricentennial, which
consists of 400 <a href="#y" class="tool" data-bs-toggle="tooltip"
data-bs-title="years">y</a>, 20871 weeks, or 146097
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, a five-day workweek provides an average of
260.8875 work days per year. If we round 260.8875 to 261 and then
subtract the 11 US Federal holidays, we get an annual total of 250 work
days, which is 1 <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentaday">⬠</a> less than the total work days provided
annually by Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>.

The yearly work day total of Schedule <span class="color14by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal L is decimal 14 or binary 01110">L</span><span class="color15by32 tool"
data-bs-toggle="tooltip"
data-bs-title="duotrigesimal M is decimal 15 or binary 01111">M</span>
would be 249 if Days <span class="color019">19</span>,
<span class="color111by365">111</span>,
<span class="color149by365">149</span>,
<span class="color206by365">206</span>,
<span class="color296by365">296</span>, and
<span class="color316by365">316</span> were reclassified as rest days.
Approximately, <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color019">19</span> is the
[northward
equinox](https://en.wikipedia.org/wiki/March_equinox#:~:text=the%20equinox%20on%20the%20Earth%20when%20the%20subsolar%20point%20appears%20to%20leave%20the%20Southern%20Hemisphere%20and%20cross%20the%20celestial%20equator%2C%20heading%20northward%20as%20seen%20from%20Earth),
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color111by365">111</span> is the
[northern
solstice](https://en.wikipedia.org/wiki/June_solstice#:~:text=the%20solstice%20on%20Earth%20that%20occurs%20annually%20between%2020%20and%2022%20June%20according%20to%20the%20Gregorian%20calendar),
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color149by365">149</span> is the
hottest <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> globally on average,
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color206by365">206</span> is the
[southward
equinox](https://en.wikipedia.org/wiki/September_equinox#:~:text=the%20moment%20when%20the%20Sun%20appears%20to%20cross%20the%20celestial%20equator%2C%20heading%20southward),
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color296by365">296</span> is the
[southern
solstice](https://en.wikipedia.org/wiki/December_solstice#:~:text=the%20solstice%20that%20occurs%20each%20December%20%E2%80%93%20typically%20on%2021%20December),
and <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color316by365">316</span> is the
coldest <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> globally on average.

The last US Federal holiday of the Gregorian calendar year is
[Christmas](https://en.wikipedia.org/wiki/Christmas#:~:text=annual%20festival%20commemorating%20the%20birth%20of%20Jesus%20Christ)🎄.
Although it occurs on <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color299by365">299</span>, which
is the last day of <span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundred days">Hect</span>
<span class="color200by365">2</span>
(<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color200by365">2</span>),
Christmas is likely to be celebrated on
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color300by365">300</span>, the
first day of <span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundred days">Hect</span>
<span class="color300by365">3</span>
(<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color300by365">3</span>),
by people who do not use
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> and live in a
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> time zone with a
negative offset. The
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> analog of the [holiday
season](https://en.wikipedia.org/wiki/Christmas_and_holiday_season#:~:text=an%20annual%20period%20generally%20spanning%20from%20November%20or%20December%20to%20early%20January%20incorporating%20Christmas%20Day%20and%20New%20Year%27s%20Day)
is <span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundred days">Hect</span>
<span class="color265by365">-1</span>
(<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>).

# Day of hect (doC)

[Astronomical
seasons](https://en.wikipedia.org/wiki/Season#Astronomical) vary in
duration. The length of a meteorological season is 2 months in the
[Hindu
calendar](https://en.wikipedia.org/wiki/Hindu_calendar#Solar_months_and_seasons:~:text=approximate%20correspondence%20to-,Hindu%20seasons,-%28%E1%B9%9Atu%29%20and),
3 months in the Gregorian calendar, 3 months, 9
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, or 90
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in the [French
Revolutionary](https://en.wikipedia.org/wiki/French_Republican_calendar#Design:~:text=There%20were%20twelve%20months%2C%20each%20divided%20into%20three%2010%2Dday%20weeks%20called%20d%C3%A9cades)
calendar, 4 months, 12
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, or 120
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in the
[Egyptian](https://en.wikipedia.org/wiki/Egyptian_calendar#:~:text=Each%20season%20was%20divided%20into%20four%20months%20of%2030%20days.%20These%20twelve%20months%20were%20initially%20numbered%20within%20each%20season%20but%20came%20to%20also%20be%20known%20by%20the%20names%20of%20their%20principal%20festivals.%20Each%20month%20was%20divided%20into%20three%2010%2Dday%20periods%20known%20as%20decans%20or%20decades)
calendar, 13 weeks or 91
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in the [World Season
Calendar](https://en.wikipedia.org/wiki/Isaac_Asimov#Calendar:~:text=divides%20the%20year%20into%20four%20seasons%20%28named%20A%E2%80%93D%29%20of%2013%20weeks%20%2891%20days%29%20each),
and 1 <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a>, 10
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, 20
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>, or 100
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in Decalendar.

As opposed to seasons in other calendars, the 4
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> seasons are chosen from 2
overlapping sets of 4 consecutive
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a>, called “positive
integer hect”
(<a href="#pibaekil" id="positiveintegerhectoday" class="tool"
data-bs-toggle="tooltip" data-bs-title="positive integer hect">piC</a>)
and “negative integer hect”
(<a href="#nibaekil" id="negativeintegerhectoday" class="tool"
data-bs-toggle="tooltip" data-bs-title="negative integer hect">niC</a>),
to match [daily global mean
temperature](https://pulse.climate.copernicus.eu) patterns. Every
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> is simultaneously a member of a
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>,
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>, “positive integer dek”
(<a href="#pix" id="positiveintegerxun" class="tool"
data-bs-toggle="tooltip" data-bs-title="positive integer dek">piX</a>),
and “negative integer dek”
(<a href="#nix" id="negativeintegerxun" class="tool"
data-bs-toggle="tooltip" data-bs-title="negative integer dek">niX</a>).

<div id="equationgroup04" class="equationgroup">

<span id="eq-pih">
$$\textsf{piC} = \left\lfloor\dfrac{\textsf{pid}}{100}\right\rfloor \qquad(12)$$
</span> <span id="eq-nih">
$$\textsf{niC} = \left\lfloor\dfrac{\textsf{nid}}{100}\right\rfloor \qquad(13)$$
</span> <span id="eq-pix">
$$\textsf{piX} = \left\lfloor\dfrac{\textsf{pid}}{10}\right\rfloor \qquad(14)$$
</span> <span id="eq-nix">
$$\textsf{niX} = \left\lfloor\dfrac{\textsf{nid}}{10}\right\rfloor \qquad(15)$$
</span>

</div>

Day <span class="color0">0</span> is in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color0">0</span>,
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color0">0</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color330by365"><span class="overline">4̅</span></span>,
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color360by365"><span class="overline">3̅7̅</span></span>.
Days <span class="color364by365">364</span> and
<span class="color365by366">365</span> are in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color300by365">3</span>,
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color360by365">36</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>,
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color355by365"><span class="overline">1̅</span></span>.
While <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color0">0</span>
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color0">0</span>
start at the “beginning of year”
(<a href="#boy" id="beginningofyear" class="tool"
data-bs-toggle="tooltip" data-bs-title="beginning of year">boy</a>),
both <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color300by365">3</span>
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color360by365">36</span>
extend beyond the <a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>. In contrast,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color330by365"><span class="overline">4̅</span></span>
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color360by365"><span class="overline">3̅7̅</span></span>
begin before the <a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a> but
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>
and <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color355by365"><span class="overline">1̅</span></span>
do not continue past the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>. In
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, each group of days has the
same Decolor as its earliest
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>, regardless of its length.

For example, <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color200by365">2</span>,
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a><span class="color200by365">20</span>,
and <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color200by365">200</span> all have
the same Decolor even though their lengths vary by [powers of
ten](https://en.wikipedia.org/wiki/Power_of_10#:~:text=any%20of%20the%20integer%20powers%20of%20the%20number%20ten).
Day <span class="color365by366">365</span> does not affect
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a> and
<a href="#pix" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer dek">piX</a> Decolors but shifts
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> and
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> Decolors by 1 day. If the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> is unknown,
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> and
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> have common year Decolors.
Depending on the year,
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> Decolors can differ by 1 to 6
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>. If the year is unknown,
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> are Decolorless.

The [line](https://observablehq.com/plot/marks/line) chart below labels
the 4 <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> seasons,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color0">0</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color100">1</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color200by365">2</span>,
and <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>,
with their respective colors: <span class="color0">red</span>,
<span class="color100">chartreuse</span>,
<span class="color200by365">blue</span>, and
<span class="color265by365">violet</span>. The
<span class="color200by365">blue</span> area denoting
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color200by365">2</span>
is truncated to hide its overlap with the
<span class="color265by365">violet</span> area signifying
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>.
Coincidentally, the
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color200by365">2</span>
and <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>
overlap begins 1 or 2 days before the soonest possible date of
[Thanksgiving](https://en.wikipedia.org/wiki/Thanksgiving#:~:text=Thanksgiving%20is-,a%20national%20holiday,-celebrated%20on%20various)🦃and
ends with
[Christmas](https://en.wikipedia.org/wiki/Christmas#:~:text=annual%20festival%20commemorating%20the%20birth%20of%20Jesus%20Christ).

``` {ojs}
//| echo: false
//| class: decseason
//| label: decseasonplot
{
  // Common properties on the axes and annotations
  const axisCommon = {
    tickSize: 10,
    fontSize: 18,
    fill: "#333"
  };
  const gridY = {
    // We'll also use these properties for the ticks' vector lines on the y-axis
    stroke: "#c0c0c0",
    strokeOpacity: 0.7,
    strokeDasharray: "2,2"
  };
  const annotCommon = { fontSize: 16, fontWeight: 700, pointerEvents: "none" };
  const hideAnnotCommon = {
    ...annotCommon,
    px: "dayOfYear",
    py: "temp",
    fill: "#aaa",
    stroke: "#aaa",
    strokeWidth: 5,
    maxRadius: 5
  };

  // Highlight line marks on hover
  const pointerInactive = renderFilter(true);
  const pointerContext = renderFilter(false);
  const pointerFocus = renderFilter(false);

  const plot = Plot.plot({
    // Dimensions
    width: 640,
    marginTop: 0,
    marginRight: 10,
    marginBottom: 45,
    marginLeft: 45,
    // Scales
    y: {
      domain: [11, 17.5]
    },
    color: {
      scheme: "Turbo",
      legend: true,
      tickFormat: "d"
    },
    // Other top-level options
    axis: null,
    label: null,
    style: {
      background: "#fff",
      overflow: "visible",
    },
    // Marks
    marks: [
      Plot.ruleX([100, 200, 264], {stroke: ["#cdff00", "#00bdff", "#4800ff"], strokeWidth: 4, strokeDasharray: "2 2",}),
      Plot.ruleX([100, 200, 264], {stroke: (d, i) => i === 2 ? "#ddd" : "#555", strokeWidth: 4, strokeDasharray: "2 2", strokeDashoffset: 2}),
      Plot.areaY(d3.range(366), {x: d => d, y1: 11, y2: 17.5, fill: d => d < 265 ? piecewiseColor(Math.floor(d / 100) / 4) : "#4800ff", fillOpacity: 0.4}),
      // X-axis
      // The textAnchor option is not a channel so we'll use two axisX marks
      Plot.axisX({
        ...axisCommon,
        // Days of year that correspond to
        // ['Jan 1', 'Apr 1', 'Jul 1', 'Oct 1']
        // and ['Jan 1', 'Mar 1', 'May 1', 'Jul 1', 'Sep 1', 'Nov 1']
        ticks: [0, 50, 100, 150, 200, 250, 300, 350],
        stroke: "#333",
        label: "Day of year",
        labelAnchor: "center",
        labelOffset: 42,
      }),
      // Y-axis
      // Y-axis gridlines
      Plot.gridY({
        ...gridY,
        ticks: d3.range(12, 18)
      }),
      // Again, two axisY marks because neither textAnchor nor dx are channels
      Plot.axisY({
        ...axisCommon,
        ...gridY,
        ticks: d3.range(12, 18),
        tickFormat: "d",
        strokeDashoffset: 1,
        label: "Daily global mean temperatures",
        labelAnchor: "center",
        labelOffset: 40,
        tickPadding: 1,
        dx: 8,
      }),
      // Line marks
      Plot.line(
        temps,
        pointerInactive({
          x: "dayOfYear",
          y: "temp",
          stroke: "year",
          strokeWidth: 4,
          strokeOpacity: 0.8,
        })
      ),
      Plot.line(
        temps,
        pointerContext({
          x: "dayOfYear",
          y: "temp",
          z: "year",
          stroke: "#808080",
          strokeWidth: 4,
          strokeOpacity: 0.3,
        })
      ),
      Plot.line(
        temps,
        pointerFocus({
          x: "dayOfYear",
          y: "temp",
          stroke: "year",
          strokeWidth: 6,
        })
      ),
      Plot.line(fitted, {
        x: "day",
        y: "temperature",
        z: "segment"
      }),
      // On hover marks
      // Trick to hide x-axis when hovering
      Plot.ruleY(
        temps,
        Plot.pointer({
          px: "dayOfYear",
          py: "temp",
          x1: 0,
          x2: 366,
          y: 10.73,
          className: "hideXaxisRule",
          stroke: "#fff",
          strokeWidth: 30,
          inset: -20,
          maxRadius: 5
        })
      ),
      // Rule mark
      Plot.ruleX(
        temps,
        Plot.pointer({
          x: "dayOfYear",
          py: "temp",
          className: "point2datapointRule",
          stroke: "#333",
          insetTop: 5,
          insetBottom: -5,
          maxRadius: 5
        })
      ),
      // Dot mark
      Plot.dot(
        temps,
        Plot.pointer({
          x: "dayOfYear",
          y: "temp",
          fill: "year",
          stroke: "#aaa",
          r: 4,
          maxRadius: 5
        })
      ),
      // Text on datapoint (tooltip)
      Plot.text(
        temps,
        Plot.pointer({
          x: "dayOfYear",
          y: "temp",
          fill: "currentColor",
          text: (d) => `${d.year}\n${d3.format(".1f")(d.temp)}`,
          fontSize: 16,
          lineHeight: 1.1,
          stroke: "#aaa",
          className: "hoverYaxisValue",
          strokeWidth: 5,
          dy: -30,
          maxRadius: 5
        })
      ),
      // Hovered day on x-axis
      Plot.text(
        temps,
        Plot.pointer({
          ...axisCommon,
          x: "dayOfYear",
          py: "temp",
          text: (d) => "Day " + d.dayOfYear + " = " + d3.utcFormat("%b %-d")(new Date(d.date)),
          frameAnchor: "bottom",
          className: "hoverXaxisValue",
          dy: 22,
          maxRadius: 5
        })
      )
    ]
  });
  plot.addEventListener("input", () => {
    if (plot.value === null) {
      pointerInactive.update(true);
      pointerContext.update(false);
      pointerFocus.update(false);
    } else {
      const year = plot.value.year;
      pointerInactive.update(false);
      pointerContext.update((d) => d.year !== year);
      pointerFocus.update((d) => d.year === year);
    }
  });
  return plot;
}
```

The [line
chart](https://en.wikipedia.org/wiki/Line_chart#:~:text=a%20type%20of%20chart%20that%20displays%20information%20as%20a%20series%20of%20data%20points%20called%20%27markers%27%20connected%20by%20straight%20line%20segments)
shows
[ERA5](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=overview#:~:text=the%20fifth%20generation%20ECMWF%20reanalysis%20for%20the%20global%20climate%20and%20weather%20for%20the%20past%208%20decades)
[daily global mean temperatures](https://pulse.climate.copernicus.eu)
for every <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>. If we think of the method for
assigning <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> to
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> seasons in
<a href="#eq-season" class="quarto-xref">Equation 16</a> as a
[classification](https://en.wikipedia.org/wiki/Classification#:~:text=the%20activity%20of%20assigning%20objects%20to%20some%20pre%2Dexisting%20classes%20or%20categories)
[model](https://en.wikipedia.org/wiki/Statistical_model#:~:text=a%20mathematical%20model%20that%20embodies%20a%20set%20of%20statistical%20assumptions%20concerning%20the%20generation%20of%20sample%20data),
its “[goodness of
fit](https://en.wikipedia.org/wiki/Goodness_of_fit#:~:text=a%20statistical%20model%20describes%20how%20well%20it%20fits%20a%20set%20of%20observations)”
is supported by the fact that the hottest
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> on average,
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color149by365">149</span>, is near
the middle of <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a><span class="color100">1</span>
and the coldest <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> on average,
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color316by365">316</span>, is
close to the center of
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>:
<span class="color316by365">316</span> − 365 =
<span class="color316by365">-49</span>.

<div id="equationgroup05" class="equationgroup">

<span id="eq-season">
$$\text{season} = \left\lfloor\dfrac{\text{pid} - \text{eoy} \* \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{nid} \ge -100\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}}{100}\right\rfloor \qquad(16)$$
</span>

</div>

# Segmented regression model

# Segmented regression model

# Segmented regression model

In the line chart, background Decolors indicate season, line Decolors
denote the year in which the data was collected, and the thin line that
is Decolorless shows the predictions of a [segmented linear
regression](https://en.wikipedia.org/wiki/Segmented_regression#:~:text=a%20method%20in%20regression%20analysis%20in%20which%20the%20independent%20variable%20is%20partitioned%20into%20intervals%20and%20a%20separate%20line%20segment%20is%20fit%20to%20each%20interval)
model with 5
[breakpoints](https://en.wikipedia.org/wiki/Segmented_regression#:~:text=The%20boundaries%20between%20the%20segments)
fit to the data. The model
[explained](https://en.wikipedia.org/wiki/Coefficient_of_determination#Adjusted_R2:~:text=an%20attempt%20to%20account%20for%20the%20phenomenon%20of%20the%20R2%20automatically%20increasing%20when%20extra%20explanatory%20variables%20are%20added%20to%20the%20model)
almost 92% of the variation in the data and was off by less than 0.35
degrees Celsius
(<a href="#degc" id="degreecelsius" class="tool" data-bs-toggle="tooltip"
data-bs-title="degrees Celsius">°C</a>) [on
average](https://en.wikipedia.org/wiki/Mean_absolute_error#:~:text=a%20measure%20of%20errors%20between%20paired%20observations%20expressing%20the%20same%20phenomenon).

If the model predicted temperature using the year and
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>, instead of just the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>, the variation explained by the
model would increase to almost 98% and the mean absolute error would
drop to less than 0.18
<a href="#degc" class="tool" data-bs-toggle="tooltip"
data-bs-title="degrees Celsius">°C</a>, but the goal of the model is to
demonstrate that <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> seasons can satisfactorily
capture daily global mean temperature patterns regardless of the year.

The leftmost plot below shows that the model trained only on
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> and temperatures
[overpredicts](https://en.wiktionary.org/wiki/overpredict#:~:text=predict%20to%20be%20higher%20than%20the%20actual%20value)
in earlier years and
[underpredicts](https://en.wiktionary.org/wiki/underpredict#English:~:text=predict%20to%20be%20smaller%20than%20is%20the%20case)
in later years. Nevertheless, the rightmost plot below, which is a
common [regression
diagnostic](https://en.wikipedia.org/wiki/Regression_diagnostic#:~:text=a%20set%20of%20procedures%20available%20for%20regression%20analysis%20that%20seek%20to%20assess%20the%20validity%20of%20a%20model%20in%20any%20of%20a%20number%20of%20different%20ways)
that plots the [difference between actual values and
predictions](https://en.wikipedia.org/wiki/Errors_and_residuals#:~:text=the%20difference%20between%20the%20observed%20value%20and%20the%20estimated%20value%20of%20the%20quantity%20of%20interest)
against predictions, indicates that this model fits the data quite well
overall.

<div id="residualsversusfitted" class="baserplot">

<div class="quarto-embed-nb-cell"
data-notebook="/Users/martinlaptev/maptv/maptv.github.io/dec/date/segment-r.ipynb"
data-notebook-title="Temperature versus day of year"
data-notebook-cellId="cell-segme">

<img src="index_files/figure-commonmark/segment-r-segme-output-1.png"
id="segme-1" loading="lazy" width="720" height="360" />

<img src="index_files/figure-commonmark/segment-r-segme-output-2.png"
id="segme-2" loading="lazy" width="720" height="360" />

</div>

</div>

In general, the hottest days are in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color100">1</span>,
the coldest days are in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>,
temperatures increase with time in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color0">0</span>,
and temperatures decrease with time in
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color200by365">2</span>.
Therefore, we can refer to
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color0">0</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color100">1</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color200by365">2</span>,
and <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>
as the rise📈,
[crest](https://en.wikipedia.org/wiki/Crest_and_trough#:~:text=is%20the%20highest%20point%20of%20the%20wave)🔥,
fall📉, and
[trough](https://en.wikipedia.org/wiki/Crest_and_trough#:~:text=lowest%20point%20of%20the%20wave)❄️,
respectively, of global mean temperatures.
<a href="#tbl-hoy" class="quarto-xref">Table 5</a> below shows the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> season names in the
[Northern](https://en.wikipedia.org/wiki/Northern_Hemisphere#:~:text=half%20of%20Earth%20that%20is%20north%20of%20the%20equator)
and
[Southern](https://en.wikipedia.org/wiki/Southern_Hemisphere#:~:text=Earth%20that%20is-,south%20of%20the%20equator,-.%20It%20contains%20all)
[Hemispheres](https://en.wikipedia.org/wiki/Hemispheres_of_Earth#:~:text=any%20division%20of%20the%20globe%20into%20two%20equal%20halves).

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 19%" />
<col style="width: 19%" />
<col style="width: 19%" />
<col style="width: 19%" />
</colgroup>
<thead>
<tr>
<th>Hemisphere</th>
<th><a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span
class="color0">0</span></th>
<th><a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span
class="color100">1</span></th>
<th><a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span
class="color200by365">2</span></th>
<th><a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span
class="color265by365"><span class="overline">1̅</span></span></th>
</tr>
</thead>
<tbody>
<tr>
<td>Northern</td>
<td>Spring</td>
<td>Summer</td>
<td>Autumn</td>
<td>Winter</td>
</tr>
<tr>
<td>Southern</td>
<td>Autumn</td>
<td>Winter</td>
<td>Spring</td>
<td>Summer</td>
</tr>
</tbody>
</table>

When we keep the remainder after dividing a
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> by 100, we obtain a “day of hect”
(<a href="#dobaekil" id="dayofhectoday" class="tool"
data-bs-toggle="tooltip" data-bs-title="day of hect">doC</a>), which is
the percent of an
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a> that has elapsed. If the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> is a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>, the
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a> is a
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>: ${decDotyColor()}
<span class="hyphen">−⌊</span> 100 = ${decDohPidColor()}, but if it is
an <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>, the
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a> is an
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>:
<span class="overline">${TminusColor()}</span>
<span class="hyphen">−⌊</span> 100 = ${decDohNidMidColor()}. The [radix
complement](https://en.wikipedia.org/wiki/Method_of_complements#:~:text=The%20radix%20complement%20of,is%20defined%20as)
of the <a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a>
(100−<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a>) is the percent of the
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>, 100 − ${decDohPidColor()}
= ${decDohPidMidColor()}, or the
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>, 100 −
${decDohNidMidColor()} = ${decDohNidColor()}, that is left.

<div id="equationgroup06" class="equationgroup">

<span id="eq-doh">
$$\text{doC} = \text{doy} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 100 \qquad(17)$$
</span>

</div>

Similarly, a <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> is the number of days in an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> that have passed and the radix
complement of a <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a>
(10−<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a>) is the number of days in the
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> that remain. The
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> in a year+day
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date is [zero
padded](https://en.wikipedia.org/wiki/Padding_(cryptography)#Zero_padding:~:text=be%20padded%20are-,padded%20with%20zero,-.%20The%20zero%20padding)
to three digits. If the three-digit
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> is a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>:
${decDotyPadColor()}, its first digit is a
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>: ${decPih}, its last two
digits are a <a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a>: ${decDohPidColor()}, its first two
digits are a <a href="#pix" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer dek">piX</a>: ${decDekColor}, and its
final digit is a <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a>: ${decDotdColor}.

Whereas a <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> gives us
information on the current
<a href="#pix" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer dek">piX</a> and
<a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>, an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> tells us about the
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> and
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> that either are coming up
next or began today. The three-digit
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> in a year+day
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date,
<span class="overline">${TminusColor()}</span>, presents an
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> with its first digit:
<span class="overline">${decNihPlus1Color()}</span>, the days until that
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> with its last two digits:
<span class="overline">${decDohNidPadColor()}</span>, an
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> with its first two digits:
<span class="overline">${decNixPlus1Color()}</span>, and the days until
that <a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> with its final digit:
<span class="overline">${decDoxNidColor}</span>.

An <a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a>,
<span class="overline">${decNihAbsColor()}</span>${decDohNidMidPadColor()},
shows the <a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> with its first digit:
<span class="overline">${decNihAbsColor()}</span>, a
<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a> with its final two digits:
${decDohNidMidPadColor()}, an
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> “mixed integer dek”
(<a href="#mix" id="mixedintegerxun" class="tool"
data-bs-toggle="tooltip" data-bs-title="mixed integer dek">miX</a>) with
its first two digits:
<span class="overline">${decNihAbsColor()}</span>${decDohNidMidFirstColor()},
and a <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> with its last digit:
${decDoxNidMidColor()}. During
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="color265by365"><span class="overline">1̅</span></span>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> suggests using
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a> in lieu of
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> for personal
timekeeping because
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year">mid</a> take into account the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> and thus avoid any uncertainty
regarding when the year will end.

Conversion of an
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>
<a href="#mix" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer dek">miX</a> to an
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a> only requires simple
arithmetic:
<span class="overline">${decNihAbsColor()}</span>${decDohNidMidFirstColor()}
= -${decNihAbsColor()}<span class="color0">0</span> +
${decDohNidMidFirstColor()} =
<span class="overline">${decNixAbsColor()}</span>. If we then append a
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a>, we get an
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a> like those in
<a href="#tbl-vincommon" class="quarto-xref">Table 2</a>:
<span class="overline">${decNixAbsColor()}</span>${decDoxNidMidColor()}.
During a leap year, we should put a grave accent above the
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> in
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a> and
<a href="#nix" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer dek">niX</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer days of year">mid</a> as in
<a href="#tbl-vinculeap" class="quarto-xref">Table 3</a> to facilitate
classification of work and rest days according to
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> schedules:
<span class="overline">${decNihGraveColor}</span>${decDohGraveFirstColor}<span class="grave">${decDoxGraveColor()}</span>
=
<span class="overline">${decNixGraveColor}</span><span class="grave">${decDoxGraveColor()}</span>
=
<span class="overline">${decNihAbsColor()}</span>${decDohNidMidPadColor()}
=
<span class="overline">${decNixAbsColor()}</span>${decDoxNidMidColor()}.

We can see that <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a>${decPihColor} is
${decDohPidColor()}% done from the current
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>: ${decDotyColor()},
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a>${decPihPlus1Color()}
will begin after the remaining ${decDohPidMidColor()}% of
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a>${decPih} expires from
the current <a href="#pibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer hect">piC</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a>:
${decPihPlus1Color()}<span class="overline">${decDohPidMidPadColor}</span>,
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="overline">${decNihPlus1Color()}</span>
will start once the residual ${decDohNidColor()}% of
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="overline">${decNihAbsColor()}</span>
elapses from the current
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>:
<span class="overline">${TminusColor()}</span>, and
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a><span class="overline">${decNihAbsColor()}</span>
is ${decDohNidMidPadColor()}% finished from the current
<a href="#nibaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer hect">niC</a>
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a>:
<span class="overline">${decNihAbsColor()}</span>${decDohNidMidPadColor()}.
The last digit of the
<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a> is the
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> and the final digit of the
100−<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a> is (10 −
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a>)
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
10.

<div id="equationgroup07" class="equationgroup">

<span id="eq-doh2dox">
$$\text{doX} = \text{doC} \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 10 \qquad(18)$$
</span>

</div>

Any kind of <a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> can be split into either an
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of ten days">X</a> and
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> or an
<a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="group of one hundred days">C</a> and
<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hect">doC</a>, but the vinculum in a
<a href="#mid" class="tool" data-bs-toggle="tooltip"
data-bs-title="mixed integer day of year">mid</a> can be used to
emphasize one of these two options. If we want to categorize work and
rest days based on <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> as in the Gregorian calendar
instead of <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> as in Decalendar, we can translate
the “day of
[era](https://en.wikipedia.org/wiki/Calendar_era#:~:text=the%20period%20of%20time%20elapsed%20since%20one%20epoch%20of%20a%20calendar)”
(<a href="#doe" id="dayofera" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a>) equivalent of a year+day
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date into a
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>.

# Day of era (doe)

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> refers to midnight on
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> as the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>. At the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>, the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> [rolls
over](https://en.wikipedia.org/wiki/Rollover#:~:text=the%20act%20of%20a%20counter%20restarting%20its%20count%20sequence)
from <span class="color364by365">364</span> or
<span class="color365by366">365</span> to <span class="color0">0</span>.
If the <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> did not reset to
<span class="color0">-365</span> or <span class="color0">-366</span> at
the <a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>, it would continue from
<span class="color364by365">-1</span> to <span class="color0">0</span>
and thus become a <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>. Therefore, the
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> is like an
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> that became a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> at the “beginning
of era”
(<a href="#boe" id="beginningofera" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of era">boe</a>) and never restarted before or
after the <a href="#boe" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of era">boe</a>, which is midnight on
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> of Year
<span class="color0">0</span> (y<span class="color0">0</span>).

Each of the ten <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time zones has its own
<a href="#boe" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of era">boe</a>,
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a>,
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>, and
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a>. The
<a href="#boe" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of era">boe</a> of the Zone
<span class="color0">0</span>
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> time zone is called the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
[epoch](https://en.wikipedia.org/wiki/Epoch#:~:text=an%20instant%20in%20time%20chosen%20as%20the%20origin%20of%20a%20particular%20calendar%20era).
We can convert [Julian day
numbers](https://en.wikipedia.org/wiki/Julian_day#:~:text=a%20continuous%20count%20of%20days%20from%20the%20beginning%20of%20the%20Julian%20period)
(<a href="#jdn" id="Juliandaynumber" class="tool"
data-bs-toggle="tooltip" data-bs-title="Julian day numbers">JDN</a>) to
Zone <span class="color0">0</span>
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> by subtracting the number of full
days in between the start of the [Julian
period](https://en.wikipedia.org/wiki/Julian_day#Terminology:~:text=a%20chronological%20interval%20of%207980%C2%A0years)
and the <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> epoch, which is 1721120 if
the Zone <span class="color0">0</span> time is later than noon and
1721119 otherwise.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> uses
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> for [calendrical
calculations](https://en.wikipedia.org/wiki/Calendrical_calculation#:~:text=a%20calculation%20concerning%20calendar%20dates),
such as finding the
[POSIX](https://en.wikipedia.org/wiki/POSIX#:~:text=a%20family%20of%20standards%20specified%20by%20the%20IEEE%20Computer%20Society%20for%20maintaining%20compatibility%20between%20operating%20systems)
[zero-based <span class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</span>](https://pubs.opengroup.org/onlinepubs/007904875/utilities/date.html#:~:text=weekday%20as%20a%20decimal%20number%20%5B0%2C6%5D%20(0%3Dsunday))
of a date. This year, the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> of Christmas is ${xmasDotwColor()}
according to <a href="#eq-dow" class="quarto-xref">Equation 19</a>:
(${xmasDote} + ${3 - nOffInput})
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
7 = ${xmasDotwColor()}. Unlike
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a>,
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> can be found without much effort.
The <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of dek">doX</a> is the last digit of the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> or equivalently the
remainder after dividing the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> by 10 as per
<a href="#eq-dox" class="quarto-xref">Equation 8</a>:
<span class="color299by365">299</span>
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
10 = <span class="color9">9</span>.

<div id="equationgroup08" class="equationgroup">

<span id="eq-dow">
$$\text{doW} = (\text{doe} + 3 - \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{UTC offset} \< 0\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}) \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 7 \qquad(19)$$
</span>

</div>

<a href="#eq-dow" class="quarto-xref">Equation 19</a> is adapted from
[Howard Hinnant](https://howardhinnant.github.io)’s
[`weekday_from_days`](https://howardhinnant.github.io/date_algorithms.html#weekday_from_days)
algorithm (2021+185). The
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> epoch
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is <span class="color3by7">3</span>
= (0 + 3)
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
7. The [UNIX
epoch](https://en.wikipedia.org/wiki/Unix_time#:~:text=00%3A00%3A00%20UTC%20on%201%C2%A0January%201970)
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is <span class="color4by7">4</span>
= (719468 + 3)
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
7. Depending on how
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
is
[defined](https://en.wikipedia.org/wiki/Modulo#Variants_of_the_definition),
a negative <a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> could yield a negative
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. We can add 7 to a negative
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> in the bottom row of
<a href="#tbl-dow" class="quarto-xref">Table 6</a> to obtain the
positive <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> above it.

<table>
<colgroup>
<col style="width: 8%" />
<col style="width: 11%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 13%" />
<col style="width: 12%" />
</colgroup>
<thead>
<tr>
<th></th>
<th>Sun</th>
<th>Mon</th>
<th>Tue</th>
<th>Wed</th>
<th>Thu</th>
<th>Fri</th>
<th>Sat</th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="mono">+</span></td>
<td><span class="color0">0</span></td>
<td><span class="color1by7">1</span></td>
<td><span class="color2by7">2</span></td>
<td><span class="color3by7">3</span></td>
<td><span class="color4by7">4</span></td>
<td><span class="color5by7">5</span></td>
<td><span class="color6by7">6</span></td>
</tr>
<tr>
<td>−</td>
<td><span class="color0">7</span></td>
<td><span class="color1by7">6</span></td>
<td><span class="color2by7">5</span></td>
<td><span class="color3by7">4</span></td>
<td><span class="color4by7">3</span></td>
<td><span class="color5by7">2</span></td>
<td><span class="color6by7">1</span></td>
</tr>
</tbody>
</table>

Christmas is an anchored⚓️holiday because it occurs on the same
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> every year. In
contrast, floating🛟holidays like Thanksgiving are always planned for
the same <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> and therefore can fall on various
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a>. We can use
<a href="#eq-dowdif" class="quarto-xref">Equation 20</a>, which is
derived from [Howard Hinnant](https://howardhinnant.github.io)’s
[`weekday_difference`](https://howardhinnant.github.io/date_algorithms.html#weekday_difference)
algorithm (2021+185), to find the floating holiday date in a given year.

<div id="equationgroup09" class="equationgroup">

<span id="eq-dowdif">
$$\text{doW}\_\Delta = (\text{doW}\_\text{M} - \text{doW}\_\text{S} + 7) \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 7 \qquad(20)$$
</span>

</div>

In <a href="#eq-dowdif" class="quarto-xref">Equation 20</a>,
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a><sub>M</sub> is the
[minuend](https://en.wiktionary.org/wiki/minuend#:~:text=A%20number%20or%20quantity%20from%20which%20another%20is%20to%20be%20subtracted),
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a><sub>S</sub> is the
[subtrahend](https://en.wikipedia.org/wiki/Subtraction#:~:text=number%20being%20subtracted),
and <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a><sub>Δ</sub> is the
[difference](https://en.wikipedia.org/wiki/Subtraction#Notation_and_terminology:~:text=The%20result%20is%20the%20difference)
between them that ranges from <span class="color0">0</span> to
<span class="color6by7">6</span>. To obtain the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> of the first
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color4by7 tool"
data-bs-toggle="tooltip" data-bs-title="Thursday">4</span> after
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color266by365">266</span>, which
is Thanksgiving in the United States🇺🇸and Brazil🇧🇷, we plug
<span class="color4by7">4</span> as
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a><sub>M</sub> and the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> of
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color267by365">267</span> as
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a><sub>S</sub> into
<a href="#eq-dowdif" class="quarto-xref">Equation 20</a>,
${day266dotwDiffColor()} = (<span class="color4by7">4</span> −
${day266dotwColor} + 7)
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
7, and then add 267: ${day266dotwDiffPlus267Color} =
${day266dotwDiffColor()} + <span class="color267by365">267</span>.

<div>

> **Bad Pun Alert**
>
> [**Deck**aday the
> halls](https://en.wikipedia.org/wiki/Deck_the_Halls#:~:text=a%20traditional%20Christmas%20carol.)
> with <span class="tool" data-bs-toggle="tooltip"
> data-bs-title="days of week">**doW<sub>S</sub>**</span> of holly! Fa +
> la × 8! ’Tis the **<span class="tool" data-bs-toggle="tooltip"
> data-bs-title="hundred days">hect</span>** to be jolly! Aren’t you
> thankful that I couldn’t *thank* of a Thanksgiving pun?

</div>

When the current <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> is the minuend and
<span class="color299by365">299</span> is the subtrahend, the difference
is the number of days *until*
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color299by365">299</span> if it is
negative or the days *since*
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color299by365">299</span> if it is
positive. The current difference tells us that ${xmasDiffColor()}
${xmasDiffDays} ${xmasDiffSince}
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color299by365">299</span> of this
year:
${decYearColor()}+<span class="color299by365">299</span><span class="mono">${xmasDiffSign}</span>${xmasDiffColor()}.
We can then subtract the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> to find the number of days until
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color299by365">299</span> of next
year:
${nextYearColor()}+<span class="color299by365">299</span>−${xmasNextColor}.

# Year of era (yoe)

To obtain a <a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> that we can plug into
<a href="#eq-dow" class="quarto-xref">Equation 19</a>, we can use the
two components of a <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year+day date, namely a
“year of era”
(<a href="#yoe" id="yearofera" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>) and a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>, to solve Equations
<a href="#eq-yoe2qoe" class="quarto-xref">21</a>,
<a href="#eq-yoe2yoq" class="quarto-xref">22</a>,
<a href="#eq-date2doq" class="quarto-xref">23</a>, and
<a href="#eq-doe" class="quarto-xref">24</a>, which are based on [Howard
Hinnant](https://howardhinnant.github.io)’s <a
href="https://howardhinnant.github.io/date_algorithms.html#days_from_civil"
class="mono under"><code>days_from_civil</code></a> algorithm that he
describes in his manuscript entitled
[<span class="mono under">`chrono`</span>-Compatible Low-Level Date
Algorithms](https://howardhinnant.github.io/date_algorithms.html)
(2021+185).

<div id="equationgroup10" class="equationgroup">

<span id="eq-yoe2qoe">
$$\text{Qoe} = \biggl \lfloor \frac{\text{yoe}-399\times\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{yoe} \geq 0\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}}{400} \biggr \rfloor \qquad(21)$$
</span>

<span id="eq-yoe2yoq">
yoQ = yoe − Qoe × 400   (22)
</span>

<span id="eq-date2doq">
$$\text{doQ} = \text{yoQ} \times 365 + \left\lfloor\frac{\text{yoQ}}{4}\right\rfloor - \left\lfloor\frac{\text{yoQ}}{100}\right\rfloor + \text{pid} \qquad(23)$$
</span>

<span id="eq-doe">
doe = Qoe × 146097 + doQ   (24)
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
function doe(year = 1969, pid = 306)
    qoe = fld(year, 400)
    yoe = year - qoe * 400
    return qoe * 146097 +
           yoe * 365 +
           fld(yoe, 4) -
           fld(yoe, 100) +
           pid
end
```

    doe (generic function with 3 methods)

``` julia
doe()
```

    719468

### Observable JavaScript

``` {ojs}
function doe(year = 1969, pid = 306) {
  const qoe = Math.floor(year / 400),
        yoe = year - qoe * 400;
  return qoe * 146097 +
    yoe * 365 +
    Math.floor(yoe / 4) -
    Math.floor(yoe / 100) +
    pid
}
doe()
```

### Python

``` python
def doe(year=1969, pid=306):
    qoe = year // 400
    yoe = year - qoe * 400
    return (
        qoe * 146097
        + yoe * 365
        + yoe // 4
        - yoe // 100
        + pid
    )
doe()
```

    719468

### R

``` r
doe <- function(year = 1969, pid = 306) {
  qoe <- year %/% 400
  yoe <- year - qoe * 400
  qoe * 146097 +
    yoe * 365 +
    yoe %/% 4 -
    yoe %/% 100 +
    pid
}
doe()
```

    [1] 719468

</div>

# Civil from days

Equations <a href="#eq-doe2qoe" class="quarto-xref">25</a>,
<a href="#eq-doe2doq" class="quarto-xref">26</a>,
<a href="#eq-doe2yoq" class="quarto-xref">27</a>,
<a href="#eq-yoe" class="quarto-xref">28</a>, and
<a href="#eq-doe2pid" class="quarto-xref">29</a> below are based on
[Howard Hinnant](https://howardhinnant.github.io)’s <a
href="https://howardhinnant.github.io/date_algorithms.html#civil_from_days"
class="mono"><code>civil_from_days</code></a> algorithm (2021+185) and
are useful for obtaining
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates from
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a>, [UNIX
timestamps](https://en.wikipedia.org/wiki/Unix_time#:~:text=the%20number%20of%20seconds%20that%20have%20elapsed%20since%2000%3A00%3A00%20UTC%20on%201%C2%A0January%201970),
and <a href="#jdn" class="tool" data-bs-toggle="tooltip"
data-bs-title="Julian day numbers">JDN</a>. While transforming a
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> into a
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>, we generate a
“[quadricentennial](https://en.wikipedia.org/wiki/Solar_cycle_(calendar)#:~:text=the%20Gregorian%20cycle%20of%20400%20years%20has%20exactly%20146%2C097%20days%2C%20i.e.%20exactly%2020%2C871%20weeks%2C%20one%20can%20say%20that%20the%20Gregorian%20so%2Dcalled%20solar%20cycle%20lasts%20400%20years)
of era” (<a href="#qoe" id="quadricentennialofera" class="tool"
data-bs-toggle="tooltip" data-bs-title="quadricentennial of era">Qoe</a>),
“year of quadricentennial”
(<a href="#yoq" id="yearofquadricentennial" class="tool"
data-bs-toggle="tooltip"
data-bs-title="year of quadricentennial">yoQ</a>), and “day of
quadricentennial”
(<a href="#doq" id="dayofquadricentennial" class="tool"
data-bs-toggle="tooltip" data-bs-title="day of quadricentennial">doQ</a>).

<div id="equationgroup11" class="equationgroup">

<span id="eq-doe2qoe">
$$\text{Qoe} = \left \lfloor \frac{\text{doe}-146096\times\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doe} \geq 0\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}}{146097} \right \rfloor \qquad(25)$$
</span>

<span id="eq-doe2doq">
doQ = doe − Qoe × 146097   (26)
</span>

<span id="eq-doe2yoq">
$$\text{yoQ} = \Biggl \lfloor \frac{\text{doQ} - \left\lfloor \dfrac{\text{doQ}}{1460} \right\rfloor + \left\lfloor \dfrac{\text{doQ}}{36524} \right\rfloor - \left\lfloor \dfrac{\text{doQ}}{146096} \right\rfloor}{365} \Biggr \rfloor \qquad(27)$$
</span>

<span id="eq-yoe">
yoe = yoQ + Qoe × 400   (28)
</span>

<span id="eq-doe2pid">
$$\text{pid} = \text{doQ} - \text{yoQ} \times 365 - \left \lfloor \frac{\text{yoQ}}{4} \right \rfloor + \left \lfloor \frac{\text{yoQ}}{100} \right \rfloor \qquad(29)$$
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
function date(doe = 719468)
    qoe = fld(doe, 146097)
    doq = doe - qoe * 146097
    yoq = fld(
        doq -
        fld(doq, 1460) +
        fld(doq, 36524) -
        fld(doq, 146096),
        365
    )
    return (
        yoq + qoe * 400,
        doq - (
            yoq * 365 +
            fld(yoq, 4) -
            fld(yoq, 100)
        )
    )
end
```

    date (generic function with 2 methods)

``` julia
date()
```

    (1969, 306)

### Observable JavaScript

``` {ojs}
function date(doe = 719468) {
  const qoe = Math.floor(doe / 146097),
    doq = doe - qoe * 146097,
    yoq = Math.floor(
      (
        doq
        - Math.floor(doq / 1460)
        + Math.floor(doq / 36524)
        - Math.floor(doq / 146096)
      ) / 365
    );
  return [
    yoq + qoe * 400,
    doq - (
      yoq * 365 +
      Math.floor(yoq / 4) -
      Math.floor(yoq / 100)
    )
  ];
}
date()
```

### Python

``` python
def date(doe=719468):
    qoe = doe // 146097
    doq = doe - qoe * 146097
    yoq = (
        doq
        - doq // 1460
        + doq // 36524
        - doq // 146096
    ) // 365
    return (
        yoq + qoe * 400,
        doq - (
            yoq * 365 +
            yoq // 4 -
            yoq // 100
        )
    )
date()
```

    (1969, 306)

### R

``` r
date <- function(doe = 719468) {
  qoe <- doe %/% 146097
  doq <- doe - qoe * 146097
  yoq <- (
    doq -
    doq %/% 1460 +
    doq %/% 36524 -
    doq %/% 146096
  ) %/% 365
  c(
    yoq + qoe * 400,
    doq - (
      yoq * 365 +
      yoq %/% 4 -
      yoq %/% 100
    )
  )
}
date()
```

    [1] 1969  306

</div>

Dates generated by Equations
<a href="#eq-doe2qoe" class="quarto-xref">25</a>,
<a href="#eq-doe2doq" class="quarto-xref">26</a>,
<a href="#eq-doe2yoq" class="quarto-xref">27</a>,
<a href="#eq-yoe" class="quarto-xref">28</a>, and
<a href="#eq-doe2pid" class="quarto-xref">29</a> are guaranteed to be in
the standard <a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> format. Therefore,
we can standardize <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates by converting them to
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> and then back to dates again. A
[round-trip](https://en.wikipedia.org/wiki/Round-trip_format_conversion#:~:text=converting%20from%20any%20data%20representation%20and%20back%20again)
“date to <a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> to date” conversion ensures that the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> is an integer and the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> is a non-negative
integer less than the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>: <span class="color0">0</span> ≤
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> \<
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>.

# Day of week (doW)

Even though Decalendar functions best with
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates can display
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> by expanding a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a “beginning
of week” (<a href="#bow" id="beginningofweek" class="tool"
data-bs-toggle="tooltip" data-bs-title="beginning of week">boW</a>) and
a POSIX zero-based <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. To calculate the
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>, we subtract the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> from the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>:
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> =
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> −
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. According to the current Zone
<span class="color0">0</span>
<span class="nowrap"><a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a></span> date,
<span class="nowrap">${decYearColor()}<span class="mono">${dotw0sign}</span>${dotw0dotyPadColor()}+${dotwColor()}</span>,
the most recent <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> <span class="color0">0</span> was on
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${dotw0dotyColor()} and today is
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">DoW</a> ${dotwColor()}.

<div id="equationgroup12" class="equationgroup">

<span id="eq-bow">
$$\text{yoe} + \frac{\text{pid}}{\text{eoy}} = \text{yoe} + \frac{\text{boW + doW}}{\text{eoy}} \qquad(30)$$
</span>

</div>

A <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> date can have a countup or a
countdown <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>. The countdown equivalent of
<span class="nowrap">${decYearColor()}<span class="mono">${dotw0sign}</span>${dotw0dotyPadColor()}+${dotwColor()}</span>
is
<span class="nowrap">${nextYearColor()}−${dotw0dotyNegColor}+${dotwColor()}</span>.
Like <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a>, countdown
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> can be useful. We can add up
to 52 weeks to any countdown
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> without having to take into
account the length of the year. The sum of 52 weeks and the last
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> of this year is 52 × 7 +
${decYearLastBowNegColor} + ${decYearLastDowColor()} =
${decYearLastBowSumColor} + ${decYearLastDowColor()}.

Based on the calculation above, the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> date which is 52 weeks after
<span class="nowrap">${nextYearColor()}−${decYearLastBowNegColor1}<span class="mono">+</span>${decYearLastDowColor()}</span>
is
<span class="nowrap">${nextYearColor()}<span class="mono">+</span>${decYearLastBowSumColor1}<span class="mono">+</span>${decYearLastDowColor()}</span>.
When we see the same
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> in two dates, we know that their
difference is a multiple of 7. The
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> can be used to identify a
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> in phrases like “the week of
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${dotw0dotyPadColor()}” or “the week that
begins on <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a>${dotw0dotyPadColor()}”. Years with the same
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> also have matching
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>.

The <a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> of the first day of the
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year. To obtain the current
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>, we sum the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> with the
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> then divide by 7 as in
<a href="#eq-woy" class="quarto-xref">Equation 31</a>: ${woyColor()} =
(${doty0dotwColor} + ${dotw0dotyPadColor()}) / 7. Like the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a>, the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is omitted from
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates, because we can
specify dates without it and derive it from the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>. The result of turning a
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> first into a
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> and then into a
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is a
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>.

<div id="equationgroup13" class="equationgroup">

<span id="eq-woy">
$$\text{Woy} = \dfrac{\text{boW}+\text{boydoW}}{7} \qquad(31)$$
</span>

</div>

We can also convert a
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> into a
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> using
<a href="#eq-boydow" class="quarto-xref">Equation 32</a>. If
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> were like
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> and reset at every
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>, we would not need the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> because it would always be zero and
conversion between <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> and
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> dates would be
straightforward, but the reality is that the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> can be any integer from zero to six
and is required to convert between
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> and
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> dates.

<div id="equationgroup14" class="equationgroup">

<span id="eq-boydow">
$$\text{boydoW} = (7 - \text{boW}\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}}7)\href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}}7 \qquad(32)$$
</span>

</div>

By rearranging <a href="#eq-woy" class="quarto-xref">Equation 31</a>, we
can see that <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a> should expand to
<span class="nowrap">7×<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>−<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a></span>, but
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a> and
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> are interchangeable in
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates as if they were
equivalent: <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> =
<span class="nowrap"><s>7×</s><a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a><s>−<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a></s></span>. To make sure that we can
tell <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a> and
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> dates apart,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> pads the left sides of
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> and
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a> in dates with zeros up to two
digits for <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> and up to three digits for
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>.

<table style="width:100%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th>Sun</th>
<th>Mon</th>
<th>Tue</th>
<th>Wed</th>
<th>Thu</th>
<th>Fri</th>
<th>Sat</th>
</tr>
</thead>
<tbody>
<tr>
<td><span class="color0 firstdieface">☐</span></td>
<td><span class="color1by7 dieface">⚀</span></td>
<td><span class="color2by7 dieface">⚁</span></td>
<td><span class="color3by7 dieface">⚂</span></td>
<td><span class="color4by7 dieface">⚃</span></td>
<td><span class="color5by7 dieface">⚄</span></td>
<td><span class="color6by7 dieface">⚅</span></td>
</tr>
</tbody>
</table>

<a href="#tbl-dice" class="quarto-xref">Table 7</a> above displays how
any <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> can be expressed as a half
[domino](https://en.wikipedia.org/wiki/Dominoes#:~:text=a%20rectangular%20tile%2C%20usually%20with%20a%20line%20dividing%20its%20face%20into%20two%20square%20ends)
in
[septenary](https://en.wikipedia.org/wiki/List_of_numeral_systems#Standard_positional_numeral_systems:~:text=Septimal%2C-,septenary,-8)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="septenary">base7</span>). Likewise,
<a href="#tbl-woy" class="quarto-xref">Table 8</a> below shows the first
and last eleven <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> as <span class="tool"
data-bs-toggle="tooltip" data-bs-title="base10">b10</span> integers:
${decYearColor()}<span class="mono">+</span>${woyPadColor()}<span class="mono">+</span>${dotwColor()},
quadraquinquagesimal (<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadraquinquagesimal">base54</span>) [playing
cards](https://en.wikipedia.org/wiki/Standard_52-card_deck#Terminology:~:text=52%20playing%20cards%3B-,13%20of%20each%20suit,-%3A%20clubs%2C%20diamonds%2C%20hearts):
${decYearColor()}<span class="playingcard">${woyCardColor()}</span><span class="halfdomino">${dotwDiceColor()}</span>,
and [mixed
radix](https://en.wikipedia.org/wiki/Mixed_radix#:~:text=non%2Dstandard%20positional%20numeral%20systems%20in%20which%20the%20numerical%20base%20varies%20from%20position%20to%20position)
pairs of
[quinary](https://en.wikipedia.org/wiki/Quinary#:~:text=a%20numeral%20system%20with%20five%20as%20the%20base)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">base5</span>) [playing card
suits](https://en.wikipedia.org/wiki/Playing_card_suit#:~:text=the%20categories%20into%20which%20the%20cards%20of%20a%20deck%20are%20divided)
and
[tridecimal](https://en.wikipedia.org/wiki/List_of_numeral_systems#Standard_positional_numeral_systems:~:text=Tredecimal%2C-,tridecimal,-%5B40%5D)
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">base13</span>) [zodiac
signs](https://en.wikipedia.org/wiki/Astrological_sign):
${decYearColor()}<span class="playingcardsuit">${woySuitColor}</span><span class="zodiacsign">${woySignColor}</span><span class="halfdomino">${dotwDiceColor()}</span>.

<div class="d-block d-xl-none">

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 28%" />
<col style="width: 23%" />
<col style="width: 24%" />
</colgroup>
<thead>
<tr>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadraquinquagesimal">b54</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">b5</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">b13</span></th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td><span class="bigcard">🂡</span></td>
<td>♤</td>
<td><span class="bigsign">♈︎</span></td>
</tr>
<tr>
<td>1</td>
<td><span class="bigcard">🂢</span></td>
<td>♤</td>
<td><span class="bigsign">♉︎</span></td>
</tr>
<tr>
<td>2</td>
<td><span class="bigcard">🂣</span></td>
<td>♤</td>
<td><span class="bigsign">♊︎</span></td>
</tr>
<tr>
<td>3</td>
<td><span class="bigcard">🂤</span></td>
<td>♤</td>
<td><span class="bigsign">♋︎</span></td>
</tr>
<tr>
<td>4</td>
<td><span class="bigcard">🂥</span></td>
<td>♤</td>
<td><span class="bigsign">♌︎</span></td>
</tr>
<tr>
<td>5</td>
<td><span class="bigcard">🂦</span></td>
<td>♤</td>
<td><span class="bigsign">♍︎</span></td>
</tr>
<tr>
<td>6</td>
<td><span class="bigcard">🂧</span></td>
<td>♤</td>
<td><span class="bigsign">♎︎</span></td>
</tr>
<tr>
<td>7</td>
<td><span class="bigcard">🂨</span></td>
<td>♤</td>
<td><span class="bigsign">♏︎</span></td>
</tr>
<tr>
<td>8</td>
<td><span class="bigcard">🂩</span></td>
<td>♤</td>
<td><span class="bigsign">♐︎</span></td>
</tr>
<tr>
<td>9</td>
<td><span class="bigcard">🂪</span></td>
<td>♤</td>
<td><span class="bigsign">♑︎</span></td>
</tr>
<tr>
<td>10</td>
<td><span class="bigcard">🂫</span></td>
<td>♤</td>
<td><span class="bigsign">♒︎</span></td>
</tr>
<tr>
<td>…</td>
<td>…</td>
<td>…</td>
<td>…</td>
</tr>
<tr>
<td>43</td>
<td><span class="bigcard">🃕</span></td>
<td>♧</td>
<td><span class="bigsign">♌︎</span></td>
</tr>
<tr>
<td>44</td>
<td><span class="bigcard">🃖</span></td>
<td>♧</td>
<td><span class="bigsign">♍︎</span></td>
</tr>
<tr>
<td>45</td>
<td><span class="bigcard">🃗</span></td>
<td>♧</td>
<td><span class="bigsign">♎︎</span></td>
</tr>
<tr>
<td>46</td>
<td><span class="bigcard">🃘</span></td>
<td>♧</td>
<td><span class="bigsign">♏︎</span></td>
</tr>
<tr>
<td>47</td>
<td><span class="bigcard">🃙</span></td>
<td>♧</td>
<td><span class="bigsign">♐︎</span></td>
</tr>
<tr>
<td>48</td>
<td><span class="bigcard">🃚</span></td>
<td>♧</td>
<td><span class="bigsign">♑︎</span></td>
</tr>
<tr>
<td>49</td>
<td><span class="bigcard">🃛</span></td>
<td>♧</td>
<td><span class="bigsign">♒︎</span></td>
</tr>
<tr>
<td>50</td>
<td><span class="bigcard">🃝</span></td>
<td>♧</td>
<td><span class="bigsign">♓︎</span></td>
</tr>
<tr>
<td>51</td>
<td><span class="bigcard">🃞</span></td>
<td>♧</td>
<td><span class="bigsign">⛎︎</span></td>
</tr>
<tr>
<td>52</td>
<td><span class="bigcard">🃟</span></td>
<td>☆</td>
<td><span class="bigsign">♈︎</span></td>
</tr>
<tr>
<td>53</td>
<td><span class="bigcard">🂠</span></td>
<td>☆</td>
<td><span class="bigsign">♉︎</span></td>
</tr>
</tbody>
</table>

</div>

<div class="d-none d-xl-block">

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 14%" />
<col style="width: 11%" />
<col style="width: 12%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 11%" />
<col style="width: 12%" />
</colgroup>
<thead>
<tr>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadraquinquagesimal">b54</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">b5</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">b13</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quadraquinquagesimal">b54</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">b5</span></th>
<th><span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">b13</span></th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td><span class="bigcard">🂡</span></td>
<td>♤</td>
<td><span class="bigsign">♈︎</span></td>
<td>43</td>
<td><span class="bigcard">🃕</span></td>
<td>♧</td>
<td><span class="bigsign">♌︎</span></td>
</tr>
<tr>
<td>1</td>
<td><span class="bigcard">🂢</span></td>
<td>♤</td>
<td><span class="bigsign">♉︎</span></td>
<td>44</td>
<td><span class="bigcard">🃖</span></td>
<td>♧</td>
<td><span class="bigsign">♍︎</span></td>
</tr>
<tr>
<td>2</td>
<td><span class="bigcard">🂣</span></td>
<td>♤</td>
<td><span class="bigsign">♊︎</span></td>
<td>45</td>
<td><span class="bigcard">🃗</span></td>
<td>♧</td>
<td><span class="bigsign">♎︎</span></td>
</tr>
<tr>
<td>3</td>
<td><span class="bigcard">🂤</span></td>
<td>♤</td>
<td><span class="bigsign">♋︎</span></td>
<td>46</td>
<td><span class="bigcard">🃘</span></td>
<td>♧</td>
<td><span class="bigsign">♏︎</span></td>
</tr>
<tr>
<td>4</td>
<td><span class="bigcard">🂥</span></td>
<td>♤</td>
<td><span class="bigsign">♌︎</span></td>
<td>47</td>
<td><span class="bigcard">🃙</span></td>
<td>♧</td>
<td><span class="bigsign">♐︎</span></td>
</tr>
<tr>
<td>5</td>
<td><span class="bigcard">🂦</span></td>
<td>♤</td>
<td><span class="bigsign">♍︎</span></td>
<td>48</td>
<td><span class="bigcard">🃚</span></td>
<td>♧</td>
<td><span class="bigsign">♑︎</span></td>
</tr>
<tr>
<td>6</td>
<td><span class="bigcard">🂧</span></td>
<td>♤</td>
<td><span class="bigsign">♎︎</span></td>
<td>49</td>
<td><span class="bigcard">🃛</span></td>
<td>♧</td>
<td><span class="bigsign">♒︎</span></td>
</tr>
<tr>
<td>7</td>
<td><span class="bigcard">🂨</span></td>
<td>♤</td>
<td><span class="bigsign">♏︎</span></td>
<td>50</td>
<td><span class="bigcard">🃝</span></td>
<td>♧</td>
<td><span class="bigsign">♓︎</span></td>
</tr>
<tr>
<td>8</td>
<td><span class="bigcard">🂩</span></td>
<td>♤</td>
<td><span class="bigsign">♐︎</span></td>
<td>51</td>
<td><span class="bigcard">🃞</span></td>
<td>♧</td>
<td><span class="bigsign">⛎︎</span></td>
</tr>
<tr>
<td>9</td>
<td><span class="bigcard">🂪</span></td>
<td>♤</td>
<td><span class="bigsign">♑︎</span></td>
<td>52</td>
<td><span class="bigcard">🃟</span></td>
<td>☆</td>
<td><span class="bigsign">♈︎</span></td>
</tr>
<tr>
<td>10</td>
<td><span class="bigcard">🂫</span></td>
<td>♤</td>
<td><span class="bigsign">♒︎</span></td>
<td>53</td>
<td><span class="bigcard">🂠</span></td>
<td>☆</td>
<td><span class="bigsign">♉︎</span></td>
</tr>
</tbody>
</table>

</div>

## Playing card suit

With the exception of Weeks 52 and 53, <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="quadraquinquagesimal">base54</span> (<span class="tool"
data-bs-toggle="tooltip" data-bs-title="base54">b54</span>) and mixed
radix <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> have the same <span class="tool"
data-bs-toggle="tooltip" data-bs-title="quinary">base5</span>
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">b5</span>) playing card suit, <span class="tool"
data-bs-toggle="tooltip" data-bs-title="base54">b54</span> [playing card
ranks](https://en.wikipedia.org/wiki/Standard_52-card_deck#Composition:~:text=A%20standard%2052%2Dcard%20French%2Dsuited%20deck%20comprises%2013%20ranks)
are represented in mixed radix
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> by <span class="tool"
data-bs-toggle="tooltip" data-bs-title="tridecimal">base13</span>
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">b13</span>) zodiac signs: ♔ = ⛎︎, and
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="quinary">b5</span> playing card suits can be interpreted
as meteorological seasons in the Northern or Southern Hemisphere, as
shown by <a href="#tbl-suit" class="quarto-xref">Table 9</a> below.

<table>
<thead>
<tr>
<th>Hemisphere</th>
<th>♤</th>
<th>♡</th>
<th>♢</th>
<th>♧</th>
</tr>
</thead>
<tbody>
<tr>
<td>Northern</td>
<td>Spring</td>
<td>Summer</td>
<td>Autumn</td>
<td>Winter</td>
</tr>
<tr>
<td>Southern</td>
<td>Autumn</td>
<td>Winter</td>
<td>Spring</td>
<td>Summer</td>
</tr>
</tbody>
</table>

To create a mixed radix
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>, we expand a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a
<span class="nowrap">7×<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>−<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a></span>, discard everything except
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>, convert the
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> to <span class="tool"
data-bs-toggle="tooltip" data-bs-title="septenary">base7</span>
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="base7">b7</span>), and split the
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> into a <span class="tool"
data-bs-toggle="tooltip" data-bs-title="quinary">b5</span> suit and a
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="tridecimal">b13</span> sign. The result is similar to a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> in that the first
of its three digits represents a season, its second digit tallies weeks
instead of <a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, and its final digit counts
days.

Decolors can help us understand unfamiliar date formats and [numeral
systems](https://en.wikipedia.org/wiki/List_of_numeral_systems#Standard_positional_numeral_systems).
Equivalent <span class="tool" data-bs-toggle="tooltip"
data-bs-title="base10">b10</span> and <span class="tool"
data-bs-toggle="tooltip" data-bs-title="base54">b54</span>
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a> have the same Decolor. To assign a
Decolor to a <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a>, we need the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. When the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> is unknown and cannot be obtained,
it is best to forgo Decolor labeling entirely, as in
<a href="#tbl-woy" class="quarto-xref">Table 8</a> above, instead of
randomly choosing 1 of the 7 possible Decolors.

# Day of month (do🝱)

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year+day dates can be
expanded to display the “beginning of month”
(<a href="#bom" id="beginningofmonth" class="tool"
data-bs-toggle="tooltip" data-bs-title="beginning of month">bo🝱</a>) and
“[International Organization for
Standardization](https://en.wikipedia.org/wiki/International_Organization_for_Standardization#:~:text=an%20independent%2C%20non%2Dgovernmental%2C%20international%20standard%20development%20organization)”
(<a href="#iso" id="internationalorganizationforstandardization"
class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>)
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>. We can think of the
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> as
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">Do🝱</a> 0 even though no such
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> exists. The
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> is the day before the first
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> because
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a> are one-based. To obtain a
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a>, we can subtract a
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> from a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>:
${monthNumberColor} = ${dotyInputColor7} − ${dayofmonthColor()}.

``` {ojs}
//| echo: false
//| label: boundsliders1
//| class: sliders
//| code-copy: false
Inputs.bind(Inputs.range([0, 364 + leapInput], {step: 1, label: "Day of year"}), viewof dotyInput)
Inputs.bind(Inputs.range([-365 - leapInput, -1], {step: 1, label: "Day of year"}), viewof dotyInput1)
```

<div id="equationgroup15" class="equationgroup">

<span id="eq-bom">
bo🝱 = pid − do🝱   (33)
</span>

</div>

# Month of year (🝱oy)

We can find every possible
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> by counting index☝️and
ring💍fingers as 30 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> and other fingers as 31
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, as shown by the hands🤲depicted below. For
positive <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets, we start
counting from -1, which is the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> that precedes the first “month of
year”
(<a href="#moy" id="monthofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a>):
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> <span class="color0">0</span>. To
cover twelve months with only ten fingers, the first and last finger
each represent two months.

<div class="hand">

<img src="../../asset/left.svg" class="lefthand" loading="lazy" />
<img src="../../asset/right.svg" class="righthand" loading="lazy" />

</div>

<span class="handlabel">[Wikimedia](https://commons.wikimedia.org/wiki/File:Typing-colour_for-finger-positions.svg)</span>

Like the
[knuckle](https://en.wikipedia.org/wiki/Knuckle_mnemonic#:~:text=a%20mnemonic%20device%20for%20remembering%20the%20number%20of%20days%20in%20the%20months%20of%20the%20Julian%20and%20Gregorian%20calendars)👊and
[musical
keyboard](https://en.wikipedia.org/wiki/Month#:~:text=this%20cyclical%20pattern%20of%20month%20lengths%20matches%20the%20musical%20keyboard%20alternation%20of%20wide%20white%20keys%20(31%20days)%20and%20narrow%20black%20keys%20(30%20days))🎹[mnemonics](https://en.wikipedia.org/wiki/Mnemonic#:~:text=any%20learning%20technique%20that%20aids%20information%20retention%20or%20retrieval%20in%20the%20human%20memory),
the finger🖐counting technique described above is an attempt to make
sense of the irregular pattern of [month
lengths](https://en.wikipedia.org/wiki/Month#:~:text=Name-,Number,of%20days)
in the Gregorian calendar. We do not need mnemonics,
[rhymes](https://en.wikipedia.org/wiki/Thirty_Days_Hath_September),
tables,
[dactylonomy](https://en.wikipedia.org/wiki/Finger-counting#:~:text=counting%20using%20the%20fingers),
or [mental
calculations](https://en.wikipedia.org/wiki/Mental_calculation#:~:text=arithmetical%20calculations%20made%20by%20the%20mind%2C%20within%20the%20brain%2C%20with%20no%20help%20from%20any%20supplies)
to use <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a> or
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a>, because all of the required
information is plainly visible in the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>.

To convert a <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> to or from an
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
month and <a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, we can use parts of the <a
href="https://howardhinnant.github.io/date_algorithms.html#civil_from_days"
class="mono under"><code>civil_from_days</code></a> and <a
href="https://howardhinnant.github.io/date_algorithms.html#days_from_civil"
class="mono under"><code>days_from_civil</code></a> algorithms (Hinnant
2021+185). <a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
months are one-based and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> are zero-based.
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
Month 1 is <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a>
<span class="color306by365">10</span> and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> <span class="color0">0</span> is
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
Month 3. We can obtain a
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> by plugging a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into
<a href="#eq-pid2moy" class="quarto-xref">Equation 34</a> or an
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
month into <a href="#eq-month2moy" class="quarto-xref">Equation 35</a>.

<div id="equationgroup16" class="equationgroup">

<span id="eq-pid2moy">
$$\text{🝱oy} = \left\lfloor\dfrac{\text{pid} \times 5 + 2}{153}\right\rfloor \qquad(34)$$
</span>

<span id="eq-month2moy">
$$\text{🝱oy} = (\text{isomonth} + 9) \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 12 \qquad(35)$$
</span>

<span id="eq-moy2month">
$$\text{isomonth} = (\text{🝱oy} + 2) \href{https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder%20or%20signed%20remainder%20of%20a%20division}{\mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}}} 12 + 1 \qquad(36)$$
</span>

<span id="eq-moy2bom">
$$\text{bo🝱} = \left\lfloor\dfrac{\text{🝱oy} \times 153 + 2}{5}\right\rfloor - \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{UTC offset} \ge 0\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]} \qquad(37)$$
</span>

<span id="eq-dom">
do🝱 = pid − bo🝱   (38)
</span>

</div>

<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
months and <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> are shifted in relation to each
other because the <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> epoch,
<span class="color0">0000</span>+<span class="color0">000</span>,
occurred 2 months or 60
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> after the start of
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
[Year
0](https://en.wikipedia.org/wiki/ISO_8601#Years:~:text=1%20BC%20is%20labelled%20%2B0000):
<span class="color99by100">-0001</span>+<span class="color306by365">306</span>.
To convert between <a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="years of era">yoe</a> and “[common
era](https://en.wikipedia.org/wiki/Common_Era#:~:text=conventions%20used%20in%20the%20Gregorian%20or%20Julian%20calendar%20to%20specify%20whether%20the%20year%20is%20before%20or%20after%20the%20epoch)
years”
(<a href="#cey" id="commonerayear" class="tool" data-bs-toggle="tooltip"
data-bs-title="common era years">cey</a>), we add 1 to the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> or subtract 1 from the
<a href="#cey" class="tool" data-bs-toggle="tooltip"
data-bs-title="common era year">cey</a> if the
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> is greater than
<span class="color305by365">305</span>, the
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> is greater than
<span class="color275by365">9</span>, or the
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
month is less than <span class="color0">3</span>.

<div id="equationgroup17" class="equationgroup">

<span id="eq-cey">
$$
\text{cey}=\text{yoe}+\begin{cases}
  1&{\begin{aligned}
    &\text{ if } \text{pid} \\\\\\\\\gt 305\\
    &\href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor}\text{🝱oy}\\\\\\\gt 9\\
    &\href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor}\text{isomonth}\lt 3\end{aligned}}\\\\
  0&{\text{ otherwise}}\end{cases}
 \qquad(39)$$
</span>

</div>

A similar adjustment is needed when dealing with negative
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> does not permit “time zone
offsets”
(<a href="#tzo" id="timezoneoffset" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offsets">tzo</a>) to be negative and therefore
adds one day to every negative
<a href="#tzo" class="tool" data-bs-toggle="tooltip"
data-bs-title="time zone offset">tzo</a>.
<a href="#eq-moy2bom" class="quarto-xref">Equation 37</a> takes into
account the possibility of a negative
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offset and adjusts
the <a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> accordingly. Starting from
zero, we can count every adjusted
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> on our fingers.

<div class="hand">

<img src="../../asset/leftnegtzo.svg" class="lefthand" loading="lazy" />
<img src="../../asset/rightnegtzo.svg" class="righthand"
loading="lazy" />

</div>

<span class="handlabel">[Wikimedia](https://commons.wikimedia.org/wiki/File:Typing-colour_for-finger-positions.svg)</span>

The adjusted <a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a> pictured above are identical
to the values in the rightmost column of the first table under the
heading “[Computing day-of-year from month and
day-of-month](https://howardhinnant.github.io/date_algorithms.html#Computing%20day-of-year%20from%20month%20and%20day-of-month)”
in [<span class="mono under">`chrono`</span>-Compatible Low-Level Date
Algorithms](https://howardhinnant.github.io/date_algorithms.html)
(Hinnant 2021+185). If
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a> were zero-based rather than
one-based, we would add one to the right-hand side of
<a href="#eq-moy2bom" class="quarto-xref">Equation 37</a>.

According to <a href="#eq-moy2bom" class="quarto-xref">Equation 37</a>,
a <a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> should expand to
⌊(<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a>×153+2)/5⌋, but in
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates we can interchange
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a> and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> as if they were equivalent:
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> =
<s>⌊(</s><a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a><s>×153+2)/5⌋</s>. By prepending
zeros until it reaches a set number of digits for
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>: 3,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a>: 3,
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a>: 2,
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="weeks of year">Woy</a>: 2, and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a>: 2,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> helps us discern between
various expanded date types.

## Object Oriented Programming

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates can be described in
the context of [object oriented
programming](https://en.wikipedia.org/wiki/Object-oriented_programming#:~:text=a%20programming%20paradigm%20based%20on%20objects).
In this analogy, a
[class](https://en.wikipedia.org/wiki/Class_(programming)#:~:text=a%20syntactic%20entity%20structure%20used%20to%20create%20objects)
is a blueprint for <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates and an
[object](https://en.wikipedia.org/wiki/Instance_(computer_science)#:~:text=a%20specific%20occurrence%20of%20a%20software%20element%20that%20is%20based%20on%20a%20type%20definition)
represents a specific
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date. When we create an
object, we can specify the date that it will represent by providing
either a <a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> for it to store or
a <a href="#cey" class="tool" data-bs-toggle="tooltip"
data-bs-title="common era year">cey</a>, month, and
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> for it to transform into a
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>.

Regardless of the input, only a
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> are stored as
[instance
variables](https://en.wikipedia.org/wiki/Instance_variable#:~:text=each%20instantiated%20object%20of%20the%20class%20has%20a%20separate%20copy).
Our class must define one [instance
method](https://en.wikipedia.org/wiki/Method_%28computer_programming%29#:~:text=a%20procedure%20associated%20with%20an%20object)
for every potential output that is not an instance variable. Instance
methods can use instance variables to produce their output. For example,
a method based on Equations
<a href="#eq-pid2moy" class="quarto-xref">34</a>,
<a href="#eq-moy2month" class="quarto-xref">36</a>,
<a href="#eq-moy2bom" class="quarto-xref">37</a>, and
<a href="#eq-dom" class="quarto-xref">38</a> could turn a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a month and
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>.

<a href="#fig-conv" class="quarto-xref">Diagram 7</a> below visualizes
how an object that represents the UNIX epoch would convert its
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a
<a href="#cey" class="tool" data-bs-toggle="tooltip"
data-bs-title="common era year">cey</a>, month,
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. For simplicity,
<a href="#fig-conv" class="quarto-xref">Diagram 7</a> omits the
<a href="#qoe" class="under tool" data-bs-toggle="tooltip"
data-bs-title="quadricentennial of era">Qoe</a>,
<a href="#yoq" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of quadricentennial">yoQ</a>, and
<a href="#doq" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of quadricentennial">doQ</a> needed to convert a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date into a
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a>, the
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> and
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> required to split a
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> into a month and a
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, and the negative
<a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offset adjustment for
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a> and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a>.

<svg width="538.828125" xmlns="http://www.w3.org/2000/svg" xlink="http://www.w3.org/1999/xlink" class="flowchart fig-conv-svg" viewbox="0 0 538.828125 652" role="graphics-document document" aria-roledescription="flowchart-v2" height="652">

<style>.fig-conv-svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:23px;fill:#333;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}.fig-conv-svg .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}.fig-conv-svg .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}.fig-conv-svg .error-icon{fill:#552222;}.fig-conv-svg .error-text{fill:#552222;stroke:#552222;}.fig-conv-svg .edge-thickness-normal{stroke-width:1px;}.fig-conv-svg .edge-thickness-thick{stroke-width:3.5px;}.fig-conv-svg .edge-pattern-solid{stroke-dasharray:0;}.fig-conv-svg .edge-thickness-invisible{stroke-width:0;fill:none;}.fig-conv-svg .edge-pattern-dashed{stroke-dasharray:3;}.fig-conv-svg .edge-pattern-dotted{stroke-dasharray:2;}.fig-conv-svg .marker{fill:#333333;stroke:#333333;}.fig-conv-svg .marker.cross{stroke:#333333;}.fig-conv-svg svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:23px;}.fig-conv-svg p{margin:0;}.fig-conv-svg .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#333;}.fig-conv-svg .cluster-label text{fill:#333;}.fig-conv-svg .cluster-label span{color:#333;}.fig-conv-svg .cluster-label span p{background-color:transparent;}.fig-conv-svg .label text,.fig-conv-svg span{fill:#333;color:#333;}.fig-conv-svg .node rect,.fig-conv-svg .node circle,.fig-conv-svg .node ellipse,.fig-conv-svg .node polygon,.fig-conv-svg .node path{fill:#ECECFF;stroke:#9370DB;stroke-width:1px;}.fig-conv-svg .rough-node .label text,.fig-conv-svg .node .label text,.fig-conv-svg .image-shape .label,.fig-conv-svg .icon-shape .label{text-anchor:middle;}.fig-conv-svg .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}.fig-conv-svg .rough-node .label,.fig-conv-svg .node .label,.fig-conv-svg .image-shape .label,.fig-conv-svg .icon-shape .label{text-align:center;}.fig-conv-svg .node.clickable{cursor:pointer;}.fig-conv-svg .root .anchor path{fill:#333333!important;stroke-width:0;stroke:#333333;}.fig-conv-svg .arrowheadPath{fill:#333333;}.fig-conv-svg .edgePath .path{stroke:#333333;stroke-width:2.0px;}.fig-conv-svg .flowchart-link{stroke:#333333;fill:none;}.fig-conv-svg .edgeLabel{background-color:rgba(232,232,232, 0.8);text-align:center;}.fig-conv-svg .edgeLabel p{background-color:rgba(232,232,232, 0.8);}.fig-conv-svg .edgeLabel rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.fig-conv-svg .labelBkg{background-color:rgba(232, 232, 232, 0.5);}.fig-conv-svg .cluster rect{fill:#ffffde;stroke:#aaaa33;stroke-width:1px;}.fig-conv-svg .cluster text{fill:#333;}.fig-conv-svg .cluster span{color:#333;}.fig-conv-svg div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(80, 100%, 96.2745098039%);border:1px solid #aaaa33;border-radius:2px;pointer-events:none;z-index:100;}.fig-conv-svg .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#333;}.fig-conv-svg rect.text{fill:none;stroke-width:0;}.fig-conv-svg .icon-shape,.fig-conv-svg .image-shape{background-color:rgba(232,232,232, 0.8);text-align:center;}.fig-conv-svg .icon-shape p,.fig-conv-svg .image-shape p{background-color:rgba(232,232,232, 0.8);padding:2px;}.fig-conv-svg .icon-shape rect,.fig-conv-svg .image-shape rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.fig-conv-svg .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}.fig-conv-svg .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}.fig-conv-svg :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}.fig-conv-svg .empty>*{width:0px!important;}.fig-conv-svg .empty span{width:0px!important;}</style>

<g><marker id="mermaid-1789838732061_flowchart-v2-pointEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838732061_flowchart-v2-pointStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="4.5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 5 L 10 10 L 10 0 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838732061_flowchart-v2-circleEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="11" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789838732061_flowchart-v2-circleStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="-1" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789838732061_flowchart-v2-crossEnd" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="12" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838732061_flowchart-v2-crossStart" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="-1" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><g class="root"><g class="clusters"><g class="cluster" id="gregdate" data-look="classic"><rect style="" x="325.609375" y="18" width="205.21875" height="626"></rect><g class="cluster-label" transform="translate(329.609375, 18)"><foreignobject width="197.21875" height="34.5">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

Gregorian calendar
</p>

</span>

</div>

</foreignobject></g></g><g class="cluster" id="decdate" data-look="classic"><rect style="" x="58" y="8" width="182.375" height="636"></rect><g class="cluster-label" transform="translate(91.2578125, 8)"><foreignobject width="115.859375" height="34.5">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

Decalendar
</p>

</span>

</div>

</foreignobject></g></g></g><g class="edgePaths"><path d="M8,326L12.167,287.083C16.333,248.167,24.667,170.333,33,131.417C41.333,92.5,49.667,92.5,60.01,92.5C70.354,92.5,82.708,92.5,88.885,92.5L95.063,92.5" id="L_L_Y_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_L_Y_0" data-points="W3sieCI6OCwieSI6MzI2fSx7IngiOjMzLCJ5Ijo5Mi41fSx7IngiOjU4LCJ5Ijo5Mi41fSx7IngiOjk1LjA2MjUsInkiOjkyLjV9XQ=="></path><path d="M8,326L12.167,326C16.333,326,24.667,326,33,326C41.333,326,49.667,326,61.016,326C72.365,326,86.729,326,93.911,326L101.094,326" id="L_L_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_L_D_0" data-points="W3sieCI6OCwieSI6MzI2fSx7IngiOjMzLCJ5IjozMjZ9LHsieCI6NTgsInkiOjMyNn0seyJ4IjoxMDEuMDkzNzUsInkiOjMyNn1d"></path><path d="M8,326L12.167,364.917C16.333,403.833,24.667,481.667,33,520.583C41.333,559.5,49.667,559.5,57.333,559.5C65,559.5,72,559.5,75.5,559.5L79,559.5" id="L_L_E_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_L_E_0" data-points="W3sieCI6OCwieSI6MzI2fSx7IngiOjMzLCJ5Ijo1NTkuNX0seyJ4Ijo1OCwieSI6NTU5LjV9LHsieCI6ODMsInkiOjU1OS41fV0=" marker-end="url(#mermaid-1789838732061_flowchart-v2-pointEnd)"></path><path d="M179.481,276.5L189.63,259.917C199.779,243.333,220.077,210.167,234.393,193.583C248.708,177,257.042,177,265.375,164.583C273.708,152.167,282.042,127.333,286.208,114.917L290.375,102.5" id="L_D_A_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_D_A_0" data-points="W3sieCI6MTc5LjQ4MTMzMzg5MjYxNzQ0LCJ5IjoyNzYuNX0seyJ4IjoyNDAuMzc1LCJ5IjoxNzd9LHsieCI6MjY1LjM3NSwieSI6MTc3fSx7IngiOjI5MC4zNzUsInkiOjEwMi41fV0="></path><path d="M197.281,331.274L204.464,332.062C211.646,332.849,226.01,334.425,237.359,335.212C248.708,336,257.042,336,265.375,336C273.708,336,282.042,336,286.208,336L290.375,336" id="L_D_B_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_D_B_0" data-points="W3sieCI6MTk3LjI4MTI1LCJ5IjozMzEuMjc0MTYwMzgzODI0NTV9LHsieCI6MjQwLjM3NSwieSI6MzM2fSx7IngiOjI2NS4zNzUsInkiOjMzNn0seyJ4IjoyOTAuMzc1LCJ5IjozMzZ9XQ=="></path><path d="M290.375,102.5L294.542,102.5C298.708,102.5,307.042,102.5,315.375,102.5C323.708,102.5,332.042,102.5,341.161,102.5C350.281,102.5,360.188,102.5,365.141,102.5L370.094,102.5" id="L_A_G_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_G_0" data-points="W3sieCI6MjkwLjM3NSwieSI6MTAyLjV9LHsieCI6MzE1LjM3NSwieSI6MTAyLjV9LHsieCI6MzQwLjM3NSwieSI6MTAyLjV9LHsieCI6Mzc0LjA5Mzc1LCJ5IjoxMDIuNX1d" marker-end="url(#mermaid-1789838732061_flowchart-v2-pointEnd)"></path><path d="M203.313,92.5L209.49,92.5C215.667,92.5,228.021,92.5,238.365,92.5C248.708,92.5,257.042,92.5,265.375,94.167C273.708,95.833,282.042,99.167,286.208,100.833L290.375,102.5" id="L_Y_A_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_Y_A_0" data-points="W3sieCI6MjAzLjMxMjUsInkiOjkyLjV9LHsieCI6MjQwLjM3NSwieSI6OTIuNX0seyJ4IjoyNjUuMzc1LCJ5Ijo5Mi41fSx7IngiOjI5MC4zNzUsInkiOjEwMi41fV0="></path><path d="M290.375,336L294.542,323.583C298.708,311.167,307.042,286.333,315.375,273.917C323.708,261.5,332.042,261.5,339.708,261.5C347.375,261.5,354.375,261.5,357.875,261.5L361.375,261.5" id="L_B_M_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_M_0" data-points="W3sieCI6MjkwLjM3NSwieSI6MzM2fSx7IngiOjMxNS4zNzUsInkiOjI2MS41fSx7IngiOjM0MC4zNzUsInkiOjI2MS41fSx7IngiOjM2NS4zNzUsInkiOjI2MS41fV0=" marker-end="url(#mermaid-1789838732061_flowchart-v2-pointEnd)"></path><path d="M290.375,336L294.542,348.417C298.708,360.833,307.042,385.667,315.375,398.083C323.708,410.5,332.042,410.5,341.495,410.5C350.948,410.5,361.521,410.5,366.807,410.5L372.094,410.5" id="L_B_N_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_N_0" data-points="W3sieCI6MjkwLjM3NSwieSI6MzM2fSx7IngiOjMxNS4zNzUsInkiOjQxMC41fSx7IngiOjM0MC4zNzUsInkiOjQxMC41fSx7IngiOjM3Ni4wOTM3NSwieSI6NDEwLjV9XQ==" marker-end="url(#mermaid-1789838732061_flowchart-v2-pointEnd)"></path><path d="M215.375,559.5L219.542,559.5C223.708,559.5,232.042,559.5,240.375,559.5C248.708,559.5,257.042,559.5,265.375,559.5C273.708,559.5,282.042,559.5,290.375,559.5C298.708,559.5,307.042,559.5,315.375,559.5C323.708,559.5,332.042,559.5,341.659,559.5C351.276,559.5,362.177,559.5,367.628,559.5L373.078,559.5" id="L_E_W_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_E_W_0" data-points="W3sieCI6MjE1LjM3NSwieSI6NTU5LjV9LHsieCI6MjQwLjM3NSwieSI6NTU5LjV9LHsieCI6MjY1LjM3NSwieSI6NTU5LjV9LHsieCI6MjkwLjM3NSwieSI6NTU5LjV9LHsieCI6MzE1LjM3NSwieSI6NTU5LjV9LHsieCI6MzQwLjM3NSwieSI6NTU5LjV9LHsieCI6Mzc3LjA3ODEyNSwieSI6NTU5LjV9XQ==" marker-end="url(#mermaid-1789838732061_flowchart-v2-pointEnd)"></path></g><g class="edgeLabels"><g class="edgeLabel"><g class="label" data-id="L_L_Y_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_L_D_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_L_E_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_D_A_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_D_B_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_A_G_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_Y_A_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_B_M_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_B_N_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_E_W_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g></g><g class="nodes"><g class="node default empty" id="flowchart-L-0" transform="translate(8, 326)"><rect class="basic label-container" style="width:0px !important" x="-30" y="-15" width="60" height="30"></rect><g class="label" style="" transform="translate(0, 0)"><rect></rect><foreignobject width="0" height="0">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel"></span>

</div>

</foreignobject></g></g><g class="node default empty" id="flowchart-B-1" transform="translate(290.375, 336)"><rect class="basic label-container" style="width:0px !important" x="-30" y="-15" width="60" height="30"></rect><g class="label" style="" transform="translate(0, 0)"><rect></rect><foreignobject width="0" height="0">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel"></span>

</div>

</foreignobject></g></g><g class="node default empty" id="flowchart-A-2" transform="translate(290.375, 102.5)"><rect class="basic label-container" style="width:0px !important" x="-30" y="-15" width="60" height="30"></rect><g class="label" style="" transform="translate(0, 0)"><rect></rect><foreignobject width="0" height="0">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel"></span>

</div>

</foreignobject></g></g><a href="#sec-yoe" class="mermaid-link no-external"><g class="node default" id="flowchart-Y-4" transform="translate(149.1875, 92.5)"><rect class="basic label-container" style="" x="-54.125" y="-49.5" width="108.25" height="99"></rect><g class="label" style="" transform="translate(-24.125, -34.5)"><rect></rect><foreignobject width="48.25" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

yoe<br>1969
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-doy" class="mermaid-link no-external"><g class="node default" id="flowchart-D-6" transform="translate(149.1875, 326)"><rect class="basic label-container" style="" x="-48.09375" y="-49.5" width="96.1875" height="99"></rect><g class="label" style="" transform="translate(-18.09375, -34.5)"><rect></rect><foreignobject width="36.1875" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

pid<br>306
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-doe" class="mermaid-link no-external"><g class="node default" id="flowchart-E-8" transform="translate(149.1875, 559.5)"><rect class="basic label-container" style="" x="-66.1875" y="-49.5" width="132.375" height="99"></rect><g class="label" style="" transform="translate(-36.1875, -34.5)"><rect></rect><foreignobject width="72.375" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

doe<br>719468
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#cey" class="mermaid-link no-external"><g class="node default" id="flowchart-G-14" transform="translate(428.21875, 102.5)"><rect class="basic label-container" style="" x="-54.125" y="-49.5" width="108.25" height="99"></rect><g class="label" style="" transform="translate(-24.125, -34.5)"><rect></rect><foreignobject width="48.25" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

cey<br>1970
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#moy" class="mermaid-link no-external"><g class="node default" id="flowchart-M-18" transform="translate(428.21875, 261.5)"><rect class="basic label-container" style="" x="-62.84375" y="-49.5" width="125.6875" height="99"></rect><g class="label" style="" transform="translate(-32.84375, -34.5)"><rect></rect><foreignobject width="65.6875" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

month<br>1
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-dom" class="mermaid-link no-external"><g class="node default" id="flowchart-N-20" transform="translate(428.21875, 410.5)"><rect class="basic label-container" style="" x="-52.125" y="-49.5" width="104.25" height="99"></rect><g class="label" style="" transform="translate(-22.125, -34.5)"><rect></rect><foreignobject width="44.25" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

dom<br>1
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-dow" class="mermaid-link no-external"><g class="node default" id="flowchart-W-22" transform="translate(428.21875, 559.5)"><rect class="basic label-container" style="" x="-51.140625" y="-49.5" width="102.28125" height="99"></rect><g class="label" style="" transform="translate(-21.140625, -34.5)"><rect></rect><foreignobject width="42.28125" height="69">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

dow<br>4
</p>

</span>

</div>

</foreignobject></g></g></a></g></g></g>
</svg>

# Misaligned unit difference (mud)

Unlike weeks, Gregorian calendar months differ in length and therefore
are not amenable to <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date expansion. With a
constant number of “days in month” (<span class="tool"
data-bs-toggle="tooltip" data-bs-title="days in month">di🝱</span>), we
could expand <a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a> into <span class="tool"
data-bs-toggle="tooltip"
data-bs-title="days in month">di🝱</span>×<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a>. If <span class="tool"
data-bs-toggle="tooltip" data-bs-title="days in month">di🝱</span> were a
multiple of 7 and <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> reset at the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a>, we could use a “week of
month”
(<a href="#wom" id="weekofmonth" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of month">Wo🝱</a>) to expand
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a> into
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a>+<a href="#wom" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of month">Wo🝱</a>×7 or
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a> into
<a href="#wom" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of month">Wo🝱</a>×7+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a>.

With a <span class="tool" data-bs-toggle="tooltip"
data-bs-title="days in month">di🝱</span> of 28, months would align with
weeks and would be very close to aligning with a year: 364 = 13 × 28. A
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="days in month">di🝱</span> of 35 would align months with
both weeks and <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>: 35 = 7 × 5. Sadly, the Gregorian
calendar avoids all aligned alternatives, slams shut the perennial
paradise pearly gates, and condemns its users to
[Sisyphean](https://en.wikipedia.org/wiki/Sisyphus#:~:text=tasks%20that%20are%20laborious%2C%20futile%2C%20and%20never%2Dending%20are%20therefore%20often%20described%20as%20Sisyphean)
struggle against misalignment.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> confronts measurement unit
misalignment with “misaligned unit differences”
(<a href="#mud" id="misalignedunitdifference" class="tool"
data-bs-toggle="tooltip"
data-bs-title="misaligned unit differences">mud</a>). Instead of
redefining misaligned units to bring them into alignment, we can express
the
[onsets](https://en.wiktionary.org/wiki/onset#:~:text=A%20setting%20about%3B-,a%20beginning,-.%20synonyms%C2%A0%E2%96%B2)
of all of the units as a
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a>, then find the onset
of any unit by adding the
[counts](https://en.wikipedia.org/wiki/Count_data#:~:text=data%20which%20can%20take%20only%20the%20counting%20numbers%2C%20non%2Dnegative%20integer%20values%20%7B0%2C%201%2C%202%2C%203%2C%20...%7D%2C%20and%20where%20these%20integers%20arise%20from%20counting%20rather%20than%20ranking)
of all of the other units to the
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a>, or obtain a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> by summing the
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> with all of the
counts.

<div id="equationgroup18" class="equationgroup">

<span id="eq-mud">
$$
\begin{aligned}
\text{mud} &= \text{pid} - \text{do🝱} - \text{doW} \\
           &= \text{bo🝱} - \text{doW} \\
           &= \text{boW} - \text{do🝱}
\end{aligned}
 \qquad(40)$$
</span>

</div>

In Decalendar, a count is the number of days that have passed since an
onset. <a href="#tbl-unit" class="quarto-xref">Table 10</a> gives
examples of count and onset pairs. We do not see the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a> in
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates because it is always
zero. Ignoring <a href="#utc" class="tool" data-bs-toggle="tooltip"
data-bs-title="Coordinated Universal Time">UTC</a> offsets, there are 12
possible <a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a>. There are 372 rather than
54 possible <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>, because weeks are misaligned
with not only months but also years.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th>Unit</th>
<th>Onset</th>
<th>Count</th>
</tr>
</thead>
<tbody>
<tr>
<td>Year</td>
<td><a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of year">boy</a></td>
<td><a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a></td>
</tr>
<tr>
<td>Month</td>
<td><a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a></td>
<td><a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a></td>
</tr>
<tr>
<td>Week</td>
<td><a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a></td>
<td><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a></td>
</tr>
</tbody>
</table>

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date expansion has only one
rule, namely that each expanded date should always
[simplify](https://en.wikipedia.org/wiki/Simplification#:~:text=the%20process%20of%20replacing%20a%20mathematical%20expression%20by%20an%20equivalent%20one%20that%20is%20simpler)
to its equivalent year+day date. As shown in
<a href="#fig-mud" class="quarto-xref">Diagram 8</a> below,
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a>+<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, and
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a>+<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> all simplify to
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> in compliance with
the date expansion rule. In contrast,
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> dates are expected to exclude
information needed for simplification.

<svg width="651.328125" xmlns="http://www.w3.org/2000/svg" xlink="http://www.w3.org/1999/xlink" class="flowchart fig-mud-svg" viewbox="0 0 651.328125 294" role="graphics-document document" aria-roledescription="flowchart-v2" height="294">

<style>.fig-mud-svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:28px;fill:#333;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}.fig-mud-svg .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}.fig-mud-svg .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}.fig-mud-svg .error-icon{fill:#552222;}.fig-mud-svg .error-text{fill:#552222;stroke:#552222;}.fig-mud-svg .edge-thickness-normal{stroke-width:1px;}.fig-mud-svg .edge-thickness-thick{stroke-width:3.5px;}.fig-mud-svg .edge-pattern-solid{stroke-dasharray:0;}.fig-mud-svg .edge-thickness-invisible{stroke-width:0;fill:none;}.fig-mud-svg .edge-pattern-dashed{stroke-dasharray:3;}.fig-mud-svg .edge-pattern-dotted{stroke-dasharray:2;}.fig-mud-svg .marker{fill:#333333;stroke:#333333;}.fig-mud-svg .marker.cross{stroke:#333333;}.fig-mud-svg svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:28px;}.fig-mud-svg p{margin:0;}.fig-mud-svg .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#333;}.fig-mud-svg .cluster-label text{fill:#333;}.fig-mud-svg .cluster-label span{color:#333;}.fig-mud-svg .cluster-label span p{background-color:transparent;}.fig-mud-svg .label text,.fig-mud-svg span{fill:#333;color:#333;}.fig-mud-svg .node rect,.fig-mud-svg .node circle,.fig-mud-svg .node ellipse,.fig-mud-svg .node polygon,.fig-mud-svg .node path{fill:#ECECFF;stroke:#9370DB;stroke-width:1px;}.fig-mud-svg .rough-node .label text,.fig-mud-svg .node .label text,.fig-mud-svg .image-shape .label,.fig-mud-svg .icon-shape .label{text-anchor:middle;}.fig-mud-svg .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}.fig-mud-svg .rough-node .label,.fig-mud-svg .node .label,.fig-mud-svg .image-shape .label,.fig-mud-svg .icon-shape .label{text-align:center;}.fig-mud-svg .node.clickable{cursor:pointer;}.fig-mud-svg .root .anchor path{fill:#333333!important;stroke-width:0;stroke:#333333;}.fig-mud-svg .arrowheadPath{fill:#333333;}.fig-mud-svg .edgePath .path{stroke:#333333;stroke-width:2.0px;}.fig-mud-svg .flowchart-link{stroke:#333333;fill:none;}.fig-mud-svg .edgeLabel{background-color:rgba(232,232,232, 0.8);text-align:center;}.fig-mud-svg .edgeLabel p{background-color:rgba(232,232,232, 0.8);}.fig-mud-svg .edgeLabel rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.fig-mud-svg .labelBkg{background-color:rgba(232, 232, 232, 0.5);}.fig-mud-svg .cluster rect{fill:#ffffde;stroke:#aaaa33;stroke-width:1px;}.fig-mud-svg .cluster text{fill:#333;}.fig-mud-svg .cluster span{color:#333;}.fig-mud-svg div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(80, 100%, 96.2745098039%);border:1px solid #aaaa33;border-radius:2px;pointer-events:none;z-index:100;}.fig-mud-svg .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#333;}.fig-mud-svg rect.text{fill:none;stroke-width:0;}.fig-mud-svg .icon-shape,.fig-mud-svg .image-shape{background-color:rgba(232,232,232, 0.8);text-align:center;}.fig-mud-svg .icon-shape p,.fig-mud-svg .image-shape p{background-color:rgba(232,232,232, 0.8);padding:2px;}.fig-mud-svg .icon-shape rect,.fig-mud-svg .image-shape rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.fig-mud-svg .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}.fig-mud-svg .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}.fig-mud-svg :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}</style>

<g><marker id="mermaid-1789838744996_flowchart-v2-pointEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838744996_flowchart-v2-pointStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="4.5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 5 L 10 10 L 10 0 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838744996_flowchart-v2-circleEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="11" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789838744996_flowchart-v2-circleStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="-1" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789838744996_flowchart-v2-crossEnd" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="12" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789838744996_flowchart-v2-crossStart" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="-1" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path d="M114.801,88.697L118.511,84.748C122.222,80.798,129.642,72.899,137.253,68.95C144.865,65,152.667,65,156.568,65L160.469,65" id="L_A_B_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_B_0" data-points="W3sieCI6MTEyLjA2MjUsInkiOjkxLjYxMjU3NjA2NDkwODcyfSx7IngiOjEzNy4wNjI1LCJ5Ijo2NX0seyJ4IjoxNjQuNDY4NzUsInkiOjY1fV0=" marker-start="url(#mermaid-1789838744996_flowchart-v2-pointStart)" marker-end="url(#mermaid-1789838744996_flowchart-v2-pointEnd)"></path><path d="M114.801,205.303L118.511,209.252C122.222,213.202,129.642,221.101,136.852,225.05C144.063,229,151.063,229,154.563,229L158.063,229" id="L_A_C_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_C_0" data-points="W3sieCI6MTEyLjA2MjUsInkiOjIwMi4zODc0MjM5MzUwOTEyOH0seyJ4IjoxMzcuMDYyNSwieSI6MjI5fSx7IngiOjE2Mi4wNjI1LCJ5IjoyMjl9XQ==" marker-start="url(#mermaid-1789838744996_flowchart-v2-pointStart)" marker-end="url(#mermaid-1789838744996_flowchart-v2-pointEnd)"></path><path d="M346.078,65L349.979,65C353.88,65,361.682,65,372.591,68.846C383.501,72.692,397.517,80.384,404.525,84.23L411.533,88.076" id="L_B_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_D_0" data-points="W3sieCI6MzQyLjA3ODEyNSwieSI6NjV9LHsieCI6MzY5LjQ4NDM3NSwieSI6NjV9LHsieCI6NDE1LjAzOTgyNDY5NTEyMiwieSI6OTB9XQ==" marker-start="url(#mermaid-1789838744996_flowchart-v2-pointStart)" marker-end="url(#mermaid-1789838744996_flowchart-v2-pointEnd)"></path><path d="M348.484,229L351.984,229C355.484,229,362.484,229,372.993,225.154C383.501,221.308,397.517,213.616,404.525,209.77L411.533,205.924" id="L_C_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_C_D_0" data-points="W3sieCI6MzQ0LjQ4NDM3NSwieSI6MjI5fSx7IngiOjM2OS40ODQzNzUsInkiOjIyOX0seyJ4Ijo0MTUuMDM5ODI0Njk1MTIyLCJ5IjoyMDR9XQ==" marker-start="url(#mermaid-1789838744996_flowchart-v2-pointStart)" marker-end="url(#mermaid-1789838744996_flowchart-v2-pointEnd)"></path></g><g class="edgeLabels"><g class="edgeLabel"><g class="label" data-id="L_A_B_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_A_C_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_B_D_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_C_D_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g></g><g class="nodes"><a href="#sec-doy" class="mermaid-link no-external"><g class="node default" id="flowchart-A-0" transform="translate(60.03125, 147)"><rect class="basic label-container" style="" x="-52.03125" y="-57" width="104.0625" height="114"></rect><g class="label" style="" transform="translate(-22.03125, -42)"><rect></rect><foreignobject width="44.0625" height="84">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

pid<br>306
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-dow" class="mermaid-link no-external"><g class="node default" id="flowchart-B-1" transform="translate(253.2734375, 65)"><rect class="basic label-container" style="" x="-88.8046875" y="-57" width="177.609375" height="114"></rect><g class="label" style="" transform="translate(-58.8046875, -42)"><rect></rect><foreignobject width="117.609375" height="84">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

bow+dow<br>302+4
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-dom" class="mermaid-link no-external"><g class="node default" id="flowchart-C-3" transform="translate(253.2734375, 229)"><rect class="basic label-container" style="" x="-91.2109375" y="-57" width="182.421875" height="114"></rect><g class="label" style="" transform="translate(-61.2109375, -42)"><rect></rect><foreignobject width="122.421875" height="84">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

bom+dom<br>305+01
</p>

</span>

</div>

</foreignobject></g></g></a><a href="#sec-mud" class="mermaid-link no-external"><g class="node default" id="flowchart-D-5" transform="translate(518.90625, 147)"><rect class="basic label-container" style="" x="-124.421875" y="-57" width="248.84375" height="114"></rect><g class="label" style="" transform="translate(-94.421875, -42)"><rect></rect><foreignobject width="188.84375" height="84">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

mud+dom+dow<br>301+01+4
</p>

</span>

</div>

</foreignobject></g></g></a></g></g></g>
</svg>

By allowing <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> and
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> dates to be exempt from the date
expansion rule, <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> facilitates the comparison
of <a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> dates to
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> or
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
[week
dates](https://en.wikipedia.org/wiki/ISO_week_date#:~:text=a%20leap%20week%20calendar%20system%20that%20is%20part%20of%20the%20ISO%208601%20date%20and%20time%20standard%20issued%20by%20the%20International%20Organization%20for%20Standardization):
1970-W01-4, <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> dates to
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> or
<a href="#iso" class="tool" data-bs-toggle="tooltip"
data-bs-title="International Organization for Standardization">ISO</a>
[month
dates](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates:~:text=Calendar%20dates-,YYYY%2DMM%2DDD,YYYY%2DMM,-%28but%20not):
1970-01-01, <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a>+<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a> to “[Hypertext Markup
Language](https://en.wikipedia.org/wiki/HTML#:~:text=the%20standard%20markup%20language%5Ba%5D%20for%20documents%20designed%20to%20be%20displayed%20in%20a%20web%20browser)”
(<span class="tool" data-bs-toggle="tooltip"
data-bs-title="Hypertext Markup Language">HTML</span>) [yearless
dates](https://html.spec.whatwg.org/dev/common-microsyntaxes.html#yearless-dates:~:text=A%20yearless%20date%20consists%20of%20a%20Gregorian%20month%20and%20a%20day%20within%20that%20month%2C%20but%20with%20no%20associated%20year):
01-01, and <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> or
<a href="#woy" class="tool" data-bs-toggle="tooltip"
data-bs-title="week of year">Woy</a> dates to
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a>+<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>+<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>:
<span class="color69by100">1969</span>+<span class="color301by365">301</span>+<span class="color0">01</span>+<span class="color4by7">4</span>.

From a [network
science](https://en.wikipedia.org/wiki/Network_science#:~:text=an%20academic%20field%20which%20studies%20complex%20networks)
perspective, <a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> dates can be viewed
as
[hubs](https://en.wikipedia.org/wiki/Hub_%28network_science%29#:~:text=a%20node%20with%20a%20number%20of%20links%20that%20greatly%20exceeds%20the%20average)
that provide access to
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a> and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> directly,
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a>, and
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> via
simplification, and <a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> per
<a href="#eq-mud2moy" class="quarto-xref">Equation 41</a> below. Instead
of adding 7 to <a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> as in
<a href="#eq-mud2moy" class="quarto-xref">Equation 41</a>, we can sum
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> with
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a> to get
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> for
<a href="#eq-bom2moy" class="quarto-xref">Equation 42</a>. Either
approach is easier than obtaining
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="months of year">🝱oy</a> from
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> using
<a href="#eq-pid2moy" class="quarto-xref">Equation 34</a>.

<div id="equationgroup19" class="equationgroup">

<span id="eq-mud2moy">
$$
\text{🝱oy} = \left\lfloor\dfrac{\text{mud+7}}{30}\right\rfloor
 \qquad(41)$$
</span> <span id="eq-bom2moy">
$$
\text{🝱oy} = \left\lfloor\dfrac{\text{bo🝱}}{30}\right\rfloor
 \qquad(42)$$
</span>

</div>

The line chart below shows how
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a>,
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of month">bo🝱</a>,
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit differences">mud</a>,
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a>, and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> change over the course of a
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year. Whereas
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of year">doy</a> increase linearly, the others look
like
[step](https://en.wikipedia.org/wiki/Step_function#:~:text=a%20finite%20linear%20combination%20of%20indicator%20functions%20of%20intervals)
or
[sawtooth](https://en.wikipedia.org/wiki/Sawtooth_wave#:~:text=named%20based%20on%20its%20resemblance%20to%20the%20teeth%20of%20a%20plain%2Dtoothed%20saw%20with%20a%20zero%20rake%20angle)
[piecewise linear
functions](https://en.wikipedia.org/wiki/Piecewise_linear_function#Examples:~:text=other%20examples%20of-,piecewise%20linear%20functions,-%3A).
Changing the <a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of year">boy</a><a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> with the input beneath the plot
shifts <a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of week">boW</a>,
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit differences">mud</a>, and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a>, but does not affect
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> to
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> conversion:
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> =
⌊(<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> + 7) / 30⌋.

``` {ojs}
//| echo: false
//| label: mudplot
//| className: linechart
Plot.plot({
  width: 900,
  height: 500,
  marginBottom: 41,
  marginTop: 1,
  style: {
    fontSize: "18px",
    fontFamily: "Alchemy, system-ui, sans-serif",
    fontFamily: "Alchemy, system-ui, sans-serif",
    fontFamily: "Alchemy, system-ui, sans-serif"
  },
  x: {
    label: "Day of year",
    domain: [0, 365]
  },
  y: {
    label: null
  },
  color: {
    domain: ["doy", "boW", "bo🝱", "do🝱", "doW", "mud"],
    range: ["#2ca02c", "#d62728", "#1f77b4", "#9467bd", "#ff7f0e", "#8c564b"],
    legend: true,
    className: "lineplotlegend"
  },
  marks: [
    Plot.ruleX(
    doy,
    Plot.pointerX({
      x: x => x,
      strokeOpacity: 0.5,
      strokeWidth: 1
    })
    ),
    Plot.tip(doy, Plot.pointerX({
      x: x => x,
      y: x => x < 200 ? 360 : x < 300 ? 30 : 100,
      title: x => [
        `doy: ${doy[x]}`,
        `boW: ${bow[x]}`,
        `bo🝱: ${bom[x]}`,
        `mud: ${mud[x]}`,
        `do🝱: ${dom[x]}`,
        `doW: ${dow[x]}`
      ].join("\n")
    })),
    Plot.line(doy, {
      x: x => x,
      y: x => doy[x],
      stroke: () => "doy",
      strokeWidth: 3
    }),
    Plot.line(doy, {
      x: x => x,
      y: x => bow[x],
      stroke: () => "boW",
      strokeWidth: 3
    }),
    Plot.line(doy, {
      x: x => x,
      y: x => bom[x],
      stroke: () => "bo🝱",
      strokeWidth: 3
    }),
    Plot.line(doy, {
      x: x => x,
      y: x => mud[x],
      stroke: () => "mud",
      strokeWidth: 3
    }),
    Plot.line(doy, {
      x: x => x,
      y: x => dom[x],
      stroke: () => "do🝱",
      strokeWidth: 3
    }),
    Plot.line(doy, {
      x: x => x,
      y: x => dow[x],
      stroke: () => "doW",
      strokeWidth: 3
    }),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => doy[x],
      fill: () => "doy",
      r: 6
    })),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => bow[x],
      fill: () => "boW",
      r: 6
    })),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => bom[x],
      fill: () => "bo🝱",
      r: 6
    })),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => mud[x],
      fill: () => "mud",
      r: 6
    })),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => dom[x],
      fill: () => "do🝱",
      r: 6
    })),
    Plot.dot(doy, Plot.pointerX({
      x: x => x,
      y: x => dow[x],
      fill: () => "doW",
      r: 6
    })),
  ]
})
```

<span class="radiotitle">First <span class="tool"
data-bs-toggle="tooltip" data-bs-title="day of week">doW</span> of the
Decalendar year</span>

``` {ojs}
//| echo: false
//| label: mudradio
//| className: radiobuttons
viewof mudInput = Inputs.radio(
  new Map([["Sun", 0], ["Mon", 1], ["Tue", 2], ["Wed", 3], ["Thu", 4], ["Fri", 5], ["Sat", 6]]),
  {value: 0}
  )
```

After we turn a <a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> into a
<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a>, we can find the zero-based index
of its corresponding Gregorian calendar season:
⌊<a href="#moy" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of year">🝱oy</a> / 3⌋. Even though a month is about
as long as a
[lunation](https://en.wikipedia.org/wiki/Lunar_month#Synodic_month:~:text=the%20average%20period%20of%20the%20Moon%27s%20orbit%20with%20respect%20to%20the%20line%20joining%20the%20Sun%20and%20Earth)
and a week is almost as long as one of the four major [lunar
phases](https://en.wikipedia.org/wiki/Lunar_phase#:~:text=the%20new%20moon%2C%20the%20first%20quarter%2C%20the%20full%20moon%2C%20and%20the%20last%20quarter),
Gregorian calendar months and weeks are misaligned with the lunar cycle
and therefore cannot estimate
[moonlight](https://en.wikipedia.org/wiki/Moonlight#:~:text=light%20from%20the%20surface%20of%20the%20Moon%2C%20consisting%20mostly%20of%20reflected%20sunlight%2C%20and%20some%20earthlight)
levels.

# Day of bimester (doB)

We can get a sense of how much of the surface of the Moon🌙is
illuminated by expanding a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a “beginning
of bimester” (<a href="#bob" id="beginningofbimester" class="tool"
data-bs-toggle="tooltip" data-bs-title="beginning of bimester">boB</a>)
and “day of bimester”
(<a href="#dob" id="dayofbimester" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a>) instead of a
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a> and
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, a
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a> and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>, or a
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a>,
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of month">do🝱</a>, and
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. A
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> common bimester is 59
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> long, which is roughly a tenth of a percent
shorter than two lunations: 59.0612 = 2 ×
[29.5306](https://en.wikipedia.org/wiki/Lunar_calendar#cite_note-ESAA-2:~:text=synodic%20month%20as-,29.53059%20days,-or%2029%20days).

To obtain a <a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a>,
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> employs an algorithm based
on the
[`from_days`](https://github.com/HowardHinnant/date/blob/7875f43aa9288d176191c83e8284d61acdd5ab7c/include/date/islamic.h#L2252)
[method](https://en.wikipedia.org/wiki/Method_%28computer_programming%29#:~:text=a%20procedure%20associated%20with%20an%20object)
of the `year_month_day`
[class](https://en.wikipedia.org/wiki/Class_%28programming%29#:~:text=a%20syntactic%20entity%20structure%20used%20to%20create%20objects)
in the [`islamic.h`](https://howardhinnant.github.io/date/islamic)
[library](https://en.wikipedia.org/wiki/Library_%28computing%29#:~:text=a%20collection%20of%20resources%20that%20can%20be%20used%20during%20software%20development)
created by [Howard Hinnant](https://howardhinnant.github.io) (2021+185).
Equations <a href="#eq-dot" class="quarto-xref">43</a>,
<a href="#eq-yot" class="quarto-xref">44</a>,
<a href="#eq-leapcount" class="quarto-xref">45</a>,
<a href="#eq-lunarpid" class="quarto-xref">46</a>, and
<a href="#eq-dob" class="quarto-xref">47</a> below produce a “day of
[tricennium](https://en.wiktionary.org/wiki/tricennium#:~:text=A%20period%20of%20thirty%20years)”
(<a href="#dot" id="dayoftricennium" class="tool"
data-bs-toggle="tooltip" data-bs-title="day of tricennium">doﾵ</a>), a
“year of tricennium” (<a href="#yot" id="yearoftricennium" class="tool"
data-bs-toggle="tooltip" data-bs-title="year of tricennium">yoﾵ</a>),
and the lunar year version of a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> along the way to
transforming a <a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of era">doe</a> into a
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a>.

<div id="equationgroup20" class="equationgroup">

<span id="eq-dot">
$$
\text{doﾵ} = (\text{doe} + 8) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 10631
 \qquad(43)$$
</span>

<span id="eq-yot">
$$
\text{yoﾵ} = \left\lfloor\dfrac{30\times\text{doﾵ}+15}{10631}\right\rfloor
 \qquad(44)$$
</span>

<span id="eq-leapcount">
$$
\text{leapcount} = \left\lfloor\dfrac{11\times\text{yoﾵ} + 14}{30}\right\rfloor
 \qquad(45)$$
</span>

<span id="eq-lunarpid">
lunarpid = doﾵ − 354 × yoﾵ − leapcount   (46)
</span>

<span id="eq-dob">
$$
\text{doB} = \text{lunarpid} - 59 \times \left\lfloor\dfrac{5\times\text{lunarpid} + 5}{296}\right\rfloor
 \qquad(47)$$
</span>

</div>

<div class="panel-tabset" data-group="language">

### Julia

``` julia
function dob(doe)
    dot = mod(doe + 8, 10631)
    yot = (30 * dot + 15) ÷ 10631
    lunarpid = dot - 354 * yot - (11 * yot + 14) ÷ 30
    return lunarpid - 59 * ((5 * lunarpid + 5) ÷ 296)
end
```

    dob (generic function with 1 method)

``` julia
dob(719468)
```

    53

### Observable JavaScript

``` {ojs}
function dob(doe) {
  const dot = (doe + 8) % 10631;
  const yot = Math.floor((30 * dot + 15) / 10631);
  const lunarpid = dot - 354 * yot - Math.floor((11 * yot + 14) / 30);
  return lunarpid - 59 * Math.floor((5 * lunarpid + 5) / 296);
}
dob(719468)
```

### Python

``` python
def dob(doe):
    dot = (doe + 8) % 10631
    yot = (30 * dot + 15) // 10631
    lunarpid = dot - 354 * yot - (11 * yot + 14) // 30
    return lunarpid - 59 * ((5 * lunarpid + 5) // 296)
dob(719468)
```

    53

### R

``` r
dob <- function(doe) {
  dot <- (doe + 8) %% 10631
  yot <- (30 * dot + 15) %/% 10631
  lunarpid <- dot - 354 * yot - (11 * yot + 14) %/% 30
  lunarpid - 59 * ((5 * lunarpid + 5) %/% 296)
}
dob(719468)
```

    [1] 53

</div>

The 10631 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> of a tricennium can be grouped into 30 lunar
years (of which 19 are common years and 11 are leap years), 180
bimesters (of which 169 are common bimesters and 11 are leap bimesters),
or 360 lunar months (of which 169 are short months and 191 are long
months): 10631 = 19 × 354 + 11 × 355 = 169 × 59 + 11 × 60 = 169 × 29 +
191 × 30.

Given that a common bimester is slightly shorter than 2 lunations, lunar
phases and <a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">doB</a> slowly drift apart over the 2
or 3 lunar years in between lunar leap days
(<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a>
<span class="color59by60">59</span>). Nevertheless, we should typically
observe a new🌑moon on
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a> <span class="color0">0</span>
and <span class="color30by59">30</span>, first quarter🌓moon on
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a>
<span class="color07by59">7</span> and
<span class="color37by59">37</span>, full🌕moon on
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a>
<span class="color14by59">14</span> and
<span class="color44by59">44</span>, and last quarter🌗moon on
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</span>
<span class="color22by59">22</span> and
<span class="color52by59">52</span>.

According to the current Zone <span class="color0">0</span>
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a>+<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a>
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date:
${decYearColor()}<span class="mono">${decBobSign}</span>${decBobColor()}<span class="mono">+</span>${decDobColor()},
the current bimester began ${decDobColor()} ${decDobDays} ago on Day
<span class="mono">${decBobSign1}</span>${decBobColor()}. A common
bimester is made up of
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a> <span class="color0">0</span>
to <span class="color58by59">58</span> and can be divided into a lunar
long month followed by a lunar short month: 30 + 29 = 59. A leap
bimester is composed of
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">DoB</a> <span class="color0">0</span>
to <span class="color59by60">59</span> and can be split into 2 lunar
long months: 2 × 30 = 60.

Each moon diagram in the [small
multiple](https://en.wikipedia.org/wiki/Small_multiple#:~:text=a%20series%20of%20similar%20graphs%20or%20charts%20using%20the%20same%20scale%20and%20axes)
grid below has a <a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a> above it. When the “Layout”
radio input beneath the grid is set to “Lunar”, the grid portrays a
lunar year, its rows depict lunar months, its row labels are zero-based
lunar <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a>, and each of its
columns contains <a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">doB</a> that have identical final
digits and moon diagrams that represent the same lunar phase.

When we instead set the “Layout” radio input to “Solar”, the values
above the moon diagrams are still
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">doB</a>, but the grid depicts a solar
year, its rows are Gregorian calendar months, its row labels are
zero-based solar <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a>, and its columns
group days by <a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of week">doW</a>. Use the “Year” [number
input](https://github.com/observablehq/inputs/blob/main/README.md#inputsnumberextent-options)
to see how the lunation patterns of the two layouts change over time.

<div id="moonobservable">

``` {ojs}
//| echo: false
//| label: mooninputs
//| class: astroinputs
viewof moonyear = Inputs.number({
  label: "Year",
  value: +new URLSearchParams(new URL(document.baseURI).search).get("year") || new Date().getUTCFullYear(),
  step: 1
})
viewof moonlayo = Inputs.radio(new Map([["Lunar", true], ["Solar", false]]), {label: "Layout", value: true})
```

``` {ojs}
//| echo: false
//| label: moonplot
//| className: astroplot
Plot.plot({
  aspectRatio: moonlayo ? 0.75 : 0.6,
  marginLeft: 90,
  marginRight: moonlayo * 30,
  width: 1152,
  style: `
    margin: 0 -14px;
    background: #111;
    color: #fff;
    max-width: none;
    font-family: monospace;
    width: calc(100% + 28px);
  `,
  x: moonlayo
    ? {domain: d3.range(30), axis: null}
    : {domain: d3.range(1, 40), axis: null},
  y: moonlayo
    ? {domain: d3.range(12)}
    : {domain: d3.range(12).map(m => (m + 2) % 12)},
  length: {type: "identity"},
  marks: (({data, x, y, r, hemisphere, projection}) => [
    Plot.axisY({
      textAnchor: "start",
      tickSize: 0,
      dx: -50,
      fontSize: 26,
      tickFormat: d => moonlayo ? decRows[d] : moonNums[d]
    }),
    Plot.dot(data, {x, y, r, fill: "#333"}),
    Plot.text(data, {
      x,
      y,
      r,
      text: d => unix2dob(d.getTime()),
      dy: -r - 9,
      fontSize: 19
    }),
    Plot.vector(data, {
      x,
      y,
      length(d) {
        const noon = d3.utcHour.offset(d, 12);
        const illum = suncalc.getMoonIllumination(noon);
        return 180 - illum.phase * 360;
      },
      shape: {
        draw(context, length) {
          projection.rotate([length, 0]).scale(r);
          const path = d3.geoPath(projection, context);
          path(hemisphere);
        }
      },
      anchor: "start",
      fill: "currentColor"
    })
  ])({
    data: (() => {
      const start = Date.UTC(moonyear, 2, 1);
      return d3.utcDays(start, Date.UTC(moonyear + 1, 2, 1));
    })(),
    x(d) {
      if (!moonlayo) {
        const start = d3.utcMonth(d);
        const offset = start.getUTCDay() || 7;
        return d.getUTCDate() + offset;
      }
      const dob = unix2dobSort(d.getTime());
      // Leap day (354) goes after 353.
      if (dob === 354) return 29;
      const day = dob % 59;
      return day < 30 ? day : day - 30;
    },
    y(d) {
      if (!moonlayo) return d.getUTCMonth();
      const dob = unix2dobSort(d.getTime());
      // Leap day stays on the final row.
      if (dob === 354) return 11;
      const bimester = Math.floor(dob / 59);
      const day = dob % 59;
      return bimester * 2 + (day >= 30);
    },
    r: moonlayo ? 13 : 12,
    hemisphere: d3.geoCircle()(),
    projection: d3.geoOrthographic().translate([0, 0])

  })
})
```

</div>

Unsurprisingly, the “Lunar” layout changes very little from one lunar
year to the next and the “Solar” layout varies wildly across solar
years. To be fair, we would also see wild variation in the lunation
pattern if the “Solar” layout used
<a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a> instead of
<a href="#dow" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of week">doW</a> and
<a href="#x" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of ten days">X</a> instead of Gregorian calendar
months. All solar calendar units are entirely out of step with the lunar
phases.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates in the
year+<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a>+<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a> format allow us to track the
lunar phases and then sum the
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a> and
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a> to identify dates using
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a>, identify seasons
using <a href="#baekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="groups of one hundred days">C</a>, gauge progress through
the seasons using
<a href="#dobaekil" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of hect">doC</a>, or classify days as work or rest
days using <a href="#dox" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of dek">doX</a>. Just as we can split a solar common
year into 73 <a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>, we can also divide a bimester into 12
“pentadays of bimester”
(<a href="#pob" id="pentadayofbimester" class="tool"
data-bs-toggle="tooltip" data-bs-title="pentadays of bimester">PoB</a>).

<div id="equationgroup21" class="equationgroup">

<span id="eq-pob">
$$\text{PoB} = \left\lfloor\dfrac{\text{doB}}{5}\right\rfloor \qquad(48)$$
</span>

</div>

In general, the moon goes from new moon to waxing crescent in
<a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color0">0</span> and <span class="color30by59">6</span>,
from waxing crescent to waxing gibbous in
<a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color05by59">1</span> and
<span class="color35by59">7</span>, from waxing gibbous to full moon in
<a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color10by59">2</span> and
<span class="color40by59">8</span>, from full moon to waning gibbous in
<a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color15by59">3</span> and
<span class="color45by59">9</span>, from waning gibbous to waning
crescent in <a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color20by59">4</span> and
<span class="color50by59">10</span>, and finally from waning crescent to
new moon in <a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color25by59">5</span> and
<span class="color55by59">11</span>.

The first quarter moon occurs around the middle of
<a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color05by59">1</span> and
<span class="color35by59">7</span>, while the last quarter moon appears
near the center of <a href="#pob" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays of bimester">PoB</a>
<span class="color20by59">4</span> and
<span class="color50by59">10</span>. Solar common years, lunar leap
years, lunar long months, and <span class="tool"
data-bs-toggle="tooltip" data-bs-title="groups of ten days">X</span> can
be divided evenly into
<a href="#p" class="tool" data-bs-toggle="tooltip"
data-bs-title="pentadays">⬠</a>. Solar leap years, lunar common years,
lunar short months, and common bimesters are all only 1 day off from
being evenly divisible by 5.

# Lunar year length (lyl)

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> lunar years and months are
based on the [Lunar
Hijri](https://en.wikipedia.org/wiki/Islamic_calendar#:~:text=a%20lunar%20calendar%20consisting%20of%2012%20lunar%20months%20in%20a%20year%20of%20354%20or%20355%20days)
calendar. Whereas Lunar Hijri calendar dates consist of lunar years,
months, and <a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a>, the analogous
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> dates comprise solar years,
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginnings of bimester">boB</a>, and
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">doB</a>. It is easier to calculate the
<a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> for a solar year, which is called a
“solar year length” (<a href="#syl" id="solaryearlength" class="tool"
data-bs-toggle="tooltip" data-bs-title="solar year length">syl</a>),
than the <a href="#eoy" class="tool" data-bs-toggle="tooltip"
data-bs-title="end of year">eoy</a> of a lunar year, which is called a
“lunar year length” (<a href="#lyl" id="lunaryearlength" class="tool"
data-bs-toggle="tooltip" data-bs-title="lunar year length">lyl</a>).

<div id="equationgroup22" class="equationgroup">

<span id="eq-lunarleap">
$$
\text{lunarleap} = \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}(11 \times \text{yoﾵ} + 14) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 30 \ge 19\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(49)$$
</span>

<span id="eq-leap2lyl">
lyl = 354 + lunarleap   (50)
</span>

<span id="eq-lunardif">
lyl = lunarpid − lunarnid   (51)
</span>

</div>

Instead of Equations <a href="#eq-lunarleap" class="quarto-xref">49</a>
and <a href="#eq-leap2lyl" class="quarto-xref">50</a>, we can obtain the
<a href="#lyl" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar year length">lyl</a> by plugging the lunar
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> into
<a href="#eq-lunardif" class="quarto-xref">Equation 51</a>, which is
similar to <a href="#eq-nid" class="quarto-xref">Equation 2</a>. We can
also use lunar <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer days of year">pid</a> to find zero-based
indexes for bimesters via
<a href="#eq-bimester" class="quarto-xref">Equation 52</a> or for lunar
months via <a href="#eq-lunarmonth" class="quarto-xref">Equation 53</a>
below. Unlike lunar <a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> and
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer day of year">nid</a> pairs, bimester and
lunar month indexes cannot be used to obtain
<a href="#lyl" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar year lengths">lyl</a>.

<div id="equationgroup23" class="equationgroup">

<span id="eq-bimester">
$$
\text{bimester} = \left\lfloor\dfrac{5\times\text{lunarpid} + 5}{296}\right\rfloor
 \qquad(52)$$
</span>

<span id="eq-lunarmonth">
$$
\text{lunarmonth} = \left\lfloor\dfrac{11\times\text{lunarpid} + 5}{325}\right\rfloor
 \qquad(53)$$
</span>

<span id="eq-month2bimester">
$$
\text{bimester} = \left\lfloor\dfrac{\text{lunarmonth}}{2}\right\rfloor
 \qquad(54)$$
</span>

<span id="eq-bimester2month">
$$
\text{lunarmonth} = 2\times\text{bimester} + \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doB} \ge 30\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(55)$$
</span>

</div>

Lunar Month 11, the second lunar month of Bimester 5 and the final lunar
month of the lunar year, has 30
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in lunar leap years and 29
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> in lunar common years, whereas any other
lunar month has 30 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> if its index is even or 29
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> if its index is odd. The lunar
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> of the first day of
Lunar Month 11 is 325. The length of Lunar Month 11 is 325 less than the
<a href="#lyl" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar year length">lyl</a>.

# Lunar intercalation difference (lid)

Unlike lunar months, bimesters maintain a constant length for 2 × 354 −
59 = 649 or 3 × 354 − 59 = 1003
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>. To indicate when the bimester length will
change, <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> provides “lunar
intercalation differences”
(<a href="#lid" id="lunarintercalationdifference" class="tool"
data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a>), which are like
lunar <a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a> that reset after
the end of a lunar leap year rather than after any lunar year. In lunar
leap years, <a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a> and lunar
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a> are equal.

In between lunar leap years,
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a> range from -1063
or -709 to -356. In lunar leap years,
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a> and lunar
<a href="#nid" class="tool" data-bs-toggle="tooltip"
data-bs-title="negative integer days of year">nid</a> range from -355 to
-1. Bimester length changes from 59 to 60 when the
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation difference">lid</a> reaches -60. We
can use Equations <a href="#eq-dot" class="quarto-xref">43</a>,
<a href="#eq-yot" class="quarto-xref">44</a>,
<a href="#eq-leapcount" class="quarto-xref">45</a>, and
<a href="#eq-lid" class="quarto-xref">56</a> to turn
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> into
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a>. A
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation difference">lid</a> date consists of
a <a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation difference">lid</a> preceded by the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> of the day after a
lunar leap day: ${decDob59yColor}+${decDob59dColor}−${decLidColor}.

<div id="equationgroup24" class="equationgroup">

<span id="eq-lid">
$$
\text{lid} = \text{doﾵ} - \text{leapcount} - 354\times\left\lfloor\dfrac{30\times\text{leapcount} + 15}{11}\right\rfloor - 355
 \qquad(56)$$
</span>

<span id="eq-lid2lyl">
$$
\text{lyl} = 355 - \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{lid} \< -355\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}  \qquad(57)$$
</span>

</div>

Tracking lunar phases is a great example of how
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date expansion allows
Decalendar to do things that the Gregorian calendar cannot. Even without
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date expansion, Decalendar
is objectively better than the Gregorian calendar in every way, but what
really sets Decalendar apart from other calendars is the seemingly
limitless flexibility of
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> date expansion.

# Spin orbit interval (soi)

“The sky is the limit” is an understatement, because Decalendar can be
adapted for people living on the Moon and other celestial bodies. Rather
than days, lunar inhabitants would be best served by “spin orbit
intervals” (<a href="#soi" id="spinorbitinterval" class="tool"
data-bs-toggle="tooltip" data-bs-title="spin orbit intervals">soi</a>),
which are the inverse of the difference in the
[sidereal](https://en.wikipedia.org/wiki/Sidereal#:~:text=Sidereal%2C%20meaning%20%22-,of%20the%20stars,-%22%2C%20may%20refer%20to)
frequencies of a
[spin](https://en.wikipedia.org/wiki/Earth%27s_rotation#:~:text=the%20rotation%20of%20planet%20Earth%20around%20its%20own%20axis)
of the Earth on its axis and an
[orbit](https://en.wikipedia.org/wiki/Orbit_of_the_Moon#:~:text=the%20Sun.%20It-,orbits%20Earth,-in%20the%20prograde)
of the Moon around the Earth.

<div id="equationgroup25" class="equationgroup">

<span id="eq-soi">
$$
\dfrac{1}{1/\href{https://en.wikipedia.org/wiki/Day#:~:text=4.09%20seconds%28%2C%20or-,0.99726968,-of%20a%20solar}{0.99726968}-1/\href{https://en.wikipedia.org/wiki/Lunar_month#:~:text=stars%20%28Latin:%20sidera%29:-,27.321661,-days%20%2827%20d%29}{27.321661}} = 1.03505011
 \qquad(58)$$
</span>

</div>

The number of <a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> per mean [tropical
year](https://en.wikipedia.org/wiki/Tropical_year#:~:text=the%20time%20that%20the%20Sun%20takes%20to%20return%20to%20the%20same%20position%20in%20the%20sky)
is
[365.2421897](https://en.wikipedia.org/wiki/Tropical_year#:~:text=1%2C%202000%2C%20was-,365.2421897,-or%20365%C2%A0ephemeris)
/ 1.03505011 = 352.87391999. We can match this quite closely by setting
the lunar Decalendar (Decalunar)
<a href="#syl" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar year length">syl</a> to 352
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> if the year is evenly
divisible by 8 and to 353
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> otherwise: 7 / 8 −
0.87391999 = 0.00108001 ≈ 1 / 926. For greater precision, the Decalunar
<a href="#syl" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar year length">syl</a> could be calculated as in
<a href="#eq-lunarsyl" class="quarto-xref">Equation 59</a>.

<div id="equationgroup26" class="equationgroup">

<span id="eq-lunarsyl">
$$
353 - \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{y} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 8 = 0 \href{https://en.wikipedia.org/wiki/Logical_disjunction}{\lor} \text{y} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 926 = 463
\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(59)$$
</span>

</div>

The Decalunar epoch should be a new moon that occurs close to midnight
on <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="day">d</a><span class="color0">0</span> so that the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> and the
“<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit interval">soi</a> of year”
(<a href="#soy" id="soiofyear" class="tool" data-bs-toggle="tooltip"
data-bs-title="soi of year">soy</a>) would have a common origin and
therefore be easier to compare. The initial Decalunar epoch is the
<a href="#boy" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of year">boy</a> of
<span class="color76by100">1976</span>, the year of the [last lunar
probe](https://en.wikipedia.org/wiki/List_of_lunar_probes#:~:text=Lunar%20exploration%20%281959%E2%80%93-,1976,-%29)
of the [Space
Race](https://en.wikipedia.org/wiki/Space_Race#:~:text=a%2020th%2Dcentury%20competition%20between%20the%20Cold%20War%20rivals%2C%20the%20United%20States%20and%20the%20Soviet%20Union%2C%20to%20achieve%20superior%20spaceflight%20capability),
but a later epoch should be chosen once the Moon is permanently
inhabited.

In Decalunar, a lunar leap year is 343
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> instead of 355
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, a lunar common year is 342
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> rather than 354
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, a bimester is 57
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> in lieu of 59
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, a short month is 28
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> as opposed to 29
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, and a long month is 29
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a> instead of 30
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>. Decalunar monitors lunations by expanding a
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a> and
“<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit interval">soi</a> of bimester”
(<a href="#sob" id="soiofbimester" class="tool" data-bs-toggle="tooltip"
data-bs-title="soi of bimester">soB</a>) rather than a
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a> and
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a>.

A Decalunar lunar common year can be split evenly into 6 bimesters or 3
[quadrimesters](https://en.wiktionary.org/wiki/quadrimester#:~:text=A%20period%20of%20four%20months%20or%20about%20four%20months):
342 = 6 × 57 = 3 × 114. Decalendar and Decalunar can follow the same
lunar leap year pattern because the fractional part of 12 [synodic
months](https://en.wikipedia.org/wiki/Lunar_month#Synodic_month:~:text=the%20average%20period%20of%20the%20Moon%27s%20orbit%20with%20respect%20to%20the%20line%20joining%20the%20Sun%20and%20Earth)
is nearly identical for days and
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit intervals">soi</a>:
[29.53059](https://en.wikipedia.org/wiki/Lunar_month#Synodic_month:~:text=synodic%20month%29%20is-,29.53059%20days,-or%2029%20d)
× 12
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
1 ≈ 354.367
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
1 ≈ 354.367 / 1.03505
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
1 ≈ 342.367
[<span class="hyphen">−⌊</span>](https://en.wikipedia.org/wiki/Modulo#:~:text=returns%20the%20remainder)
1.

Decalunar relies on the same
<a href="#syl" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar year length">syl</a> as Decalendar for precise
timekeeping over long periods, and therefore can adapt whenever the
<a href="#lyl" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar year length">lyl</a> diverges from observed
lunations. According to Equations
<a href="#eq-sob" class="quarto-xref">60</a> and
<a href="#eq-bobplusdob" class="quarto-xref">61</a>, we can move a day
or two between the <a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a> and
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of bimester">doB</a> or a
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit interval">soi</a> or two between the
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a> and
<a href="#sob" class="tool" data-bs-toggle="tooltip"
data-bs-title="soi of bimester">soB</a> to better match lunar
observations without affecting the
<a href="#doy" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of year">doy</a> or
<a href="#soy" class="tool" data-bs-toggle="tooltip"
data-bs-title="soi of year">soy</a>.

<div id="equationgroup27" class="equationgroup">

<span id="eq-sob">
soy = boB<sub>s</sub> + soB   (60)
</span>

<span id="eq-bobplusdob">
doy = boB<sub>d</sub> + doB   (61)
</span>

</div>

# Decarean year length

Serendipitously, Earth and Mars rotate on their respective axes almost
at the same rate. A Martian
[sol](https://en.wikipedia.org/wiki/Mars_sol#:~:text=for%20sun%29%20is-,a%20solar%20day%20on%20Mars,-%3B%20that%20is%2C%20a)
is
[1.02749125](https://en.wikipedia.org/wiki/Mars_sol#:~:text=1.02749125%20Earth%20days)
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, which is about 0.76% of a day less than a
<a href="#soi" class="tool" data-bs-toggle="tooltip"
data-bs-title="spin orbit interval">soi</a>. The Martian variant of
Decalendar is called
Dec[arean](https://en.wikipedia.org/wiki/List_of_adjectivals_and_demonyms_of_astronomical_bodies#Planets:~:text=Martian%2C%20Martial%2C-,Arean,-%5B9%5D)
after
[Ares](https://en.wikipedia.org/wiki/Ares#:~:text=Greek%20god%20of%20war%20and%20courage),
one of the twelve Olympians and the god of war in Greek mythology.
Decarean leap years are determined by cycles of 22 years or 14709 sols.

In a Decarean cycle, there are 9 short years with 668 sols and 13 long
years with 669 sols. Years that are not evenly divisible by 2 always
have 669 sols, which is easy to remember because odd years have an odd
number of sols. There are also 2 even years with 669 sols every cycle
which are always 10 years apart within a cycle and 12 years apart
between cycles.

The Decarean epoch is 1953+084.41516515, matches the currently used
system for [numbering Martian
years](https://en.wikipedia.org/wiki/Timekeeping_on_Mars#Year_numbering:~:text=beginning%20May%2024%2C%201953),
has the same fractional part as the [Mars Sol Date
epoch](https://en.wikipedia.org/wiki/Timekeeping_on_Mars#Mars_Sol_Date:~:text=a%20running%20count%20of%20sols%20since%2029%20December%201873),
and coincides with the Martian [northward
equinox](https://en.wikipedia.org/wiki/Timekeeping_on_Mars#Definition_of_year_and_seasons:~:text=0-,northward%20equinox,-1%2C%202%2C%203),
but is otherwise
[arbitrary](https://en.wikipedia.org/wiki/Timekeeping_on_Mars#Year_numbering:~:text=the%20choice%20as-,%22arbitrary%22,-%2C%20the%20great%20dust).
I first designed Decarean with [Martian
colonization](https://en.wikipedia.org/wiki/Colonization_of_Mars#:~:text=establishing%20permanent%20human%20settlements%20on%20the%20planet%20Mars)
in mind, but now I believe humanity should concentrate on [robotic
spaceflight](https://en.wikipedia.org/wiki/Spaceflight#Uncrewed:~:text=without%20people%20on%20board).

As our technology improves, the cost of sending robots into space will
decrease and the return on investments into robotic missions will
increase. In contrast, [human
spaceflight](https://en.wikipedia.org/wiki/Human_spaceflight#:~:text=spaceflight%20with%20a%20crew%20or%20passengers%20aboard%20a%20spacecraft)
will remain expensive and limited by human anatomy and physiology. More
importantly, robots are much less likely than astronauts to [contaminate
Mars](https://en.wikipedia.org/wiki/Interplanetary_contamination#:~:text=It%20is%20thought%20that%20many,may%20have%20already%20been%20contaminated.)
with biological material from Earth.

We need to avoid contamination so as not to complicate the search for
[extraterrestrial
life](https://en.wikipedia.org/wiki/Extraterrestrial_life#:~:text=life%20that%20originates%20from%20another%20world%20rather%20than%20on%20Earth)
or traces thereof on Mars. Natural resources should only be collected
from Martian sites that can be confirmed to never have harbored
extraterrestrial life. We should first focus exclusively on exploration,
then can begin exploitation, but should refrain from colonization of
Mars.

# Venus

Even if we can prove without a doubt that Mars is and always has been
devoid of extraterrestrial life, we still should not invest resources
into enabling Mars to support human inhabitants, because those resources
are much better spent on
[terraforming](https://en.wikipedia.org/wiki/Terraforming_of_Venus#:~:text=transform%20Venus%20from%20a%20planet%20hostile%20to%20life%20to%20one%20that%20could%20sustainably%20host%20humans)
and then
[colonizing](https://en.wikipedia.org/wiki/Colonization_of_Venus#:~:text=establishing%20human%20settlements%20on%20the%20planet%20Venus)
Venus, the planet that is [most
similar](https://en.wikipedia.org/wiki/Venus#:~:text=similar%20to%20Earth%20in%20size%20and%20mass%20and%20is%20often%20described%20as%20Earth%27s%20%22sister%22%20or%20%22twin%22)
to Earth in size, mass, composition, and orbit.

Whereas Venus should be the focal point for colonization, the Moon and
its L1 and L2 [Lagrange
points](https://en.wikipedia.org/wiki/Lagrange_point#:~:text=points%20of%20equilibrium%20for%20small%2Dmass%20objects%20under%20the%20gravitational%20influence%20of%20two%20massive%20orbiting%20bodies)
will form the central hub for spaceflight. The proximity of the Moon
allows for efficient communication with Earth. At light speed, radio
signals can travel from Earth to the Moon in 1.24 to 1.41 seconds
(<a href="#s" id="second" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>), Venus in 132 to 907
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>, or Mars in 190 to 1390
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a>.

To put these numbers in context, the speed of light is around 7.195
[taur](https://en.wikipedia.org/wiki/Turn_(angle)#Tau_proposals:~:text=%E2%81%A0%20turn-,Circumference%20of%20a%20circle,-%F0%9D%90%B6)
(<a href="#c" id="taur" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a>) per
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="second">s</a>, the
[Equator](https://en.wikipedia.org/wiki/Equator#:~:text=the%20circle%20of%20latitude%20that%20divides%20Earth%20into%20the%20Northern%20and%20Southern%20Hemispheres)
is about 1 <a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a>, there are exactly 90000
<a href="#s" class="tool" data-bs-toggle="tooltip"
data-bs-title="seconds">s</a> or 86400 [International System of
Units](https://en.wikipedia.org/wiki/International_System_of_Units#:~:text=the%20world%27s%20most%20widely%20used%20system%20of%20measurement)
(<a href="#si" id="internationalsystemofunits" class="tool"
data-bs-toggle="tooltip"
data-bs-title="International System of Units">SI</a>) seconds in 1 day,
and the approximate distance from Earth ranges from 9 to 10
<a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a> for the Moon, 950 to 6525
<a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a> for Venus, 1365 to 10000
<a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a> for Mars, and 14700 to 24200
<a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a> for Jupiter.

Mars lies near the outer edge of the [habitable
zone](https://en.wikipedia.org/wiki/Habitable_zone#:~:text=the%20range%20of%20orbits%20around%20a%20star%20within%20which%20a%20planetary%20surface%20could%20potentially%20support%20liquid%20water)
and is the outermost [terrestrial
planet](https://en.wikipedia.org/wiki/Terrestrial_planet#:~:text=a%20class%20of%20planet%20that%20is%20composed%20primarily%20of%20silicate%2C%20rocks%2C%20or%20metals)
in our [Solar
System](https://en.wikipedia.org/wiki/Solar_System#:~:text=the%20gravitationally%20bound%20system%20of%20the%20Sun%20and%20the%20masses%20that%20orbit%20it).
The nearest possibly habitable
[exoplanet](https://en.wikipedia.org/wiki/Exoplanet#:~:text=a%20planet%20outside%20the%20Solar%20System),
[Proxima Centauri
b](https://en.wikipedia.org/wiki/Proxima_Centauri_b#:~:text=an%20exoplanet%20orbiting%20within%20the%20habitable%20zone%20of%20the%20red%20dwarf%20star%20Proxima%20Centauri%20in%20the%20constellation%20Centaurus),
is roughly 1 billion (10<sup>9</sup>)
<a href="#c" class="tool" data-bs-toggle="tooltip"
data-bs-title="taur">o</a> away. The pool of nearby [potentially
habitable
exoplanets](https://en.wikipedia.org/wiki/List_of_potentially_habitable_exoplanets#Main_list:~:text=a%20list%20of%20confirmed%20exoplanets%20within%20the%20circumstellar%20habitable%20zone%20that%20are%20either%20under%2010%20Earth%20masses%20or%20smaller%20than%202.5%20Earth%20radii%20and%20thus%20have%20a%20chance%20of%20being%20rocky)
may expand in the future, perhaps due to the [Big
Crunch](https://en.wikipedia.org/wiki/Big_Crunch#:~:text=the%20expansion%20of%20the%20universe%20eventually%20reverses%20and%20the%20universe%20recollapses)
or a [galaxy
merger](https://en.wikipedia.org/wiki/Galaxy_merger#:~:text=when%20two%20%28or%20more%29%20galaxies%20collide)
involving the [Milky
Way](https://en.wikipedia.org/wiki/Milky_Way#:~:text=the%20galaxy%20that%20includes%20the%20Solar%20System).

While we study potentially habitable exoplanets, we can create a
habitable planet in our own backyard by terraforming Venus. To speed up
the process, many terraformation approaches can be pursued in parallel.
[Flybys](https://en.wikipedia.org/wiki/Flyby_(spaceflight)#:~:text=a%20spaceflight%20operation%20in%20which%20a%20spacecraft%20passes%20near%20another%20body)
of asteroids or comets could increase the [rotational speed of Venus and
expand its
orbit](https://en.wikipedia.org/wiki/Terraforming_of_Venus#cite_note-45:~:text=move%20a%20planet%20in%20its%20orbit%2C%20or%20increase%20the%20speed%20of%20rotation)
to bring it into the habitable zone and closer to Earth.

An expanded orbit would cool Venus and a faster rotational speed might
promote the development of a protective
[magnetosphere](https://en.wikipedia.org/wiki/Magnetosphere#:~:text=a%20region%20of%20space%20surrounding%20an%20astronomical%20object%2C%20such%20as%20a%20planet%20or%20other%20object%2C%20in%20which%20charged%20particles%20are%20affected%20by%20that%20object%27s%20magnetic%20field).
Venus has an [axial
tilt](https://en.wikipedia.org/wiki/Axial_tilt#:~:text=the%20angle%20between%20an%20object%27s%20rotational%20axis%20and%20its%20orbital%20axis)
that is just
[7.3](https://en.wikipedia.org/wiki/Venus#:~:text=the%20axial%20tilt-,177.36%C2%B0,-.)
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="thousandths of a turn">milliturns</span>
(<a href="#mt" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="milliturns">₥</a>) short of a half turn and therefore has
no seasons. Without the need to monitor seasonal changes on Venus, the
[Venusian](https://en.wikipedia.org/wiki/List_of_adjectivals_and_demonyms_of_astronomical_bodies#Planets:~:text=%5B7%5D-,Venusian,-%2C%20Cytherean)
Decalendar
(De[cyther](https://en.wikipedia.org/wiki/List_of_adjectivals_and_demonyms_of_astronomical_bodies#Planets:~:text=Venusian%2C-,Cytherean,-cythero%2D))
can focus on tracking Venusian solar days.

On Venus, a solar year is 224.7
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> and a solar day is 116.75
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>. A Decyther hexadecimester lasts 467
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> and can be split into 4 quadrimesters that
are 116.75 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> on average: 467 / 4 = 116.75. Each Decyther
quadrimester can be divided into 2 bimesters named after the two halves
of a day on Earth:
[ante](https://en.wikipedia.org/wiki/12-hour_clock#:~:text=%2C%20translating%20to%20%22-,before%20midday,-%22%29%20and%20p.m)
and
[post](https://en.wikipedia.org/wiki/12-hour_clock#:~:text=%2C%20translating%20to%20%22-,after%20midday,-%22%29.%5B1).
Antes always last 58 <a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a>, but posts can be 58 or 59
<a href="#d" class="tool" data-bs-toggle="tooltip"
data-bs-title="days">d</a> long.

Each Decyther hexadecimester comprises four antes and four posts. Any
ante or the third post in every Decyther hexadecimester can be evenly
split into two Venusian short months: 58 / 2 = 29. The other three posts
consist of a Venusian short month and a Venusian long month: 59 = 29 +
30. Decalendar and Decyther have the same epoch and both derive their
units from <a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a>.

Equations <a href="#eq-venusdoh" class="quarto-xref">62</a> to
<a href="#eq-venusdom" class="quarto-xref">65</a> below turn
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> into Decyther
<a href="#dohvenus" id="dayofhexadecimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="days of hexadecimester">doh<sub>♀</sub></a>, “days of
quadrimester” (<a href="#doqvenus" id="dayofquadrimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="days of quadrimester">doq<sub>♀</sub></a>),
<a href="#dob" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of bimester">doB</a>, and
<a href="#dom" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of month">do🝱</a>. To track Venusian solar days,
Decyther expands the Decalendar
<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> into a “beginning
of quadrimester”
(<a href="#boq" id="beginningofquadrimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="beginning of quadrimester">boq<sub>♀</sub></a>) and
<a href="#doqvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of quadrimester">doq<sub>♀</sub></a> as shown in
<a href="#eq-venusboq" class="quarto-xref">Equation 66</a>. The
<a href="#boq" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of quadrimester">boq<sub>♀</sub></a> is the
Venusian equivalent of midnight on Earth, the start of
<a href="#doqvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of quadrimester">Doq<sub>♀</sub></a> 0, and the
boundary between quadrimesters.

<div id="equationgroup28" class="equationgroup">

<span id="eq-venusdoh">
$$
\text{doh}\_♀ = \text{doe} \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 467
 \qquad(62)$$
</span>

<span id="eq-venusdoq">
$$
\text{doq}\_♀ = (\text{doh}\_♀ + \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doh}\_♀ \ge 350\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 117
 \qquad(63)$$
</span>

<span id="eq-venusdob">
$$
\text{doB}\_♀ = \text{doq}\_♀ - 58 \times \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doq}\_♀ \ge 58\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(64)$$
</span>

<span id="eq-venusdom">
$$
\text{do🝱}\_♀ = \text{doB}\_♀ - 29 \times \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doB}\_♀ \ge 29\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(65)$$
</span>

<span id="eq-venusboq">
pid = boq<sub>♀</sub> + doq<sub>♀</sub>   (66)
</span>

</div>

Similarly, the beginning of
<a href="#doqvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of quadrimester">Doq<sub>♀</sub></a> 58 is the
Venusian equivalent of noon on Earth and separates an ante from the post
that follows it. Apart from its North and South poles, the surface of
Venus receives sunlight during the second half of an ante and the first
half of a post
([daytime](https://en.wikipedia.org/wiki/Daytime#:~:text=the%20period%20of%20the%20day%20in%20which%20the%20Sun%20is%20above%20the%20local%20horizon%20in%20a%20given%20location)),
but not during the second half of a post and the first half of an ante
([nighttime](https://en.wikipedia.org/wiki/Night#:~:text=the%20period%20of%20darkness%20when%20the%20Sun%20is%20below%20the%20horizon)).

When we start the zero-based indexing of bimesters from the
<a href="#boe" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of era">boe</a>, the “beginning of
hexadecimester”
(<a href="#boh" id="beginningofhexadecimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="beginning of hexadecimester">boh</a>), or
<a href="#boq" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of quadrimester">boq<sub>♀</sub></a>, a
Decyther bimester is an ante if its index is even or a post if its index
is odd. Equations <a href="#eq-venusqoh" class="quarto-xref">67</a>,
<a href="#eq-venusbimester" class="quarto-xref">68</a>, and
<a href="#eq-venusmoh" class="quarto-xref">69</a> below transform a
Decyther <a href="#dohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hexadecimester">doh<sub>♀</sub></a> into a
“quadrimester of hexadecimester”
(<a href="#qoh" id="quadrimesterofhexadecimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="quadrimester of hexadecimester">q<sub>♀</sub>oh<sub>♀</sub></a>),
hexadecimester-based bimester indexes, and “month of hexadecimester”
(<a href="#mohvenus" id="monthofhexadecimester" class="tool"
data-bs-toggle="tooltip"
data-bs-title="months of hexadecimester">🝱oh<sub>♀</sub></a>),
respectively.

<div id="equationgroup29" class="equationgroup">

<span id="eq-venusqoh">
$$
\text{q}\_♀\text{oh}\_♀ = \left\lfloor\dfrac{4\times\text{doh}\_♀ + 1}{467}\right\rfloor
 \qquad(67)$$
</span>

<span id="eq-venusbimester">
$$
\text{bimester}\_♀ = 2\times\text{q}\_♀\text{oh}\_♀ + \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doq}\_♀ \ge 58\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(68)$$
</span>

<span id="eq-venusmoh">
$$
\text{🝱oh}\_♀ = 2\times\text{bimester}\_♀ + \href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\[}\text{doB}\_♀ \ge 29\href{https://en.wikipedia.org/wiki/Iverson_bracket#:~:text=is%20defined%20to%20take%20the%20value%201%20for%20the%20values%20of%20the%20variables%20for%20which%20the%20statement%20is%20true%2C%20and%20takes%20the%20value%200%20otherwise}{\]}
 \qquad(69)$$
</span>

</div>

## Venusian extracalation difference (ved)

<a href="#qoh" class="tool" data-bs-toggle="tooltip"
data-bs-title="quadrimester of hexadecimester">Q<sub>♀</sub>oh<sub>♀</sub></a>
2 is one day shorter than the other three
<a href="#qoh" class="tool" data-bs-toggle="tooltip"
data-bs-title="quadrimesters of hexadecimester">q<sub>♀</sub>oh<sub>♀</sub></a>,
because its post, Bimester 5, is one day shorter than the other three
posts in a hexadecimester. The missing day is called an extracalation
and can be attributed to
<a href="#mohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of hexadecimester">🝱oh<sub>♀</sub></a> 11, the
second month of Bimester 5. Instead of indexes, Decyther tells us when a
day will go missing using “Venusian extracalation differences”
(<a href="#ved" id="venusianextracalationdifference" class="tool"
data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation differences">ved</a>).

In Decyther, <a href="#ved" class="tool" data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation differences">ved</a> count down
the days until the end of
<a href="#dohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hexadecimester">Doh<sub>♀</sub></a> 349, the final
day of <a href="#qoh" class="tool" data-bs-toggle="tooltip"
data-bs-title="quadrimester of hexadecimester">Q<sub>♀</sub>oh<sub>♀</sub></a>
2, Bimester 5, and
<a href="#mohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of hexadecimester">🝱oh<sub>♀</sub></a> 11.
Therefore, <a href="#ved" class="tool" data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation differences">ved</a> are the
Decyther analog of Decalendar
<a href="#lid" class="tool" data-bs-toggle="tooltip"
data-bs-title="lunar intercalation differences">lid</a>. Equations
<a href="#eq-ved2doh" class="quarto-xref">70</a> and
<a href="#eq-doh2ved" class="quarto-xref">71</a> below convert between
<a href="#ved" class="tool" data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation differences">ved</a> and Decyther
<a href="#dohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of hexadecimester">doh<sub>♀</sub></a>. To produce a
<a href="#ved" class="tool" data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation difference">ved</a> date, we
append a <a href="#ved" class="tool" data-bs-toggle="tooltip"
data-bs-title="Venusian extracalation difference">ved</a> to the
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> of Decyther
<a href="#dohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="day of hexadecimester">Doh<sub>♀</sub></a> 350, the first
day of <a href="#qoh" class="tool" data-bs-toggle="tooltip"
data-bs-title="quadrimester of hexadecimester">Q<sub>♀</sub>oh<sub>♀</sub></a>
3, Bimester 6, and
<a href="#mohvenus" class="tool" data-bs-toggle="tooltip"
data-bs-title="month of hexadecimester">🝱oh<sub>♀</sub></a> 12.

<div id="equationgroup30" class="equationgroup">

<span id="eq-ved2doh">
$$
\text{doh}\_♀ = (\text{ved} + 817) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 467
 \qquad(70)$$
</span>

<span id="eq-doh2ved">
$$
\text{ved} = (\text{doh}\_♀ + 117) \mathbin{-\mkern-3.5mu\raise{0.073em}{\scriptstyle\lfloor}} 467 - 467
 \qquad(71)$$
</span>

</div>

Venus and Mars often appear to be dissimilar to Earth in completely
opposite ways and it seems that when one is similar to Earth, the other
is not. For example, the axial tilts of Earth, Mars, and Venus are 6.51,
7.00, and 49.27 <span class="tool" data-bs-toggle="tooltip"
data-bs-title="hundredths of a turn">centiturns</span>
(<a href="#ct" class="mono tool" data-bs-toggle="tooltip"
data-bs-title="centiturns">ȼ</a>), respectively. The unique
characteristics of these three planets present an opportunity to
showcase the versatility of Decalendar.

# Summary

At its heart❤️, Decalendar is a simple system that measures time solely
in integer years and days. A
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>
<a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a> date is essentially
an abbreviation of <a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a>+<a href="#pid" class="tool" data-bs-toggle="tooltip"
data-bs-title="positive integer day of year">pid</a>/<a href="#syl" class="tool" data-bs-toggle="tooltip"
data-bs-title="solar year length">syl</a>, which is a math expression
that sums the <a href="#yoe" class="tool" data-bs-toggle="tooltip"
data-bs-title="year of era">yoe</a> with the fraction of the year that
has elapsed. The difference between the denominator and the numerator of
this fraction is the number of days left in the year.

<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> can expand a date to
display different kinds of information without changing the decimal year
value that the date represents. Date expansion allows Decalendar to use
measurement units other than years and days, such as bimesters, months,
and weeks. The simplest expanded dates show an onset, such as a
<a href="#bob" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of bimester">boB</a>,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a>, or
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>, and the number of days since
that onset.

By expanding year+day dates into
<a href="#bow" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of week">boW</a>,
<a href="#bom" class="tool" data-bs-toggle="tooltip"
data-bs-title="beginning of month">bo🝱</a>, and
<a href="#mud" class="tool" data-bs-toggle="tooltip"
data-bs-title="misaligned unit difference">mud</a> dates, Decalendar
provides better support for monthly and weekly schedules than even the
Gregorian calendar. Thanks to date expansion, Decalendar can be adapted
to work on planets as different as Venus, Earth, and Mars. Therefore,
Decalendar can be referred to as ***the*** calendar or the one calendar
[to rule them
all](https://en.wikipedia.org/wiki/One_Ring#:~:text=One%20ring%20to%20rule%20them%20all)!

# Next

After reading this article, you should be able to understand my
motivation for customizing [Quarto](../../quarto) and the examples in my
[filter](../../quarto/filter) and [include](../../quarto/include)
articles. If you want to see the full extent of the benefits that
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> provides, I recommend that
you continue through the Dec section of my site to the
[time](../../dec/time)⏳, [snap](../../dec/snap)🫰, and
[span](../../dec/span)🌈articles.
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> has a lot more to offer
than just dates!

<div id="btmdatenav" class="datenav">

<svg width="909.84375" xmlns="http://www.w3.org/2000/svg" xlink="http://www.w3.org/1999/xlink" class="flowchart decnav-svg" viewbox="0 0 909.84375 222" role="graphics-document document" aria-roledescription="flowchart-v2" height="222">

<style>.decnav-svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;fill:#333;}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}.decnav-svg .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}.decnav-svg .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}.decnav-svg .error-icon{fill:#552222;}.decnav-svg .error-text{fill:#552222;stroke:#552222;}.decnav-svg .edge-thickness-normal{stroke-width:1px;}.decnav-svg .edge-thickness-thick{stroke-width:3.5px;}.decnav-svg .edge-pattern-solid{stroke-dasharray:0;}.decnav-svg .edge-thickness-invisible{stroke-width:0;fill:none;}.decnav-svg .edge-pattern-dashed{stroke-dasharray:3;}.decnav-svg .edge-pattern-dotted{stroke-dasharray:2;}.decnav-svg .marker{fill:#333333;stroke:#333333;}.decnav-svg .marker.cross{stroke:#333333;}.decnav-svg svg{font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:32px;}.decnav-svg p{margin:0;}.decnav-svg .label{font-family:"trebuchet ms",verdana,arial,sans-serif;color:#333;}.decnav-svg .cluster-label text{fill:#333;}.decnav-svg .cluster-label span{color:#333;}.decnav-svg .cluster-label span p{background-color:transparent;}.decnav-svg .label text,.decnav-svg span{fill:#333;color:#333;}.decnav-svg .node rect,.decnav-svg .node circle,.decnav-svg .node ellipse,.decnav-svg .node polygon,.decnav-svg .node path{fill:#ECECFF;stroke:#9370DB;stroke-width:1px;}.decnav-svg .rough-node .label text,.decnav-svg .node .label text,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-anchor:middle;}.decnav-svg .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}.decnav-svg .rough-node .label,.decnav-svg .node .label,.decnav-svg .image-shape .label,.decnav-svg .icon-shape .label{text-align:center;}.decnav-svg .node.clickable{cursor:pointer;}.decnav-svg .root .anchor path{fill:#333333!important;stroke-width:0;stroke:#333333;}.decnav-svg .arrowheadPath{fill:#333333;}.decnav-svg .edgePath .path{stroke:#333333;stroke-width:2.0px;}.decnav-svg .flowchart-link{stroke:#333333;fill:none;}.decnav-svg .edgeLabel{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .edgeLabel p{background-color:rgba(232,232,232, 0.8);}.decnav-svg .edgeLabel rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .labelBkg{background-color:rgba(232, 232, 232, 0.5);}.decnav-svg .cluster rect{fill:#ffffde;stroke:#aaaa33;stroke-width:1px;}.decnav-svg .cluster text{fill:#333;}.decnav-svg .cluster span{color:#333;}.decnav-svg div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:"trebuchet ms",verdana,arial,sans-serif;font-size:12px;background:hsl(80, 100%, 96.2745098039%);border:1px solid #aaaa33;border-radius:2px;pointer-events:none;z-index:100;}.decnav-svg .flowchartTitleText{text-anchor:middle;font-size:18px;fill:#333;}.decnav-svg rect.text{fill:none;stroke-width:0;}.decnav-svg .icon-shape,.decnav-svg .image-shape{background-color:rgba(232,232,232, 0.8);text-align:center;}.decnav-svg .icon-shape p,.decnav-svg .image-shape p{background-color:rgba(232,232,232, 0.8);padding:2px;}.decnav-svg .icon-shape rect,.decnav-svg .image-shape rect{opacity:0.5;background-color:rgba(232,232,232, 0.8);fill:rgba(232,232,232, 0.8);}.decnav-svg .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}.decnav-svg .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}.decnav-svg :root{--mermaid-font-family:"trebuchet ms",verdana,arial,sans-serif;}.decnav-svg .empty>*{width:0px!important;}.decnav-svg .empty span{width:0px!important;}</style>

<g><marker id="mermaid-1789796057359_flowchart-v2-pointEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789796057359_flowchart-v2-pointStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="4.5" refy="5" markerunits="userSpaceOnUse" markerwidth="8" markerheight="8" orient="auto"><path d="M 0 5 L 10 10 L 10 0 z" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789796057359_flowchart-v2-circleEnd" class="marker flowchart-v2" viewbox="0 0 10 10" refx="11" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789796057359_flowchart-v2-circleStart" class="marker flowchart-v2" viewbox="0 0 10 10" refx="-1" refy="5" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><circle cx="5" cy="5" r="5" class="arrowMarkerPath" style="stroke-width: 1; stroke-dasharray: 1, 0;"></circle></marker><marker id="mermaid-1789796057359_flowchart-v2-crossEnd" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="12" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><marker id="mermaid-1789796057359_flowchart-v2-crossStart" class="marker cross flowchart-v2" viewbox="0 0 11 11" refx="-1" refy="5.2" markerunits="userSpaceOnUse" markerwidth="11" markerheight="11" orient="auto"><path d="M 1,1 l 9,9 M 10,1 l -9,9" class="arrowMarkerPath" style="stroke-width: 2; stroke-dasharray: 1, 0;"></path></marker><g class="root"><g class="clusters"></g><g class="edgePaths"><path d="M120.922,47L125.089,47C129.255,47,137.589,47,148.042,47C158.495,47,171.068,47,177.354,47L183.641,47" id="L_A_B_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_A_B_0" data-points="W3sieCI6MTIwLjkyMTg3NSwieSI6NDd9LHsieCI6MTQ1LjkyMTg3NSwieSI6NDd9LHsieCI6MTg3LjY0MDYyNSwieSI6NDd9XQ==" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path><path d="M312.422,47L319.375,47C326.328,47,340.234,47,351.283,47C362.331,47,370.521,47,374.616,47L378.711,47" id="L_B_C_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_B_C_0" data-points="W3sieCI6MzEyLjQyMTg3NSwieSI6NDd9LHsieCI6MzU0LjE0MDYyNSwieSI6NDd9LHsieCI6MzgyLjcxMDkzNzUsInkiOjQ3fV0=" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path><path d="M508.539,47L513.301,47C518.063,47,527.586,47,539.146,47C550.706,47,564.302,47,571.1,47L577.898,47" id="L_C_D_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_C_D_0" data-points="W3sieCI6NTA4LjUzOTA2MjUsInkiOjQ3fSx7IngiOjUzNy4xMDkzNzUsInkiOjQ3fSx7IngiOjU4MS44OTg0Mzc1LCJ5Ijo0N31d" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path><path d="M706.977,47L714.441,47C721.906,47,736.836,47,747.801,47C758.766,47,765.766,47,769.266,47L772.766,47" id="L_D_E_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_D_E_0" data-points="W3sieCI6NzA2Ljk3NjU2MjUsInkiOjQ3fSx7IngiOjc1MS43NjU2MjUsInkiOjQ3fSx7IngiOjc3Ni43NjU2MjUsInkiOjQ3fV0=" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path><path d="M64.461,175L78.038,175C91.615,175,118.768,175,136.512,175C154.255,175,162.589,175,166.755,175L170.922,175" id="L_Z_F_0" class="edge-thickness-invisible edge-pattern-solid" style=";" data-edge="true" data-et="edge" data-id="L_Z_F_0" data-points="W3sieCI6NjQuNDYwOTM3NSwieSI6MTc1fSx7IngiOjE0NS45MjE4NzUsInkiOjE3NX0seyJ4IjoxNzAuOTIxODc1LCJ5IjoxNzV9XQ=="></path><path d="M329.141,175L333.307,175C337.474,175,345.807,175,353.474,175C361.141,175,368.141,175,371.641,175L375.141,175" id="L_F_G_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_F_G_0" data-points="W3sieCI6MzI5LjE0MDYyNSwieSI6MTc1fSx7IngiOjM1NC4xNDA2MjUsInkiOjE3NX0seyJ4IjozNzkuMTQwNjI1LCJ5IjoxNzV9XQ==" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path><path d="M512.109,175L516.276,175C520.443,175,528.776,175,536.443,175C544.109,175,551.109,175,554.609,175L558.109,175" id="L_G_H_0" class="edge-thickness-normal edge-pattern-solid edge-thickness-normal edge-pattern-solid flowchart-link" style=";" data-edge="true" data-et="edge" data-id="L_G_H_0" data-points="W3sieCI6NTEyLjEwOTM3NSwieSI6MTc1fSx7IngiOjUzNy4xMDkzNzUsInkiOjE3NX0seyJ4Ijo1NjIuMTA5Mzc1LCJ5IjoxNzV9XQ==" marker-end="url(#mermaid-1789796057359_flowchart-v2-pointEnd)"></path></g><g class="edgeLabels"><g class="edgeLabel"><g class="label" data-id="L_A_B_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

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

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_Z_F_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_F_G_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

<div class="labelBkg" data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="edgeLabel"></span>

</div>

</foreignobject></g></g><g class="edgeLabel"><g class="label" data-id="L_G_H_0" transform="translate(0, 0)"><foreignobject width="0" height="0">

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

</foreignobject></g></g></a><a href="/dec/date" class="decnav-link no-external"><g class="node default" id="flowchart-B-1" transform="translate(250.03125, 47)"><rect class="basic label-container" style="" x="-62.390625" y="-39" width="124.78125" height="78"></rect><g class="label" style="" transform="translate(-32.390625, -24)"><rect></rect><foreignobject width="64.78125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

date
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/time" class="decnav-link no-external"><g class="node default" id="flowchart-C-2" transform="translate(445.625, 47)"><rect class="basic label-container" style="" x="-62.9140625" y="-39" width="125.828125" height="78"></rect><g class="label" style="" transform="translate(-32.9140625, -24)"><rect></rect><foreignobject width="65.828125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

time
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/snap" class="decnav-link no-external"><g class="node default" id="flowchart-D-3" transform="translate(644.4375, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

snap
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/dec/span" class="decnav-link no-external"><g class="node default" id="flowchart-E-4" transform="translate(839.3046875, 47)"><rect class="basic label-container" style="" x="-62.5390625" y="-39" width="125.078125" height="78"></rect><g class="label" style="" transform="translate(-32.5390625, -24)"><rect></rect><foreignobject width="65.078125" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

span
</p>

</span>

</div>

</foreignobject></g></g></a><g class="node default empty" id="flowchart-Z-5" transform="translate(64.4609375, 175)"><rect class="basic label-container" style="width:0px !important" x="-30" y="-15" width="60" height="30"></rect><g class="label" style="" transform="translate(0, 0)"><rect></rect><foreignobject width="0" height="0">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel"></span>

</div>

</foreignobject></g></g><a href="/quarto" class="decnav-link no-external"><g class="node default" id="flowchart-F-6" transform="translate(250.03125, 175)"><rect class="basic label-container" style="" x="-79.109375" y="-39" width="158.21875" height="78"></rect><g class="label" style="" transform="translate(-49.109375, -24)"><rect></rect><foreignobject width="98.21875" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

Quarto
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/quarto/filter" class="decnav-link no-external"><g class="node default" id="flowchart-G-7" transform="translate(445.625, 175)"><rect class="basic label-container" style="" x="-66.484375" y="-39" width="132.96875" height="78"></rect><g class="label" style="" transform="translate(-36.484375, -24)"><rect></rect><foreignobject width="72.96875" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

filter
</p>

</span>

</div>

</foreignobject></g></g></a><a href="/quarto/include" class="decnav-link no-external"><g class="node default" id="flowchart-H-8" transform="translate(644.4375, 175)"><rect class="basic label-container" style="" x="-82.328125" y="-39" width="164.65625" height="78"></rect><g class="label" style="" transform="translate(-52.328125, -24)"><rect></rect><foreignobject width="104.65625" height="48">

<div data-xmlns="http://www.w3.org/1999/xhtml"
style="display: table-cell; white-space: nowrap; line-height: 1.5; max-width: 200px; text-align: center;">

<span class="nodeLabel">
<p>

include
</p>

</span>

</div>

</foreignobject></g></g></a></g></g></g>
</svg>

</div>

In addition to the aforementioned articles, many other articles on my
site discuss <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>. Notably, my
[Jupyter](../../jupyter) article compares the code underlying
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> in several programming
languages, my [Reveal](../../reveal) article features a presentation
that introduces <a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>, and my
[Observable](../../observable) article describes how I demonstrate
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> in action with interactive
and animated visualizations.

Thank you for your interest in
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a>. You will find citation
information for this article below. Please note that the original source
of the algorithms for the conversion of
<a href="#dec" class="tool" data-bs-toggle="tooltip"
data-bs-title="Dec measurement system">Đ</a> year+day dates and
<a href="#doe" class="tool" data-bs-toggle="tooltip"
data-bs-title="days of era">doe</a> is [Hinnant,
Howard](https://howardhinnant.github.io). <span class="tool"
data-bs-toggle="tooltip" data-bs-title="2021-09-01">2021+185</span>.
“`chrono`-Compatible Low-Level Date Algorithms.”
${decYearColor()}+${decDotyPadColor()}.
<https://howardhinnant.github.io/date_algorithms.html>.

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
- id: laptev2026date
  author:
    - family: Laptev
      given: Martin
  title: Decalendar
  url: https://maptv.github.io/dec/date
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
@misc{laptev2026date,
  author = "Martin Laptev",
  title = "Decalendar",
  url = "https://maptv.github.io/dec/date",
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
// http://howardhinnant.github.io/date_algorithms.html#civil_from_days
function unix2dote(unix, zone, offset = 719468) {
  return [(unix ?? Date.now()) / 86400000 + (
    zone = zone ?? -Math.round(
      (new Date).getTimezoneOffset() / 144)
    ) / 10 + offset, zone]
}
function dote2date(dote, zone = 0) {
  const cote = Math.floor(dote / 146097),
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
function dotw2diff(x, y) {
  return (x - y + 7) % 7;
}
dz = unix2dote(Date.now())
ydz = dote2date(...dz)
function year2leap(year = 1970) {
  return year % 4 == 0 && year % 100 != 0 || year % 400 == 0;
}
function dote2dotw(d = 719468) {
  return ((d + 3) % 7 + 7) % 7
}
function unix2doty(unix) {
  const dote = (
    unix ?? Date.now()
  ) / 86400000 + 719468,
    cote = Math.floor((
      dote >= 0 ? dote
      : dote - 146096
    ) / 146097),
  dotc = dote - cote * 146097,
  yotc = Math.floor((dotc
    - Math.floor(dotc / 1460)
    + Math.floor(dotc / 36524)
    - Math.floor(dotc / 146096)
  ) / 365);
  return dotc - (yotc * 365
      + Math.floor(yotc / 4)
      - Math.floor(yotc / 100)
  )}
function date2dote(year = 1969, doty = 306, zone = 0) {
  const cote = Math.floor(year / 400), yote = year - cote * 400;
  return [cote * 146097 + yote * 365 + Math.floor(yote / 4) - Math.floor(yote / 100) + doty, zone]
}
function yd2dow(year = 1969, doty = 306) {
  return dote2dotw(date2dote(year, doty)[0]);
}
function unix2lid(unix) {
  const dot = (Math.floor(unix / 86400000) + 7199) % 10631,
    leapsBefore = Math.floor((11 * Math.floor((30 * dot + 15) / 10631) + 14) / 30);
  return dot - leapsBefore - 354 * Math.floor((30 * leapsBefore + 15) / 11) - 355;
}
function addN(d) { return d + nDaysInput }
function subN(d) { return d - nDaysInput }
// https://observablehq.com/@observablehq/synchronized-inputs
// https://observablehq.com/@juang1744/transform-input/1
transformInput = function(target, {bind: source, transform = identity, involutory = false, invert = involutory ? transform : inverse(transform)} = {}){
  if (source === undefined) {
    source = target;
    target = html`<div>${source}</div>`;
  }
  function sourceInputHandler() {
    target.removeEventListener("input", targetInputHandler);
    setTransform(target).to(transform(source.value)).andDispatchEvent();
    target.addEventListener("input", targetInputHandler);
  }
  function targetInputHandler() {
    source.removeEventListener("input", sourceInputHandler);
    setTransform(source).to(invert(target.value)).andDispatchEvent();
    source.addEventListener("input", sourceInputHandler);
  }
  source.addEventListener("input", sourceInputHandler);
  target.addEventListener("input", targetInputHandler);
  invalidation.then(() => {
    source.removeEventListener("input", sourceInputHandler);
    target.removeEventListener("input", targetInputHandler);
  });
  sourceInputHandler();
  return target;
}
nDaysInput = 365 + leapInput
nDaysnOffInput = nDaysInput - nOffInput
function doty2greg(doty = 0) {
    const m = Math.floor((5 * doty + 2) / 153);
    return new Date(Date.UTC(calYear, Math.floor(m < 10 ? m + 3 : m - 9) - 1, doty - Math.floor((153 * m + 2) / 5) + 1));
}
function doty2month(doty = 0) {
    return doty2greg((doty + nDaysnOffInput) % nDaysInput).getUTCMonth() + 1
}
function doty2dotm(doty = 0) {
    return doty2greg((doty + nDaysnOffInput) % nDaysInput).getUTCDate()
}
function month2doty(month = 1) {
    return Math.floor(
        (153 * (month > 2 ? month - 3 : month + 9) + 2) / 5 + nOffInput
) % nDaysInput}
function set(input, value) {
  input.value = value;
  input.dispatchEvent(new Event("input", {bubbles: true}));
}
setTransform = (input) => ({to: (value) => (input.value = value, {andDispatchEvent: (event = new Event("input")) => input.dispatchEvent(event)})});
function inverse(f) {
  switch (f) {
    case identity:  return identity;
    case Math.sqrt: return square;
    case Math.log:  return Math.exp;
    case Math.exp:  return Math.log;
    default:        return (x => solve(f, x, x));
  }
  function solve(f, y, x = 0) {
    const dx = 1e-6;
    let steps = 100, deltax, fx, dfx;
    do {
      fx = f(x)
      dfx = (f(x + dx) - fx) || dx;
      deltax = dx * (fx - y)/dfx
      x -= deltax;
    } while (Math.abs(deltax) > dx && --steps > 0);
    return steps === 0 ? NaN : x;
  }
function square(x) {
    return x * x;
  }
}
function identity(x) {
  return x;
}
// https://observablehq.com/@mbostock/scrubber
function Scrubber(values, {
  format = value => value,
  initial = 0,
  direction = 1,
  delay = null,
  autoplay = true,
  loop = true,
  loopDelay = null,
  alternate = false,
  inputStyle = ""
} = {}) {
  values = Array.from(values);
  const form = html`<form style="font: 18px var(--monospace); font-variant-numeric: tabular-nums; display: flex; height: 33px; align-items: center;">
  <button name=b type=button style="margin-right: 0.4em; width: 5em;"></button>
  <label style="display: flex; align-items: center;">
    <input name=i type=range min=0 max=${values.length - 1} value=${initial} step=1 style=${inputStyle}>
    <output name=o style="margin-left: 0.4em;"></output>
  </label>
</form>`;
  let frame = null;
  let timer = null;
  let interval = null;
  function start() {
    form.b.textContent = "Stop";
    if (delay === null) frame = requestAnimationFrame(tick);
    else interval = setInterval(tick, delay);
  }
  function stop() {
    form.b.textContent = "Play";
    if (frame !== null) cancelAnimationFrame(frame), frame = null;
    if (timer !== null) clearTimeout(timer), timer = null;
    if (interval !== null) clearInterval(interval), interval = null;
  }
  function running() {
    return frame !== null || timer !== null || interval !== null;
  }
  function tick() {
    if (form.i.valueAsNumber === (direction > 0 ? values.length - 1 : direction < 0 ? 0 : NaN)) {
      if (!loop) return stop();
      if (alternate) direction = -direction;
      if (loopDelay !== null) {
        if (frame !== null) cancelAnimationFrame(frame), frame = null;
        if (interval !== null) clearInterval(interval), interval = null;
        timer = setTimeout(() => (step(), start()), loopDelay);
        return;
      }
    }
    if (delay === null) frame = requestAnimationFrame(tick);
    step();
  }
  function step() {
    form.i.valueAsNumber = (form.i.valueAsNumber + direction + values.length) % values.length;
    form.i.dispatchEvent(new CustomEvent("input", {bubbles: true}));
  }
  form.i.oninput = event => {
    if (event && event.isTrusted && running()) stop();
    form.value = values[form.i.valueAsNumber];
    form.o.value = format(form.value, form.i.valueAsNumber, values);
  };
  form.b.onclick = () => {
    if (running()) return stop();
    direction = alternate && form.i.valueAsNumber === values.length - 1 ? -1 : 1;
    form.i.valueAsNumber = (form.i.valueAsNumber + direction) % values.length;
    form.i.dispatchEvent(new CustomEvent("input", {bubbles: true}));
    start();
  };
  form.i.oninput();
  if (autoplay) start();
  else stop();
  Inputs.disposal(form).then(stop);
  return form;
}
function isoWeekDate(date) {
  const d = new Date(Date.UTC(date.getUTCFullYear(), date.getUTCMonth(), date.getUTCDate()));
  const day = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - day);
  const year = d.getUTCFullYear();
  const week = Math.ceil((((d - Date.UTC(year, 0, 1)) / 86400000) + 1) / 7);
  return `${year}-W${String(week).padStart(2, "0")}-${day}`;
}
loadUnix = Date.now();
loadDote = unix2dote(loadUnix)
loadDate = new Date()
loadWeek = isoWeekDate(loadDate)
loadStr = loadDate.toUTCString().slice(0, 16)
loadIso = loadDate.toISOString().slice(0, 10)
loadHtml = loadIso.slice(5)
loadYdz = dote2date(...loadDote)
loadLeap = year2leap(loadYdz[0])
vertic = width > 500
negtzo = loadDate.getTimezoneOffset() > 0
march1doy = 0 + nOffInput
march1doyColor = textcolor(march1doy, piecewiseColor(march1doy / nDaysInput))
december31doy = 305 + nOffInput
december31doyColor = textcolor(december31doy, piecewiseColor(december31doy / nDaysInput))
january1doy = 306 + nOffInput
january1doyByNdaysInput = january1doy / nDaysInput
january1doyPiece = piecewiseColor(january1doyByNdaysInput)
january1doyColor = () => textcolor(january1doy, january1doyPiece)
decYear = ydz[0]
decYearOfCenturyBy100 = decYear % 100 / 100
decYearPiece = piecewiseColor(decYearOfCenturyBy100)
decYearColor = () => textcolor(decYear, decYearPiece)
nextYear = decYear + 1
nextYearOfCenturyBy100 = nextYear % 100 / 100
nextYearPiece = piecewiseColor(nextYearOfCenturyBy100)
nextYearColor = () => textcolor(nextYear, nextYearPiece)
decYearLastDoy = nDaysInYear - 1
decYearLastDoe = date2dote(decYear, decYearLastDoy)[0]
decYearLastDow = (decYearLastDoe + 3) % 7
decYearLastDowPiece = piecewiseColor(decYearLastDow / 7)
decYearLastDowColor = () => textcolor(decYearLastDow, decYearLastDowPiece)
decYearLastBow = decYearLastDoy - decYearLastDow
decYearLastBowPiece = piecewiseColor(decYearLastBow / nDaysInYear)
decYearLastBowNeg = decYearLastBow - nDaysInYear
decYearLastBowNegAbs = Math.abs(decYearLastBowNeg)
decYearLastBowNegAbsPad = decYearLastBowNegAbs.toString().padStart(3, "0")
decYearLastBowNegColor = textcolor(decYearLastBowNeg, decYearLastBowPiece)
decYearLastBowNegColor1 = textcolor(decYearLastBowNegAbsPad, decYearLastBowPiece)
decYearLastBowSum = 364 - decYearLastBowNegAbs
decYearLastBowSumPiece = piecewiseColor(decYearLastBowSum / nDaysInput)
decYearLastBowSumColor = textcolor(decYearLastBowSum, decYearLastBowSumPiece)
decYearLastBowSumColor1 = textcolor(decYearLastBowSumPad, decYearLastBowSumPiece)
decYearLastBowSumPad = decYearLastBowSum.toString().padStart(3, "0")
decDoty = Math.floor(ydz[1])
decDotyDays = decDoty === 1 ? "day" : "days"
decDotyByNdaysInput = decDoty / nDaysInput
decDotyPiece = piecewiseColor(decDotyByNdaysInput)
decDotyColor = () => textcolor(decDoty, decDotyPiece)
decDotyPad = String(decDoty).padStart(3, "0")
decDotyPadColor = () => textcolor(decDotyPad, decDotyPiece)
decNid = decDoty - nDaysInYear
decNidPlus1 = decNid + 1
decNixGrave = Math.abs(Math.floor(decNidPlus1 / 10))
decNihGrave = Math.abs(Math.floor(decNidPlus1 / 100))
decNixGraveBox = decNix * 10 % nDaysInput + nDaysInput
decNihGraveBoh = decNih * 100 % nDaysInput + nDaysInput
decNixGravePiece = piecewiseColor(decNixGraveBox / nDaysInput)
decNihGravePiece = piecewiseColor(decNihGraveBoh / nDaysInput)
decNixGraveColor = textcolor(decNixGrave, decNixGravePiece)
decNihGraveColor = textcolor(decNihGrave, decNihGravePiece)
decDoxGrave = (decNidPlus1 % 10 + 10) % 10
decDohGrave = ((decNidPlus1 % 100 + 100) % 100)
decDohGravePad = decDohGrave.toString().padStart(2, "0")
decDohGraveFirstDigit = Math.floor(decDohGrave / 10)
decDohGraveFirstPiece = piecewiseColor(decDohGraveFirstDigit / 10)
decDohGraveFirstColor = textcolor(decDohGraveFirstDigit, decDohGraveFirstPiece)
decDoxGravePiece = piecewiseColor(decDoxGrave / 10)
decDoxGraveColor = () => textcolor(decDoxGrave, decDoxGravePiece)
decNidPad = decNid.toString().padStart(3, "0")
decNidAbs = Math.abs(decNid)
decNidAbsPad = decNidAbs.toString().padStart(3, "0")
decDek = Math.floor(decDoty / 10)
decDekColor = textcolor(decDek, piecewiseColor(decDek * 10 / nDaysInput))
decDekPlus1 = decDek + 1
decPih = Math.floor(decDoty / 100)
decPihBoh = decPih * 100
decPihPiece = piecewiseColor(decPihBoh / nDaysInput)
decPihColor = textcolor(decPih, decPihPiece)
decPihPlus1 = decPih + 1
decPihPlus1Boh = decPihPlus1 * 100
decPihPlus1Piece = piecewiseColor(decPihPlus1Boh / nDaysInput)
decPihPlus1Color = () => textcolor(decPihPlus1, decPihPlus1Piece)
decNix = Math.floor(decNid / 10)
decNih = Math.floor(decNid / 100)
decNixAbs = Math.abs(decNix)
decNihAbs = Math.abs(decNih)
decNixPlus1 = decNix + 1
decNihPlus1 = decNih + 1
decNixPlus1Abs = Math.abs(decNixPlus1)
decNihPlus1Abs = Math.abs(decNihPlus1)
decNixPlus1Box = decNixPlus1 * 10 % nDaysInput + nDaysInput
decNihPlus1Boh = decNihPlus1 * 100 % nDaysInput + nDaysInput
decNixPlus1Piece = piecewiseColor(decNixPlus1Box / nDaysInput)
decNihPlus1Piece = piecewiseColor(decNihPlus1Boh / nDaysInput)
decNixPlus1Color = () => textcolor(decNixPlus1Abs, decNixPlus1Piece)
decNihPlus1Color = () => textcolor(decNihPlus1Abs, decNihPlus1Piece)
decNihBoh = decNih * 100 % nDaysInput + nDaysInput
decNihAbsPiece = piecewiseColor(decNihBoh / nDaysInput)
decNihAbsColor = () => textcolor(decNihAbs, decNihAbsPiece)
decNixBox = decNix * 10 % nDaysInput + nDaysInput
decNixAbsPiece = piecewiseColor(decNixBox / nDaysInput)
decNixAbsColor = () => textcolor(decNixAbs, decNixAbsPiece)
decDohPid = decDoty % 100
decDohPidBy100 = decDohPid / 100
decDohPidPiece = piecewiseColor(decDohPidBy100)
decDohPidColor = () => textcolor(decDohPid, decDohPidPiece)
decDohNid = Math.abs(decNid % 100)
decDohNidBy100 = decDohNid / 100
decDohNidPiece = piecewiseColor(decDohNidBy100)
decDohNidColor = () => textcolor(decDohNid, decDohNidPiece)
decDohNidPadColor = () => textcolor(decDohNid.toString().padStart(2, "0"), decDohNidPiece)
decDoxNid = decNid % 10
decDoxNidPiece = piecewiseColor(Math.abs(decDoxNid) / 10)
decDoxNidColor = textcolor(Math.abs(decDoxNid), decDoxNidPiece)
decDohPidPad = decDohPid.toString().padStart(2, "0")
decDohNidPad = decDohNid.toString().padStart(2, "0")
decDohPidMid = (100 - decDohPid) % 100
decDohPidMidBy100 = decDohPidMid / 100
decDohPidMidPiece = piecewiseColor(decDohPidMidBy100)
decDohPidMidColor = () => textcolor(decDohPidMid, decDohPidMidPiece)
decDohNidMid = (100 - decDohNid) % 100
decDohNidMidBy100 = decDohNidMid / 100
decDohNidMidPiece = piecewiseColor(decDohNidMidBy100)
decDohNidMidColor = () => textcolor(decDohNidMid, decDohNidMidPiece)
decDoxPidMid = decDohPidMid % 10
decDoxNidMid = decDohNidMid % 10
decDoxPidMidColor = textcolor(decDoxPidMid, piecewiseColor(decDoxPidMid / 10))
decDoxNidMidPiece = piecewiseColor(decDoxNidMid / 10)
decDoxNidMidColor = () => textcolor(decDoxNidMid, decDoxNidMidPiece)
decDohPidMidPad = decDohPidMid.toString().padStart(2, "0")
decDohPidMidPadColor = textcolor(decDohPidMidPad, decDohPidMidPiece)
decDohNidMidPad = decDohNidMid.toString().padStart(2, "0")
decDohNidMidPadColor = () => textcolor(decDohNidMidPad, decDohNidMidPiece)
decDohNidMidFirstDigit = Math.floor(decDohNidMid / 10) 
decDohNidMidFirstPiece = piecewiseColor(decDohNidMidFirstDigit / 10)
decDohNidMidFirstColor = () => textcolor(decDohNidMidFirstDigit, decDohNidMidFirstPiece)
decNihMix = decNihAbs * 10 + decDohNidMidFirstDigit
decDotd = decDoty % 10
decDotdColor = textcolor(decDotd, piecewiseColor(decDotd / 10))
decDotdComp = 10 - decDotd
decDotdModComp = decDotdComp % 10
decDotp = decDotd % 5
decPent = decDek * 2 + (decDotd > 4)
decPentColor = textcolor(decPent, piecewiseColor(decPent * 5 / 365))
decDotpColor = textcolor(decDotp, piecewiseColor(decDotp / 5))
decDot = (Math.floor(dz[0]) + 8) % 10631
decYot = Math.floor((30 * decDot + 15) / 10631)
decLeapCount = Math.floor((11 * decYot + 14) / 30)
decDoly = decDot - 354 * decYot - decLeapCount
decDob = decDoly === 354 ? 59 : decDoly % 59
decDobDays = decDob === 1 ? "day" : "days"
decLid = decDot - decLeapCount - 354 * Math.floor((30 * decLeapCount + 15) / 11) - 355
decLidAbs = Math.abs(decLid)
decDob59yd = dote2date(dz[0] + decLidAbs)
decDob59year = decDob59yd[0]
decDob59doty = Math.floor(decDob59yd[1])
decDob59yPiece = piecewiseColor(decDob59year % 100 / 100)
decDob59dPiece = piecewiseColor(decDob59doty / (365 + year2leap(decDob59year + 1)))
decDob59yColor = textcolor(decDob59year, decDob59yPiece)
decDob59dColor = textcolor(decDob59doty.toString().padStart(3, "0"), decDob59dPiece)
decLyl = decLid < -355 ? 354 : 355
decLidColor = textcolor(decLidAbs.toString().padStart(3, "0"), decDotyPiece)
decLunarLeapYoe = decDob59yd[0]
nDaysInBim = decLid < -60 ? 59 : 60
NegDob = decDob - nDaysInBim
decBob = decDoty - decDob
decBobPiece = piecewiseColor(decBob / nDaysInYear)
decDobPiece = piecewiseColor(decDob / nDaysInBim)
decBobColor = () => textcolor(decBob, decBobPiece)
decDobColor = () => textcolor(decDob, decDobPiece)
decDobPad = decDob.toString().padStart(2, "0")
decBobPad = Math.abs(decBob).toString().padStart(3, "0")
decBobSign = decBob < 0 ? "-" : "+"
decBobSign1 = decBob < 0 ? "-" : ""
xmasDoy = 299 + nOffInput
xmasPir = 298 + nOffInput * 3
negOrPos = nOffInput ? "negative" : "positive"
xmasDiff = decDoty - 299
xmasDiffPos = (xmasDiff + nDaysInput) % nDaysInput
xmasDiffPiece = piecewiseColor(xmasDiffPos / nDaysInput)
xmasDiffAbs = Math.abs(xmasDiff)
xmasDiffColor = () => textcolor(xmasDiffAbs, xmasDiffPiece)
xmasNext = xmasDiff - nDaysInput
xmasNextColor = textcolor(Math.abs(xmasNext), xmasDiffPiece)
xmasDiffSign = xmasDiff < 0 ? "-" : "+"
xmasDiffSince = xmasDiffAbs === 1
  ? (xmasDiff < 0 ? "is left until" : "has passed since")
  : (xmasDiff < 0 ? "are left until" : "have passed since")
xmasDiffDays = xmasDiffAbs === 1 ? "day" : "days"
xmasDiffResult = xmasDiff < 0 ? "-" : ""
xmasDote = date2dote(decYear, 299)[0]
xmasDotw = dote2dotw(xmasDote)
xmasDotwPiece = piecewiseColor(xmasDotw / 7)
xmasDotwColor = () => textcolor(xmasDotw, xmasDotwPiece)
gregBoyDote = date2dote(loadYdz[0] - (loadYdz[1] < 306), 306)[0]
gregBoyDotw = (gregBoyDote + 3) % 7
loadDateStr = loadDate.toUTCString().split(" ", 4).join(" ")
dotwArr = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] 
gregBoyDotwStr = dotwArr[gregBoyDotw]
dotw = Math.floor(dote2dotw(dz[0]))
dotwPiece = piecewiseColor(dotw / 7)
dotwColor = () => textcolor(dotw, dotwPiece)
dotwDiceColor = () => textcolor(dowDice[dotw], dotwPiece)
day266dotw = dote2dotw(date2dote(decYear, 266)[0])
day266dotwColor = textcolor(day266dotw, piecewiseColor(day266dotw / 7))
day266dotwDiff = dotw2diff(4, day266dotw)
day266dotwDiffPiece = piecewiseColor(day266dotwDiff / 7)
day266dotwDiffColor = () => textcolor(day266dotwDiff, day266dotwDiffPiece)
day266dotwDiffPlus267 = day266dotwDiff + 267
day266dotwDiffPlus267Color = textcolor(day266dotwDiffPlus267, piecewiseColor(day266dotwDiffPlus267 / nDaysInput))
motyInput = Math.floor((5 * dotyInput + 2) / 153)
botmInput = Math.floor((153 * motyInput + 2) / 5) - 1
dayofmonthInput = dotyInput - botmInput 
dayofmonthPiece = piecewiseColor(dayofmonthInput / motyLens[motyInput])
dayofmonthColor = () => textcolor(dayofmonthInput, dayofmonthPiece)
monthNumber = dotyInput - dayofmonthInput
monthNumberColor = textcolor(monthNumber, piecewiseColor(monthNumber / nDaysInput))
dotw0doty = Math.floor(ydz[1]) - dotw
dotw0dotyPiece = piecewiseColor(dotw0doty / nDaysInYear)
dotw0dotyColor = () => textcolor(dotw0doty, dotw0dotyPiece)
dotw0dotyPadColor = () => textcolor(dotw0dotyPad, dotw0dotyPiece)
dotw0dotyNeg = Math.abs(dotw0doty - nDaysInput)
dotw0dotyPad = dotw0doty.toString().padStart(3, "0")
dotw0dotyNegPad = dotw0dotyNeg.toString().padStart(3, "0")
dotw0dotyNegColor = textcolor(dotw0dotyNegPad, dotw0dotyPiece)
doty0dote = date2dote(decYear, 0)[0]
doty0dotw = dote2dotw(doty0dote)
doty0dotwColor = textcolor(doty0dotw, piecewiseColor(doty0dotw / 7))
hybridMonthWeek = monthNumber - dotw
hybridMonthWeekColor = textcolor(hybridMonthWeek.toString().padStart(3, "0"), piecewiseColor(hybridMonthWeek / nDaysInYear))
weekofyear = Math.floor((ydz[1] + doty0dotw) / 7)
woySuit = Math.floor(weekofyear / 13)
woySign = weekofyear % 13
woySuitPiece = piecewiseColor((woySuit * 91 - doty0dotw) / nDaysInYear)
woySuitColor = textcolor(woySuits[woySuit], woySuitPiece)
woySignPiece = piecewiseColor(woySign / 13)
woySignColor = textcolor(woySigns[woySign], woySignPiece)
woyPad = weekofyear.toString().padStart(2, "0")
woyColor = () => textcolor(weekofyear, dotw0dotyPiece)
woyPadColor = () => textcolor(woyPad, dotw0dotyPiece)
woyCardColor = () => textcolor(woyCards[weekofyear], dotw0dotyPiece)
dotw0sign = dotw0doty < 0 ? "-" : "+"
dotw0signIfNeg = dotw0doty < 0 ? "-" : ""
nDaysInYear = 365 + year2leap(decYear + 1)
Tminus = nDaysInYear - decDoty
TminusDays = Tminus === 1 ? "day" : "days"
TminusColor = () => textcolor(Tminus, decDotyPiece)
TminusPadded = Tminus.toString().padStart(3, "0")
TminusPaddedColor = () => textcolor(TminusPadded, decDotyPiece)
TminusPaddedNeg = "-" + TminusPadded
fracYear = decYear + ydz[1] / nDaysInYear
fullfracYear = (fracYear).toFixed(4)
mod1FracYear = (fracYear % 1).toFixed(4)
woyCards = ["🂡", "🂢", "🂣", "🂤", "🂥", "🂦", "🂧", "🂨", "🂩", "🂪", "🂫", "🂭", "🂮", "🂱", "🂲", "🂳", "🂴", "🂵", "🂶", "🂷", "🂸", "🂹", "🂺", "🂻", "🂽", "🂾", "🃁", "🃂", "🃃", "🃄", "🃅", "🃆", "🃇", "🃈", "🃉", "🃊", "🃋", "🃍", "🃎", "🃑", "🃒", "🃓", "🃔", "🃕", "🃖", "🃗", "🃘", "🃙", "🃚", "🃛", "🃝", "🃞", "🃟", "🂠"]
woySuits = ["♤", "♡", "♢", "♧", "☆"]
woySigns = ["♈︎", "♉︎", "♊︎", "♋︎", "♌︎", "♍︎", "♎︎", "♏︎", "♐︎", "♑︎", "♒︎", "♓︎", "⛎︎"]
dowDice = ["☐", "⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
motyLens = [31, 30, 31, 30, 31, 31, 30, 31, 30, 31, 31, 28 + leapInput];
moonNums = ["306", "337", "0", "31", "61", "92", "122", "153", "184", "214", "245", "275"];
calYear = !leapInput && dotwInput == "Mon" ? 6 : !leapInput && dotwInput == "Tue" ? 7 : !leapInput && dotwInput == "Wed" ? 2 : !leapInput && dotwInput == "Thu" ? 3 : !leapInput && dotwInput == "Fri" ? 9 : !leapInput && dotwInput == "Sat" ? 10 : !leapInput && dotwInput == "Sun" ? 11 : leapInput && dotwInput == "Mon" ? 12 : leapInput && dotwInput == "Tue" ? 24 : leapInput && dotwInput == "Wed" ? 8 : leapInput && dotwInput == "Thu" ? 20 : leapInput && dotwInput == "Fri" ? 4 : leapInput && dotwInput == "Sat" ? 16 : leapInput && dotwInput == "Sun" ? 28 : 0;
datesCal = d3.utcDays(new Date(Date.UTC(calYear, 0, 1)), new Date(Date.UTC(calYear + 1, 0, 1)));
leapInput = leapscrub[0]
nOffInput = leapscrub[1]
coloInput = leapscrub[2]
layoInput = leapscrub[3]
dates = d3.utcDays(new Date(Date.UTC(1999, 2, 1)), new Date(Date.UTC(2000, 1, 29 + leapInput)));
numbers = Array.from({length: 366}, (_, i) => i)
set(viewof dotyInput, leapscrub[4])
dotyInputNeg = dotyInput - nDaysInput 
dotyInputDek = Math.floor(dotyInput / 10)
dotyInputDekPiece = piecewiseColor(dotyInputDek / 37)
dotyInputDekD3rgb = d3.rgb(dotyInputDekPiece)
dotyInputDekColor = textcolor(dotyInputDek, dotyInputDekPiece)
dotyInputDekStyle = ({background: dotyInputDekPiece, fontFamily: "monospace"})
dotyInputDekColor1 = textcolor(dotyInputDek.toString().padStart(2, "0"), dotyInputDekStyle)
dotyInputDekColor2 = textcolor(Math.round(d3.hsl(dotyInputDekPiece).h).toString().padStart(3, "0"), {background: dotyInputDekPiece, fontFamily: "monospace"})
dotyInputDekColor3 = textcolor(dotyInputDekD3rgb.formatHex(), dotyInputDekStyle)
dotyInputDekColor4 = textcolor(dotyInputDekD3rgb.r.toString().padStart(3, "0"), dotyInputDekStyle)
dotyInputDekColor5 = textcolor(dotyInputDekD3rgb.b.toString().padStart(3, "0"), dotyInputDekStyle)
dotyInputDekColor6 = textcolor(dotyInputDekD3rgb.g.toString().padStart(3, "0"), dotyInputDekStyle)
dotyInputDod = dotyInput % 10
dotyInputDodPiece = piecewiseColor(dotyInputDod / 10)
dotyInputDodD3rgb = d3.rgb(dotyInputDodPiece)
dotyInputDodColor = textcolor(dotyInputDod, dotyInputDodPiece)
dotyInputDodStyle = ({background: dotyInputDodPiece, fontFamily: "monospace"})
dotyInputDodColor1 = textcolor(dotyInputDod, dotyInputDodStyle)
dotyInputDodColor2 = textcolor(Math.round(d3.hsl(dotyInputDodPiece).h).toString().padStart(3, "0"), dotyInputDodStyle)
dotyInputDodColor3 = textcolor(dotyInputDodD3rgb.formatHex(), dotyInputDodStyle)
dotyInputDodColor4 = textcolor(dotyInputDodD3rgb.r.toString().padStart(3, "0"), dotyInputDodStyle)
dotyInputDodColor5 = textcolor(dotyInputDodD3rgb.b.toString().padStart(3, "0"), dotyInputDodStyle)
dotyInputDodColor6 = textcolor(dotyInputDodD3rgb.g.toString().padStart(3, "0"), dotyInputDodStyle)
dotyInputPiece = piecewiseColor(dotyInput / nDaysInput)
dotyInputD3rgb = d3.rgb(dotyInputPiece)
dotyInputColor = textcolor(dotyInput, dotyInputPiece)
dotyInputStyle = ({background: dotyInputPiece, fontFamily: "monospace"})
dotyInputColor1 = textcolor(dotyInput.toString().padStart(3, "0"), dotyInputStyle)
dotyInputColor2 = textcolor(Math.round(d3.hsl(dotyInputPiece).h).toString().padStart(3, "0"), dotyInputStyle)
dotyInputColor3 = textcolor(dotyInputD3rgb.formatHex(), dotyInputStyle)
dotyInputColor4 = textcolor(dotyInputD3rgb.r.toString().padStart(3, "0"), dotyInputStyle)
dotyInputColor5 = textcolor(dotyInputD3rgb.b.toString().padStart(3, "0"), dotyInputStyle)
dotyInputColor6 = textcolor(dotyInputD3rgb.g.toString().padStart(3, "0"), dotyInputStyle)
dotyInputColor7 = textcolor(dotyInput, dotyInputPiece)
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
// https://observablehq.com/@observablehq/text-color-annotations-in-markdown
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
day364rgb = piecewiseColor(364 / 365)
day365rgb = piecewiseColor(365 / 366)
seldow = seldat.map(x => x.getUTCDay())
selwee = seldat.map(d => d3.utcWeek.count(d3.utcYear(d), d))
seldat = datesCal.filter((d, i) => ((i + 365 - 59 + nOffInput) % nDaysInput) === dotyInput)
dekLeapColors = d3.range(37).map(x => piecewiseColor(x * 10 / 366))
dekCommColors = d3.range(37).map(x => piecewiseColor(x * 10 / 365))
leaps = d3.range(366).map(x => piecewiseColor(x / 366))
comms = d3.range(365).map(x => piecewiseColor(x / 365))
moty = ["March", "April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February"];
motyColors = d3.range(12).map(moty2doty).map(x => piecewiseColor(x / nDaysInput))
function moty2doty(moy = 1) {
  return (Math.floor(
    (153 * moy + 2) / 5
) + nOffInput) % nDaysInput}
easyDoy = dotyInput < (80 + leapInput) ? dotyInput : dotyInputNeg
easyDoyColor = textcolor(easyDoy, piecewiseColor(dotyInput / nDaysInput))
easySum = easyDoy + 285
easySumColor = textcolor(easySum, piecewiseColor(easySum / nDaysInput))
// (719468 + 8) % 10631 = 7199
function unix2dob(unix) {
  const doe = unix / 86400000 + 7199,
  dot = doe % 10631,
  yot = Math.floor((30 * dot + 10646) / 10631) - 1,
  doy = Math.floor(dot - (yot * 354 + Math.floor((11 * (yot + 1) + 3) / 30)))
  return doy === 354 ? "0\u0300" : doy % 59;
  }
function unix2dobSort(unix) {
  const doe = unix / 86400000 + 7199,
  dot = doe % 10631,
  yot = Math.floor((30 * dot + 10646) / 10631) - 1;
  return Math.floor(dot - (yot * 354 + Math.floor((11 * (yot + 1) + 3) / 30)));
  }
function doly2dob(doly) {
  return doly === 354 ? "0\u0300" : doly % 59;
  }
function unix2doly(unix) {
  const dot = Math.floor(unix / 86400000 + 7199) % 10631,
  yot = Math.floor((30 * dot + 15) / 10631);
  return dot - Math.floor((11 * yot + 14) / 30);
  }
function unix2dob1(unix) {
  return doly2dob(unix2doly(unix));
}
function isLunarLeapYear(yot) {
  return (11 * yot + 14) % 30 >= 19;
}
decRows = ["0", "30", "59", "89", "118", "148", "177", "207", "236", "266", "295", "325"];
suncalc = (await import("https://cdn.jsdelivr.net/npm/suncalc@1/+esm")).default
temps = await FileAttachment("temps.json").json()
// Adapted from https://observablehq.com/@observablehq/filtering-several-charts-1871
function renderFilter(initialTest = true) {
  const updates = new Array(); // 🌶🌶 support sharing across charts; needs invalidation
  // see https://observablehq.com/@observablehq/plot-brush-crossfilter-1653#analyzer for a technique
  return Object.assign(
    function apply(options) {
      return {
        ...options,
        render(index, scales, values, dimensions, context, next) {
          const data = temps;
          //const { data } = values;
          const filter = (test) =>
            typeof test === "function"
              ? index.filter((i) => test(data[i], i, data))
              : test
              ? index
              : [];
          let g = next(
            filter(initialTest),
            scales,
            values,
            dimensions,
            context
          );
          updates.push((test) => {
            // const transform = g.getAttribute("transform");
            g.replaceWith(
              (g = next(filter(test), scales, values, dimensions, context))
            );
            // g.setAttribute("transform", transform); // facet translate
          });
          return g;
        }
      };
    },
    {
      update(test) {
        return updates.map((update) => update?.(test));
      }
    }
  );
}
temperatureFit = day => {
  if (day < 100) return 12.6343652043669 + 0.0307141335141338 * day;
  if (day < 150) return 14.9231044981674 + 0.0078267405761289 * day;
  if (day < 200) return 18.8045346870537 - 0.0180494606897801 * day;
  if (day < 266) return 22.6564238250098 - 0.0373094376597727 * day;
  if (day < 316) return 16.6253313118584 - 0.0146427785167390 * day;
  return 8.37744550023555 + 0.0114311155086508 * day;
}
fitted = d3.range(366).map(day => ({
  day,
  temperature: temperatureFit(day),
  segment:
    day < 100 ? "0=99" :
    day < 150 ? "100=149" :
    day < 200 ? "150=199" :
    day < 266 ? "200=265" :
    day < 316 ? "266=315" :
                "316=365"
}))
doy = [...Array(366).keys()]
dow = doy.map(x => (x + mudInput) % 7)
bow = doy.map((x, i) => x - dow[i])
moy = doy.map(x => Math.floor((x * 5 + 2) / 153))
bom = moy.map(x => Math.floor((x * 153 + 2) / 5) - 1)
dom = doy.map((x, i) => x - bom[i])
mud = doy.map((x, i) => x - dom[i] - dow[i])
```

``` {ojs}
//| echo: false
//| output: false
html`
<style>
#calplots {
  gap: 3px ${!layoInput * 9}px;
}
#decplot figure h2 {
  transform: translateX(${!layoInput * 15}px);
}
#greplot figure h2 {
  transform: translate(${!layoInput * 18}px, ${(!layoInput && (!leapInput || dotwInput !== "Sat")) * 6}px);
}
p:has(.radiotitle) {
  margin-top: -${layoInput ? 16 : 24}px;
  margin-bottom: -${width > 500 ? 6 : 9}px;
}
#calplots > div.cell {
  width: ${layoInput ? "100%" : "unset"};
}
#calplots > div.cell svg {
  width: ${layoInput ? "100%" : "unset"};
}
#fig-zerocomm.doxdiagram > figure {
  margin-top: -${width > 500 ? 21 : 9}px;
}
#fig-zeroleap.doxdiagram > figure {
  margin-top: -${width > 500 ? 18 : 5}px;
}
</style>
`
```

<style>
.color0 {
  background: #ff0000;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color001 {
  background: #ff0900;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color002 {
  background: #ff1300;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color003 {
  background: #ff1c00;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color004 {
  background: #ff2500;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color005by365 {
  background: #ff2f00;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color005by366 {
  background: #ff2e00;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color006 {
  background: #ff3800;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color007 {
  background: #ff4100;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color008by365 {
  background: #ff4b00;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color008by366 {
  background: #ff4a00;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color009 {
  background: #ff5400;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color010 {
  background: #ff5700;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color019 {
  background: #ff6700;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color100 {
  background: #cdff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color111by365 {
  background: #a4ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color149by365 {
  background: #00ff27;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color200by365 {
  background: #00bcff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color206by365 {
  background: #00b1ff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color265by365 {
  background: #5600ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color266by365 {
  background: #5800ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color267by365 {
  background: #5900ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color275by365 {
  background: #6800ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color296by365 {
  background: #a800ff;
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
.color300by365 {
  background: #b700ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color301by365 {
  background: #bb00ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color305by366 {
  background: #c100ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color305by365 {
  background: #c200ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color306by366 {
  background: #c300ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color306by365 {
  background: #c400ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color316by365 {
  background: #d700ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color330by365 {
  background: #ff00f1;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color345by365 {
  background: #ff008f;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color354by366 {
  background: #ff0071;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color354by365, .color355by366 {
  background: #ff006d;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color355by365, .color356by366 {
  background: #ff0069;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color356by365 {
  background: #ff0065;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color357by366 {
  background: #ff0064;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color357by365, .color358by366 {
  background: #ff0059;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color358by365, .color359by366 {
  background: #ff004e;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color359by365, .color360by366 {
  background: #ff0043;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color360by365, .color361by366 {
  background: #ff0038;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color361by365, .color362by366 {
  background: #ff002d;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color362by365 {
  background: #ff0022;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color363by366 {
  background: #ff0021;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color363by365, .color364by366 {
  background: #ff0016;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color364by365, .color365by366 {
  background: #ff000b;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color1 {
  background: hsl(36 100% 50%);
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color2 {
  background: hsl(60 100% 50%);
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color3 {
  background: hsl(80 100% 50%);
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color4 {
  background: hsl(120 100% 50%);
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color5 {
  background: hsl(180 100% 50%);
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color6 {
  background: hsl(216 100% 50%);
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color7 {
  background: hsl(240 100% 50%);
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color8 {
  background: hsl(276 100% 50%);
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color9 {
  background: hsl(300 100% 50%);
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color69by100 {
  background: #001bff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color99by100 {
  background: #ff0029;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color05by59 {
  background: #ff8400;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color07by59 {
  background: #ffb200;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color10by59 {
  background: #ffd900;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color14by59 {
  background: #e6ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color15by59 {
  background: #daff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color20by59 {
  background: #7eff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color22by59 {
  background: #67ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color25by59 {
  background: #00ff71;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color29by59 {
  background: #00ffe8;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color30by59 {
  background: #00eeff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color35by59 {
  background: #0091ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color37by59 {
  background: #0065ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color40by59 {
  background: #00c3ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color44by59 {
  background: #6300ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color45by59 {
  background: #6f00ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color50by59 {
  background: #ca00ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color52by59 {
  background: #e600ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color55by59 {
  background: #ff00a0;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color58by59 {
  background: #ff0045;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color59by60 {
  background: #ff0044;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color01by32 {
  background: #ff5900;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color02by32 {
  background: #ff6f00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color03by32 {
  background: #ff9100;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color04by32 {
  background: #ffbb00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color05by32 {
  background: #ffd000;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color06by32 {
  background: #ffee00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color07by32 {
  background: #f2ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color08by32 {
  background: #ddff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color09by32 {
  background: #c4ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color10by32 {
  background: #99ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color11by32 {
  background: #7bff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color12by32 {
  background: #66ff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color13by32 {
  background: #00ff1e;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color14by32 {
  background: #00ff88;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color15by32 {
  background: #00ffb3;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color16by32 {
  background: #00ffff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color17by32 {
  background: #00c8ff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color18by32 {
  background: #00b3ff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color19by32 {
  background: #0091ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color20by32 {
  background: #0066ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color21by32 {
  background: #0051ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color22by32 {
  background: #0022ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color23by32 {
  background: #4000ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color24by32 {
  background: #6600ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color25by32 {
  background: #8000ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color26by32 {
  background: #aa00ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color27by32 {
  background: #c800ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color28by32 {
  background: #dd00ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color29by32 {
  background: #ff00ea;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color30by32 {
  background: #ff0099;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color31by32 {
  background: #ff006f;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color1by7 {
  background: #ffc700;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color2by7 {
  background: #bdff00;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color3by7 {
  background: #00ff7c;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color4by7 {
  background: #00acff;
  color: black;
  padding: 0px .5px;
  border-radius: 4px;
}
.color5by7 {
  background: #3100ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.color6by7 {
  background: #d100ff;
  color: white;
  padding: 0px .5px;
  border-radius: 4px;
}
.radiotitle {
  overflow: visible;
  text-align: center;
}
p:has(.radiotitle) {
  overflow: visible;
}
#decplot, #greplot {
  overflow: visible;
}
#calplots {
  display: flex;
  flex-wrap: wrap;
  overflow: visible;
}
div.cell:has(form.oi-3a86ea) {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
}
form.oi-3a86ea {
  --input-width: 200px;
  padding-right: 9px;
}
div.observablehq > figure > h2 {
  text-align: center;
  font-size: 1.3rem;
  margin-bottom: -8px;
  border-bottom: none;
}
input[type="radio"] {
  margin: 1px 0px 0px 0px;
}
h4.anchored {
  margin: 8px 0px 8px 0px;
}
span.nodeLabel > p {
  text-align: center;
}
div.hand > p {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 15px 9px;
}
.lefthand {
  width: 254px;
}
.righthand {
  width: 300px;
}
p:has(span.handlabel)  {
  margin: -20px 5px 5px 5px;
  width: 100%;
  text-align: center;
}
div.equationgroup {
  margin-top: -9px;
  margin-bottom: -8px;
  overflow: visible;
}
.nowrap {
  white-space: nowrap;
}
form.oi-3a86ea-checkbox {
  max-width: 800px;
}
div:has(div.description) {
  display: none;
}
div#conversionchart > div {
  display: flex;
  justify-content: center;
}
div#leapscrubvert {
  margin-top: -10px;
}
div#leapscrubvert form div:has(label):nth-child(even) {
  width: 210px;
}
div#leapscrubvert form div:has(label):nth-child(odd) {
  width: 150px;
}
div#leapscrubvert form > label, div.sliders form > label {
  min-width: 110px;
  white-space: nowrap;
}
/* div.sliders wraps the Day of year/Month/Day of month range inputs
   (class: sliders). Fixed label width lines up every text box in
   the same column; the range track itself keeps Observable Inputs'
   default width so it matches the sliders on other dec pages. */
div.sliders form {
  display: flex;
  align-items: center;
}
div#leapscrubvert form div:has(label), div.sliders form div:has(label) {
  width: 205px;
}
div#leapscrubvert form:last-child {
  width: 45px;
}
div#leapscrubvert span form label {
  width: 75px;
}
input[type="number"] {
  width: 120px;
}
/* Day of bimester (dob) "Year" number input and "Layout" radio
   (class: astroinputs). Give the Year input breathing room from its
   label, and keep "Dec"/"Gregorian" together on one line even on narrow
   mobile widths instead of letting the second option wrap. */
div.astroinputs input[type="number"] {
  margin-left: 8px;
}
div.astroinputs form:has(input[type="radio"]),
div.astroinputs form:has(input[type="radio"]) > div {
  display: flex;
  flex-wrap: nowrap;
  align-items: center;
  gap: 8px;
}
div.astroinputs form:has(input[type="radio"]) label {
  white-space: nowrap;
}
/* Below 30em (480px) Observable Inputs switches to a stacked layout
   (label width: 100%, no fixed form width). With flex-wrap: nowrap above,
   that made the label and the number+range wrapper split each row,
   squeezing the slider and misaligning rows. Rebuild the dec-style row
   instead: fixed label and number columns, slider fills the rest. */
@media (max-width: 479.98px) {
  div.sliders > div.cell-output-display {
    flex: 1 1 100%;
    min-width: 0;
  }
  div.sliders form.oi-3a86ea {
    width: 100%;
    padding-right: 0;
  }
  div.sliders form.oi-3a86ea > label {
    flex: 0 0 108px;
    width: auto;
    min-width: 0;
    white-space: nowrap;
  }
  div.sliders form.oi-3a86ea > div {
    flex: 1 1 0;
    min-width: 0;
  }
  div.sliders form.oi-3a86ea input[type="number"] {
    flex: 0 0 73px;
    width: auto;
  }
  div.sliders form.oi-3a86ea input[type="range"] {
    flex: 1 1 auto;
    width: auto;
  }
  /* Year input and Layout radio side by side on one line */
  div.astroinputs {
    flex-wrap: nowrap;
  }
  div.astroinputs > div.cell-output-display {
    flex: 0 1 auto;
    min-width: 0;
  }
  div.astroinputs > div.cell-output-display ~ div.cell-output-display {
    margin-left: auto;
  }
  div.astroinputs form.oi-3a86ea {
    padding-right: 0;
  }
  div.astroinputs form.oi-3a86ea > label {
    flex: 0 0 auto;
    width: auto;
    padding-bottom: 0;
  }
  div.astroinputs input[type="number"] {
    width: 72px;
  }
}
#centerradio {
  margin-bottom: 3px;
  display: flex;
  justify-content: center;
}
#centerradio form {
  padding-right: 0px;
  padding-left: 5px;
}
div.pairedinputs span:has(button):nth-child(2) {
  display: none !important;
}
div.pairedinputs span:has(button):nth-child(3) > button:nth-child(-n + 3) {
  display: none !important;
}
div.pairedinputs div.cell-output.cell-output-display {
  overflow: visible;
}
div.pairedinputs span:has(button) {
  padding-right: 9px;
}
div.pairedinputs div:has(> form > select) {
  width: 42px;
}
div.pairedinputs input[type="number"] {
  width: 45px;
}
div.pairedinputs input[type="range"] {
  width: 250px;
}
div.pairedinputs {
  display: flex;
  flex-wrap: wrap;
}
div#bitwise div:has(> form > button):first-child {
  width: 168px;
  font-family: monospace;
}
div#bitwise div:has(> form > button):last-child {
  width: 120px;
  font-family: monospace;
}
div#bitwise div:has(> form > div > input[name="number"]) {
  margin-right: -3px;
  width: 55px;
}
div#bitwise div form label:has(input[type="radio"]):last-child {
  margin: 0px;
}
div#bitwise div > form > button {
  margin-right: -.6px;
}
#topdatenav figcaption {
  display: none;
}
/* Uniform spacing for all six schedule diagrams, independent of the
   mermaid-generated svg id (which shifts if diagrams are added/removed
   elsewhere on the page and previously left title-to-diagram spacing
   inconsistent, even overlapping for some diagrams). */
.doxdiagram div.cell-output-display {
  margin-top: -20px;
  margin-bottom: -19px;
}
div.tippy-box div.tippy-content figure figcaption {
  display: none;
}
.overflowtable {
  overflow-x: auto !important;
  overflow-y: hidden;
  text-align: center;
}
/* Column gaps (instead of empty spacer columns); cells normally have .5rem padding. */
:is(#tbl-vincommon, #tbl-vinculeap) :is(td, th):is(:nth-child(2), :nth-child(3)),
:is(#tbl-vincommon, #tbl-vinculeap) .d-xl-block :is(td, th):is(:nth-child(6), :nth-child(7)) {
  padding-left: 2.5rem;
}
:is(#tbl-vincommon, #tbl-vinculeap) .d-xl-block :is(td, th):nth-child(5) {
  padding-left: 8rem;
}
#tbl-b32 :is(td, th):is(:nth-child(4), :nth-child(7), :nth-child(10)),
#tbl-woy .d-xl-block :is(td, th):nth-child(5) {
  padding-left: 3.5rem;
}
main.content:has(section#sec-dox div#fig-zero.doxdiagram) {
  counter-reset: diagnum -1 tblnum -1;
}
figcaption {
  text-align: left;
}
div.tippy-box div.tippy-content {
  overflow: hidden;
}
form.oi-3a86ea {
  flex-wrap: nowrap;
}
div > form > label {
  --label-width: 110px;
}
#fingerbinarysvg {
  margin-bottom: 14px;
}
#fingerbinarygif {
  margin-top: 6px;
  margin-bottom: 12px;
}
@media (max-width: 690px), (min-width: 768px) and (max-width: 948px), (min-width: 992px) and (max-width: 1196px) {
  #calsliders div.cell-output.cell-output-display:has(#calsliders-1) {
    order: -2;
  }
  #calsliders div.cell-output.cell-output-display:has(#calsliders-3) {
    order: -1;
  }
}
.diagtitle, .tabletitle {
  font-weight: 500;
}
.tool {
  white-space: nowrap;
  font-weight: 400;
}
code {
  font-size: 1em;
}
#moonplot {
  overflow: visible;
}
/* Die faces, playing cards, half-dominoes, zodiac signs, and suit
   symbols are all rare Unicode symbol-block characters. Some mobile
   browsers (notably iOS Safari) render them with emoji presentation —
   larger and with different metrics than the plain text glyph desktop
   browsers use — which overflows the small fixed-height boxes these
   are centered in below. Forcing text presentation keeps the glyph
   metrics (and therefore the hand-tuned centering) consistent.  */
.dieface, .firstdieface,
.playingcard span:not(:has(*)),
.halfdomino span:not(:has(*)),
.playingcardsuit span:not(:has(*)),
.zodiacsign span:not(:has(*)) {
  font-variant-emoji: text;
  /* The padding below is tuned for Tahoma metrics. iOS has no Tahoma, so
     when the Google Fonts Tahoma import fails or is slow, the page falls
     back to Palatino and the glyphs ride up out of their colored boxes.
     Verdana ships on iOS and has nearly identical vertical metrics.
     !important beats the inline font-family: inherit set by the OJS spans. */
  font-family: Tahoma, Verdana, sans-serif !important;
}
.dieface, .firstdieface {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 20px;
  padding: 1.9px 0px 8.8px 0px;
  font-size: 29px;
  width: 20px;
}
.firstdieface {
  padding: 1px 0px 7.8px 0.75px;
}
.playingcard span:not(:has(*)) {
  padding-bottom: 6.5px !important;
  position: relative;
  left: 0.25px;
  top: 0.4px;
  display: inline-flex;
  place-items: center;
  height: 20.5px;
  font-size: 25px;
  justify-content: center;
  align-items: center;
}
.halfdomino span:not(:has(*)) {
  padding-bottom: 7.8px !important;
  position: relative;
  top: 2.2px;
  display: inline-flex;
  place-items: center;
  height: 20.5px;
  font-size: 32px;
  justify-content: center;
  align-items: center;
  width: 22px;
  padding-left: 1px !important;
}
.playingcardsuit span:not(:has(*)) {
  padding-bottom: 0.5px !important;
  position: relative;
  top: 1px;
  display: inline-flex;
  place-items: center;
  height: 20.5px;
  font-size: 20px;
  width: 18px;
  justify-content: center;
  align-items: center;
}
.zodiacsign span:not(:has(*)) {
  padding-bottom: 6px !important;
  padding-left: 0.5px !important;
  position: relative;
  top: 0.5px;
  display: inline-flex;
  place-items: center;
  height: 20.5px;
  font-size: 26px;
  width: 16px;
  justify-content: center;
  align-items: center;
}
.bigcard {
  font-size: 56px;
  position: relative;
  bottom: 46px;
  display: block;
  margin-bottom: -78px;
}
.bigsign {
  position: relative;
  bottom: 5px;
  font-size: 20px;
  display: block;
  margin-bottom: -8px;
}
#decseasonplot {
  overflow: visible;
}
/* Trim the PNGs' blank top/bottom bands (95px and 59px of 1440px wide).
   Vertical % margins resolve against width, so the trim scales with the
   image instead of clipping the axes when it shrinks on mobile. */
#segme figure.figure {
  margin: -6% 0px -3.5% 0px;
}
#segme div.cell-output {
  overflow: hidden;
  max-width: 100%;
}
#decseasonplot figure svg {
  width: 100%;
}
#decseasonplot figure svg:nth-child(1) {
  max-width: 360px;
}
#decseasonplot figure svg:nth-child(2) {
  max-width: 900px;
}
#mudplot {
  margin-bottom: -30px;
  overflow: hidden;
}
#mudplot .lineplotlegend-swatches {
  font-size: 18px;
}
</style>

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-c3s2018era5hourly" class="csl-entry">

Copernicus Climate Change Service (C3S). 2018. “ERA5 Hourly Data on
Single Levels from 1940 to Present.” Copernicus Climate Change Service
(C3S) Climate Data Store (CDS), 2018.
<https://doi.org/10.24381/cds.adbb2d47>.

</div>

<div id="ref-hersbach2020era5" class="csl-entry">

Hersbach, Hans, Bill Bell, Paul Berrisford, et al. 2020+106. “The ERA5
Global Reanalysis.” *Quarterly Journal of the Royal Meteorological
Society* 146 (730): 1999–2049. <https://doi.org/10.1002/qj.3803>.

</div>

<div id="ref-hinnant2021date" class="csl-entry">

Hinnant, Howard. 2021+185.
*<span class="nocase"><code>chrono</code></span>-Compatible Low-Level
Date Algorithms*. <https://howardhinnant.github.io/date_algorithms>.

</div>

<div id="ref-jukicLengthHumanPregnancy2013" class="csl-entry">

Jukic, A.M., D.D. Baird, C.R. Weinberg, D.R. McConnaughey, and A.J.
Wilcox. 2013+215. “Length of Human Pregnancy and Contributors to Its
Natural Variation.” *Human Reproduction* 28 (10): 2848–55.
<https://doi.org/10.1093/humrep/det297>.

</div>

</div>

[1] [Hinnant, Howard](https://howardhinnant.github.io).
<span class="tool" data-bs-toggle="tooltip"
data-bs-title="September 1, 2021">2021+185</span>. *`chrono`-Compatible
Low-Level Date Algorithms*.
<https://howardhinnant.github.io/date_algorithms.html>.
