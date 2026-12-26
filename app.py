
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BC548 Amplifier Simulator</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    padding: 18px;
    background: #101827;
    color: #e5e7eb;
    font-family: Arial, sans-serif;
}

.container { max-width: 1250px; margin: auto; }

header, .card {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 18px;
}

header { background: #172f50; }

h1, h2 { color: #60a5fa; }
h1 { margin-top: 0; }

.controls {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 18px;
}

label {
    display: flex;
    justify-content: space-between;
    margin-bottom: 9px;
    color: #cbd5e1;
}

input, select {
    width: 100%;
}

select {
    background: #0f172a;
    color: white;
    padding: 10px;
    border: 1px solid #475569;
    border-radius: 6px;
}

.value { color: #34d399; font-weight: bold; }

button {
    padding: 11px 20px;
    border: 0;
    border-radius: 7px;
    margin: 14px 8px 0 0;
    cursor: pointer;
    color: white;
    background: #2563eb;
    font-weight: bold;
}

.pause { background: #b45309; }
.reset { background: #475569; }

.metrics {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
}

.metric {
    background: #0f172a;
    padding: 14px;
    border-radius: 8px;
    color: #cbd5e1;
}

.metric strong {
    display: block;
    color: #34d399;
    font-size: 21px;
    margin-top: 8px;
}

canvas {
    display: block;
    width: 100%;
    height: auto;
    background: #08111f;
    border: 1px solid #334155;
    border-radius: 8px;
    margin-bottom: 15px;
}

.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    margin: 12px 0;
}

.dot {
    display: inline-block;
    width: 11px;
    height: 11px;
    border-radius: 50%;
    margin-right: 6px;
}

.note {
    color: #cbd5e1;
    line-height: 1.6;
    font-size: 14px;
}

.warning { color: #fbbf24; }
.status { color: #34d399; font-weight: bold; }

@media(max-width:600px) {
    body { padding: 8px; }
    header, .card { padding: 12px; }
}
</style>
</head>

<body>
<div class="container">

<header>
    <h1>BC548 Two-Stage Amplifier </h1>
    <div>Common-Emitter + Common-Collector | 5V supply model</div>
    <p class="status" id="status">● Model stopped</p>
</header>

<div class="card">
<h2>Input Signal Controls</h2>

<div class="controls">

    <div>
        <label>Waveform</label>
        <select id="waveform">
            <option value="sine">Sine wave</option>
            <option value="square">Square wave</option>
            <option value="triangle">Triangle wave</option>
        </select>
    </div>

    <div>
        <label>Frequency <span class="value" id="freqText"></span></label>
        <input id="frequency" type="range"
               min="10" max="5000" step="10" value="200">
    </div>

    <div>
        <label>Input amplitude <span class="value" id="ampText"></span></label>
        <input id="amplitude" type="range"
               min="0.01" max="0.50" step="0.01" value="0.05">
    </div>

    <div>
        <label>Midband gain <span class="value" id="gainText"></span></label>
        <input id="gain" type="range"
               min="0.5" max="10" step="0.1" value="4.5">
    </div>

    <div>
        <label>Lower cutoff <span class="value" id="flText"></span></label>
        <input id="fl" type="range"
               min="1" max="1000" step="1" value="10">
    </div>

    <div>
        <label>Upper cutoff <span class="value" id="fhText"></span></label>
        <input id="fh" type="range"
               min="100" max="20000" step="100" value="20000">
    </div>

    <div>
        <label>Visual speed <span class="value" id="speedText"></span></label>
        <input id="speed" type="range"
               min="0.001" max="3" step="0.0005" value="0.5">
    </div>

    <div>
        <label>Output clipping limit <span class="value" id="clipText"></span></label>
        <input id="clip" type="range"
               min="0.2" max="2" step="0.1" value="1.2">
    </div>

</div>

<button id="start">Start</button>
<button id="pause" class="pause">Pause</button>
<button id="reset" class="reset">Reset</button>

<p class="note">
Visual speed changes how quickly the waveform moves across the screen.
It does not change the selected signal frequency or frequency-response calculation.
</p>
</div>

<div class="card">
<h2>Live Oscilloscope</h2>

<div class="legend">
<span><i class="dot" style="background:#38bdf8"></i>Input</span>
<span><i class="dot" style="background:#34d399"></i>Output</span>
<span><i class="dot" style="background:#fbbf24"></i>Zero reference</span>
</div>

<canvas id="scope" width="1100" height="550"></canvas>

<p class="note">
The CE stage introduces phase inversion. The CC stage is non-inverting.
The displayed output is the model's AC waveform.
</p>
</div>

<div class="card">
<h2>Live Performance Measurements</h2>

<div class="metrics">
    <div class="metric">Frequency<strong id="mFreq">--</strong></div>
    <div class="metric">Voltage gain<strong id="mGain">--</strong></div>
    <div class="metric">Gain in dB<strong id="mDb">--</strong></div>
    <div class="metric">Phase difference<strong id="mPhase">--</strong></div>
    <div class="metric">Input Vpp<strong id="mVin">--</strong></div>
    <div class="metric">Output Vpp<strong id="mVout">--</strong></div>
    <div class="metric">Output peak<strong id="mPeak">--</strong></div>
    <div class="metric">Clipping<strong id="mClip">--</strong></div>
</div>
</div>

<div class="card">
<h2>Frequency Response Analysis</h2>

<h3>Bode Magnitude Response</h3>
<canvas id="bodeMagnitude" width="1100" height="310"></canvas>

<h3>Phase Response</h3>
<canvas id="bodePhase" width="1100" height="310"></canvas>

<h3>Voltage Gain versus Frequency</h3>
<canvas id="gainGraph" width="1100" height="310"></canvas>

<h3>Output Amplitude versus Frequency</h3>
<canvas id="outputGraph" width="1100" height="310"></canvas>

<p class="note">
All four frequency-response graphs are calculated from the same
simplified transfer-function model.
</p>
</div>



</div>

<script>
const $ = id => document.getElementById(id);

const scope = $("scope");
const ctx = scope.getContext("2d");

let running = false;
let animationId = null;
let animationTime = 0;
let lastTime = 0;
let lastMetrics = 0;
let clippedNow = false;

const settings = () => ({
    waveform: $("waveform").value,
    frequency: Number($("frequency").value),
    amplitude: Number($("amplitude").value),
    gain: Number($("gain").value),
    fl: Number($("fl").value),
    fh: Number($("fh").value),
    speed: Number($("speed").value),
    clip: Number($("clip").value)
});

function transfer(f, s) {
    const w = 2 * Math.PI * f;
    const wl = 2 * Math.PI * s.fl;
    const wh = 2 * Math.PI * s.fh;

    const hpMag = w / Math.sqrt(w*w + wl*wl);
    const lpMag = wh / Math.sqrt(w*w + wh*wh);

    const magnitude = s.gain * hpMag * lpMag;

    const phase = -180
        + Math.atan(s.fl / f) * 180 / Math.PI
        - Math.atan(f / s.fh) * 180 / Math.PI;

    return { magnitude, phase };
}

function inputValue(phase, s) {
    if (s.waveform === "sine") {
        return s.amplitude * Math.sin(phase);
    }

    if (s.waveform === "square") {
        return Math.sin(phase) >= 0
            ? s.amplitude : -s.amplitude;
    }

    // Triangle wave
    const p = (phase / (2*Math.PI)) % 1;
    return s.amplitude * (1 - 4*Math.abs(p - 0.5));
}

// Fourier-series output model.
// Each harmonic passes through the amplifier's frequency response.
function outputValue(phase, s) {
    let result = 0;

    const maxHarmonic = 31;

    if (s.waveform === "sine") {
        const h = transfer(s.frequency, s);
        const angle = phase + h.phase * Math.PI / 180;
        result = s.amplitude * h.magnitude * Math.sin(angle);
    } else {
        for (let n = 1; n <= maxHarmonic; n += 2) {
            const h = transfer(n * s.frequency, s);

            let coefficient;

            if (s.waveform === "square") {
                coefficient = 4 / (Math.PI * n);
            } else {
                coefficient = 8 / (Math.PI * Math.PI * n * n);
                if (((n - 1) / 2) % 2 === 1) {
                    coefficient *= -1;
                }
            }

            const angle = n * phase +
                h.phase * Math.PI / 180;

            result += s.amplitude * coefficient *
                h.magnitude * Math.sin(angle);
        }
    }

    return result;
}

function drawGrid(x, y, w, h) {
    ctx.strokeStyle = "#26384c";
    ctx.lineWidth = 1;

    for (let i = 0; i <= 10; i++) {
        const xx = x + w * i / 10;
        ctx.beginPath();
        ctx.moveTo(xx, y);
        ctx.lineTo(xx, y+h);
        ctx.stroke();
    }

    for (let i = 0; i <= 8; i++) {
        const yy = y + h * i / 8;
        ctx.beginPath();
        ctx.moveTo(x, yy);
        ctx.lineTo(x+w, yy);
        ctx.stroke();
    }
}

function drawScope() {
    const W = scope.width;
    const H = scope.height;

    ctx.clearRect(0, 0, W, H);

    const left = 80;
    const right = 25;
    const width = W - left - right;

    const top = 65;
    const plotHeight = 175;
    const bottom = 315;

    const s = settings();

    // Display four cycles at the selected frequency
    const timeWindow = 4 / s.frequency;

    const inputScale = Math.max(0.05, s.amplitude * 1.35);
    const outputScale = Math.max(0.25, s.clip * 1.25);

    ctx.fillStyle = "#e2e8f0";
    ctx.font = "bold 18px Arial";
    ctx.fillText("INPUT WAVEFORM", left, 32);
    ctx.fillText("OUTPUT WAVEFORM", left, 282);

    drawGrid(left, top, width, plotHeight);
    drawGrid(left, bottom, width, plotHeight);

    // Zero reference lines
    ctx.strokeStyle = "#fbbf24";
    ctx.setLineDash([6, 5]);

    [top, bottom].forEach(y => {
        ctx.beginPath();
        ctx.moveTo(left, y + plotHeight/2);
        ctx.lineTo(left+width, y + plotHeight/2);
        ctx.stroke();
    });

    ctx.setLineDash([]);

    const points = 1500;

    let vinMin = Infinity;
    let vinMax = -Infinity;
    let voutMin = Infinity;
    let voutMax = -Infinity;
    let peak = 0;
    let clipped = false;

    // Input waveform
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2;
    ctx.beginPath();

    for (let i = 0; i < points; i++) {
        const fraction = i / (points-1);
        const t = fraction * timeWindow;
        const phase = 2*Math.PI*s.frequency*(t+animationTime);

        const vin = inputValue(phase, s);

        vinMin = Math.min(vinMin, vin);
        vinMax = Math.max(vinMax, vin);

        const x = left + fraction*width;
        const y = top + plotHeight/2 -
            vin/inputScale * plotHeight/2;

        if (i === 0) ctx.moveTo(x,y);
        else ctx.lineTo(x,y);
    }

    ctx.stroke();

    // Output waveform
    ctx.strokeStyle = "#34d399";
    ctx.lineWidth = 2;
    ctx.beginPath();

    for (let i = 0; i < points; i++) {
        const fraction = i / (points-1);
        const t = fraction*timeWindow;
        const phase = 2*Math.PI*s.frequency*(t+animationTime);

        let vout = outputValue(phase, s);

        if (Math.abs(vout) > s.clip) clipped = true;

        vout = Math.max(-s.clip, Math.min(s.clip, vout));

        voutMin = Math.min(voutMin, vout);
        voutMax = Math.max(voutMax, vout);
        peak = Math.max(peak, Math.abs(vout));

        const x = left + fraction*width;
        const y = bottom + plotHeight/2 -
            vout/outputScale*plotHeight/2;

        if (i === 0) ctx.moveTo(x,y);
        else ctx.lineTo(x,y);
    }

    ctx.stroke();

    clippedNow = clipped;

    ctx.fillStyle = "#cbd5e1";
    ctx.font = "13px Arial";
    ctx.fillText(
        "Input: ±" + inputScale.toFixed(2) + " V",
        left, top+plotHeight+20
    );
    ctx.fillText(
        "Output: ±" + outputScale.toFixed(2) + " V",
        left, bottom+plotHeight+20
    );
    ctx.fillText(
        "Displayed time: " + (timeWindow*1000).toFixed(2) + " ms",
        W-280, H-12
    );

    return {
        vinPP: vinMax-vinMin,
        voutPP: voutMax-voutMin,
        peak,
        clipped
    };
}

function drawFrequencyGraph(id, title, ylabel,
                            values, minValue, maxValue) {
    const canvas = $(id);
    const g = canvas.getContext("2d");

    const W = canvas.width;
    const H = canvas.height;

    const left = 85;
    const right = 30;
    const top = 45;
    const bottom = 55;

    const pw = W-left-right;
    const ph = H-top-bottom;

    g.clearRect(0,0,W,H);
    g.fillStyle = "#08111f";
    g.fillRect(0,0,W,H);

    function xPos(f) {
        return left +
            Math.log10(f/1) /
            Math.log10(20000) * pw;
    }

    function yPos(v) {
        return top +
            (maxValue-v)/(maxValue-minValue)*ph;
    }

    g.strokeStyle = "#334155";
    g.lineWidth = 1;
    g.fillStyle = "#cbd5e1";
    g.font = "12px Arial";

    for (let i=0; i<=5; i++) {
        const y = top+i*ph/5;

        g.beginPath();
        g.moveTo(left,y);
        g.lineTo(left+pw,y);
        g.stroke();

        const value = maxValue-i*(maxValue-minValue)/5;
        g.fillText(value.toFixed(1),8,y+4);
    }

    [1,10,100,1000,10000,20000].forEach(f => {
        const x = xPos(f);

        g.beginPath();
        g.moveTo(x,top);
        g.lineTo(x,top+ph);
        g.stroke();

        g.fillText(
            f>=1000 ? (f/1000)+"k" : String(f),
            x-12,top+ph+20
        );
    });

    g.fillStyle = "#e2e8f0";
    g.font = "bold 16px Arial";
    g.fillText(title,left,25);

    g.fillStyle = "#94a3b8";
    g.fillText(ylabel,left,H-10);
    g.fillText("Frequency (Hz)",W/2-40,H-10);

    g.strokeStyle = "#38bdf8";
    g.lineWidth = 2.5;
    g.beginPath();

    values.forEach((p,i) => {
        const x = xPos(p.frequency);
        const y = yPos(Math.max(minValue,Math.min(maxValue,p.value)));

        if (i===0) g.moveTo(x,y);
        else g.lineTo(x,y);
    });

    g.stroke();
}

function drawAllGraphs() {
    const s = settings();
    const results = [];

    for (let i=0; i<300; i++) {
        const f = Math.pow(10,
            Math.log10(1)+
            i/299*(Math.log10(20000)-Math.log10(1))
        );

        const h = transfer(f,s);

        results.push({
            frequency:f,
            gain:h.magnitude,
            db:20*Math.log10(Math.max(h.magnitude,0.000001)),
            phase:h.phase,
            output:h.magnitude*s.amplitude
        });
    }

    const map = key => results.map(p => ({
        frequency:p.frequency,
        value:p[key]
    }));

    drawFrequencyGraph(
        "bodeMagnitude","Bode Magnitude Response",
        "Gain (dB)",map("db"),-40,30
    );

    drawFrequencyGraph(
        "bodePhase","Phase Response",
        "Phase (degrees)",map("phase"),-270,-90
    );

    drawFrequencyGraph(
        "gainGraph","Voltage Gain versus Frequency",
        "Voltage gain",map("gain"),0,
        Math.max(1,s.gain*1.2)
    );

    drawFrequencyGraph(
        "outputGraph","Output Amplitude versus Frequency",
        "Output amplitude (V)",map("output"),0,
        Math.max(0.1,s.amplitude*s.gain*1.2)
    );
}

function updateMetrics() {
    const s = settings();
    const h = transfer(s.frequency,s);
    const result = drawScope();

    const db = 20*Math.log10(
        Math.max(h.magnitude,0.000001)
    );

    $("mFreq").textContent = s.frequency+" Hz";
    $("mGain").textContent = h.magnitude.toFixed(3)+" ×";
    $("mDb").textContent = db.toFixed(2)+" dB";
    $("mPhase").textContent = h.phase.toFixed(1)+"°";
    $("mVin").textContent = result.vinPP.toFixed(3)+" V";
    $("mVout").textContent = result.voutPP.toFixed(3)+" V";
    $("mPeak").textContent = result.peak.toFixed(3)+" V";
    $("mClip").textContent = result.clipped ? "YES" : "NO";
}

function updateLabels() {
    const s = settings();

    $("freqText").textContent = s.frequency+" Hz";
    $("ampText").textContent = s.amplitude.toFixed(2)+" V";
    $("gainText").textContent = s.gain.toFixed(1)+" ×";
    $("flText").textContent = s.fl+" Hz";
    $("fhText").textContent =
        s.fh>=1000 ? (s.fh/1000)+" kHz" : s.fh+" Hz";
    $("speedText").textContent = s.speed.toFixed(2)+" ×";
    $("clipText").textContent = "±"+s.clip.toFixed(1)+" V";

    drawAllGraphs();
    updateMetrics();
}

function animate(timestamp) {
    if (!running) return;

    if (!lastTime) lastTime = timestamp;

    const elapsed = Math.min((timestamp-lastTime)/1000,0.05);
    lastTime = timestamp;

    const s = settings();

    // Visual time progresses slower or faster than wall-clock time.
    animationTime += elapsed*s.speed;

    drawScope();

    if (timestamp-lastMetrics > 150) {
        updateMetrics();
        lastMetrics = timestamp;
    }

    animationId = requestAnimationFrame(animate);
}

$("start").addEventListener("click",() => {
    if (running) return;

    running = true;
    lastTime = 0;
    $("status").textContent = "● Model running";
    animationId = requestAnimationFrame(animate);
});

$("pause").addEventListener("click",() => {
    running = false;
    cancelAnimationFrame(animationId);
    $("status").textContent = "● Model paused";
});

$("reset").addEventListener("click",() => {
    running = false;
    cancelAnimationFrame(animationId);
    animationTime = 0;
    lastTime = 0;
    $("status").textContent = "● Model reset";
    updateMetrics();
});

["frequency","amplitude","gain","fl","fh","speed","clip","waveform"]
.forEach(id => {
    $(id).addEventListener("input",updateLabels);
});

updateLabels();
</script>

<footer style="text-align:center; color:#94a3b8; margin-top:24px; font-size:14px;">Copyright &copy; Omm Swarup</footer>

</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(PAGE)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
