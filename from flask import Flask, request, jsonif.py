<!DOCTYPE html>
<html>
<head>
    <title>Doubly Linked List – Time Complexity Visualizer</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">

    <style>
        * { box-sizing: border-box; font-family: 'Poppins', sans-serif; }

        body {
            margin: 0; padding: 30px;
            background: linear-gradient(135deg, #6a11cb, #2575fc);
            color: #333;
        }

        .container {
            max-width: 1100px; margin: auto;
            background: #fff; padding: 30px;
            border-radius: 14px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.25);
            animation: fadeIn 0.6s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(15px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        h1 { text-align: center; margin-bottom: 10px; }

        .badge {
            display: inline-block; padding: 6px 12px;
            background: #e3f2fd; color: #1565c0;
            border-radius: 20px; font-size: 13px; margin-bottom: 20px;
        }

        .input-card { display: flex; gap: 10px; margin-bottom: 25px; }

        input {
            flex: 1; padding: 12px;
            border-radius: 8px; border: 1px solid #ccc; font-size: 15px;
        }
        input:focus {
            outline: none; border-color: #6a11cb;
            box-shadow: 0 0 8px rgba(106,17,203,0.3);
        }

        button {
            padding: 12px 18px; border: none;
            border-radius: 8px; cursor: pointer;
            font-size: 14px; transition: 0.3s ease;
        }
        .primary { background: linear-gradient(135deg, #6a11cb, #2575fc); color: #fff; }
        .primary:hover { transform: translateY(-2px); box-shadow: 0 10px 20px rgba(37,117,252,0.5); }

        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { padding: 10px; border-bottom: 1px solid #eee; text-align: center; }
        th { background: #f5f5f5; }
        tr:hover { background: #f9f9ff; }

        .action-btn { margin: 0 3px; padding: 6px 10px; border-radius: 6px; border: none; cursor: pointer; font-size: 13px; }
        .edit   { background: #ffecb3; }
        .delete { background: #ffcdd2; }

        .chart-card { margin-top: 35px; }
        canvas { max-height: 320px; }
        .edit-mode { border: 2px dashed #ff9800; }

        .back-link { margin-bottom: 12px; }
        .back-link a { text-decoration: none; color: #1565c0; font-weight: 500; }

        .info-icon {
            display: inline-flex; align-items: center; justify-content: center;
            margin-left: 8px; cursor: pointer; font-size: 22px; color: #2575fc;
            animation: infoPulse 1.6s infinite;
        }
        .info-icon:hover { animation: none; transform: scale(1.2) rotate(5deg); }

        @keyframes infoPulse {
            0%   { transform: scale(1);    box-shadow: 0 0 0 0   rgba(37,117,252,0.7); }
            70%  { transform: scale(1.15); box-shadow: 0 0 0 12px rgba(37,117,252,0); }
            100% { transform: scale(1);    box-shadow: 0 0 0 0   rgba(37,117,252,0); }
        }

        .modal-overlay {
            position: fixed; inset: 0; background: rgba(0,0,0,0.5);
            display: none; align-items: center; justify-content: center; z-index: 9999;
        }
        .modal-box {
            width: 700px; max-width: 95%; background: #fff;
            border-radius: 12px; padding: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            animation: fadeIn 0.3s ease; max-height: 90vh; overflow-y: auto;
        }
        .modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
        .modal-close { cursor: pointer; font-size: 20px; font-weight: bold; }

        .thank-btn {
            display: inline-block; padding: 12px 24px;
            background: #22c55e; color: #fff;
            text-decoration: none; border-radius: 8px;
            font-weight: 600; transition: 0.2s ease;
        }
        .thank-btn:hover { background: #16a34a; transform: translateY(-2px); }


        /* ══════════════════════════════════════════════════════════
           DOUBLY LINKED LIST ANIMATION CARD
        ══════════════════════════════════════════════════════════ */
        .dll-anim-card {
            max-width: 1100px; margin: 24px auto;
            background: #fff; border-radius: 14px;
            padding: 24px 28px 22px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.25);
            animation: fadeIn 0.9s ease;
        }

        .dll-anim-card h3 { text-align: center; font-size: 15px; color: #6a11cb; margin: 0 0 4px; }
        .dll-subtitle { text-align: center; font-size: 11px; color: #aaa; margin-bottom: 6px; }

        /* traverse button row */
        .dll-traverse-row {
            display: flex; justify-content: center; gap: 10px;
            margin-bottom: 16px;
        }

        .dll-traverse-btn {
            padding: 7px 16px; border: none; border-radius: 8px;
            cursor: pointer; font-size: 12px; font-weight: 600;
            transition: 0.3s ease;
        }
        .dll-traverse-btn.fwd {
            background: linear-gradient(135deg, #6a11cb, #2575fc); color: #fff;
        }
        .dll-traverse-btn.bwd {
            background: linear-gradient(135deg, #e53935, #e91e63); color: #fff;
        }
        .dll-traverse-btn:hover { transform: translateY(-2px); opacity: 0.9; }

        /* capacity bar */
        .dll-cap-row {
            display: flex; align-items: center; gap: 12px;
            margin-bottom: 16px; justify-content: center;
            font-size: 11px; color: #555;
        }
        .dll-cap-bar-wrap { flex: 1; max-width: 320px; background: #eee; border-radius: 4px; height: 6px; overflow: hidden; }
        .dll-cap-bar-fill { height: 100%; background: linear-gradient(90deg, #6a11cb, #2575fc); border-radius: 4px; transition: width 0.4s ease; }

        /* scrollable chain */
        .dll-scene {
            display: flex; align-items: center;
            overflow-x: auto; padding: 20px 4px 22px;
            gap: 0; min-height: 110px;
            scroll-behavior: smooth;
        }

        /* NULL terminal (both sides) */
        .dll-null {
            display: flex; align-items: center; justify-content: center;
            padding: 10px 12px;
            border: 2px dashed #ccc; border-radius: 8px;
            font-size: 11px; font-weight: 700; color: #aaa;
            background: #fafafa; flex-shrink: 0;
        }

        /* HEAD label */
        .dll-head-tag {
            font-size: 10px; font-weight: 700; color: #fff;
            background: linear-gradient(135deg, #6a11cb, #2575fc);
            padding: 3px 9px; border-radius: 10px;
            margin-right: 6px; white-space: nowrap; flex-shrink: 0;
        }

        /* node wrapper */
        .dll-node-wrap { display: flex; align-items: center; flex-shrink: 0; }

        /* ── THE 3-BOX NODE: [PREV] | [DATA] | [NEXT] ── */
        .dll-node {
            display: flex;
            border: 2px solid #7c3aed;
            border-radius: 8px;
            overflow: hidden;
            background: #fff;
            box-shadow: 0 3px 10px rgba(124,58,237,0.18);
        }

        /* PREV box (left — pink/rose) */
        .dll-node-prev {
            padding: 8px 8px;
            min-width: 72px;
            background: linear-gradient(135deg, #fce4ec, #f8bbd9);
            border-right: 2px solid #7c3aed;
            text-align: center;
            display: flex; flex-direction: column;
            align-items: center; justify-content: center; gap: 3px;
        }

        .dll-prev-label {
            font-size: 7px; font-weight: 700;
            color: #c2185b; letter-spacing: 0.6px; text-transform: uppercase;
        }

        .dll-prev-addr {
            font-size: 9px; font-weight: 600;
            color: #880e4f; font-family: 'Courier New', monospace;
        }

        /* DATA box (middle — purple) */
        .dll-node-data {
            padding: 10px 14px;
            min-width: 64px;
            background: linear-gradient(135deg, #f3f0ff, #ede7f6);
            border-right: 2px solid #7c3aed;
            text-align: center;
            display: flex; flex-direction: column;
            align-items: center; justify-content: center; gap: 3px;
        }

        .dll-data-label {
            font-size: 7px; font-weight: 700;
            color: #9c27b0; letter-spacing: 0.6px; text-transform: uppercase;
        }

        .dll-data-val {
            font-size: 14px; font-weight: 700; color: #4a148c;
        }

        /* HEAD node data box brighter */
        .dll-node.is-head .dll-node-data {
            background: linear-gradient(135deg, #ede7f6, #d1c4e9);
        }

        /* NEXT box (right — blue) */
        .dll-node-next {
            padding: 8px 8px;
            min-width: 72px;
            background: linear-gradient(135deg, #e3f2fd, #bbdefb);
            text-align: center;
            display: flex; flex-direction: column;
            align-items: center; justify-content: center; gap: 3px;
        }

        .dll-next-label {
            font-size: 7px; font-weight: 700;
            color: #1565c0; letter-spacing: 0.6px; text-transform: uppercase;
        }

        .dll-next-addr {
            font-size: 9px; font-weight: 600;
            color: #0d47a1; font-family: 'Courier New', monospace;
        }

        /* ── CONNECTOR between nodes — bidirectional (↔) ── */
        .dll-connector {
            display: flex; flex-direction: column;
            align-items: center; justify-content: center;
            flex-shrink: 0; padding: 0 2px; gap: 4px;
        }

        /* forward arrow →  (top) */
        .dll-arrow-fwd {
            display: flex; align-items: center;
        }
        .dll-arrow-fwd .dll-line {
            width: 28px; height: 2px;
            background: linear-gradient(90deg, #7c3aed, #2575fc);
            position: relative;
        }
        .dll-arrow-fwd .dll-line::after {
            content: '';
            position: absolute;
            right: -1px; top: -4px;
            border-left: 8px solid #2575fc;
            border-top: 5px solid transparent;
            border-bottom: 5px solid transparent;
        }

        /* backward arrow ←  (bottom) */
        .dll-arrow-bwd {
            display: flex; align-items: center;
        }
        .dll-arrow-bwd .dll-line {
            width: 28px; height: 2px;
            background: linear-gradient(90deg, #e91e63, #c2185b);
            position: relative;
        }
        .dll-arrow-bwd .dll-line::before {
            content: '';
            position: absolute;
            left: -1px; top: -4px;
            border-right: 8px solid #c2185b;
            border-top: 5px solid transparent;
            border-bottom: 5px solid transparent;
        }

        /* ── traversal highlight ── */
        .dll-node.traversing-fwd {
            animation: dllTraverseFwd 0.55s ease both;
        }
        @keyframes dllTraverseFwd {
            0%   { box-shadow: none; border-color: #7c3aed; }
            40%  { box-shadow: 0 0 0 5px rgba(37,117,252,0.55); border-color: #2575fc; }
            100% { box-shadow: 0 0 0 0 rgba(37,117,252,0);    border-color: #2575fc; }
        }

        .dll-node.traversing-bwd {
            animation: dllTraverseBwd 0.55s ease both;
        }
        @keyframes dllTraverseBwd {
            0%   { box-shadow: none; border-color: #7c3aed; }
            40%  { box-shadow: 0 0 0 5px rgba(233,30,99,0.55); border-color: #e91e63; }
            100% { box-shadow: 0 0 0 0 rgba(233,30,99,0);      border-color: #e91e63; }
        }

        /* ── insert: drop in from top with green glow ── */
        .dll-node-wrap.inserting .dll-node {
            animation: dllInsertIn 0.48s cubic-bezier(0.34,1.56,0.64,1) both;
        }
        @keyframes dllInsertIn {
            from { opacity: 0; transform: translateY(-40px) scale(0.7); box-shadow: 0 0 0 6px rgba(16,185,129,0.55); }
            to   { opacity: 1; transform: translateY(0) scale(1); }
        }

        /* ── delete: shrink out with red glow ── */
        .dll-node-wrap.deleting .dll-node {
            animation: dllDeleteOut 0.40s ease-in forwards;
        }
        @keyframes dllDeleteOut {
            0%   { opacity: 1; transform: scale(1); }
            40%  { transform: scale(1.1); box-shadow: 0 0 0 5px rgba(239,68,68,0.5); }
            100% { opacity: 0; transform: scale(0.4) translateY(-20px); }
        }

        /* ── update: yellow pulse ── */
        .dll-node.updating {
            animation: dllUpdatePulse 0.5s ease both;
        }
        @keyframes dllUpdatePulse {
            0%   { box-shadow: 0 0 0 0 rgba(255,152,0,0); }
            40%  { box-shadow: 0 0 0 6px rgba(255,152,0,0.6); border-color: #ff9800; }
            100% { box-shadow: 0 0 0 0 rgba(255,152,0,0); }
        }

        /* op flash */
        .dll-op-flash {
            text-align: center; font-size: 11px; font-weight: 600;
            padding: 6px 10px; border-radius: 8px;
            opacity: 0; transition: opacity 0.3s;
            margin-top: 12px; min-height: 28px;
        }
        .dll-op-flash.show     { opacity: 1; }
        .dll-op-flash.insert   { background: #e8f5e9; color: #2e7d32; }
        .dll-op-flash.delete   { background: #fce4ec; color: #c62828; }
        .dll-op-flash.update   { background: #fff3e0; color: #e65100; }
        .dll-op-flash.traverse { background: #e3f2fd; color: #1565c0; }

        /* traversal direction indicator */
        .dll-dir-badge {
            display: inline-block; padding: 3px 10px;
            border-radius: 10px; font-size: 10px; font-weight: 700;
            margin: 0 auto 10px; text-align: center;
            opacity: 0; transition: opacity 0.3s;
        }
        .dll-dir-badge.show   { opacity: 1; }
        .dll-dir-badge.fwd    { background: #e3f2fd; color: #1565c0; }
        .dll-dir-badge.bwd    { background: #fce4ec; color: #c62828; }

        .dll-legend {
            display: flex; gap: 16px; justify-content: center;
            margin-bottom: 10px; flex-wrap: wrap;
        }
        .dll-legend-item {
            display: flex; align-items: center; gap: 5px;
            font-size: 10px; color: #555;
        }
        .dll-legend-box {
            width: 14px; height: 14px; border-radius: 3px;
        }
    </style>
</head>
<body>

<!-- ══ MAIN CONTAINER ══ -->
<div class="container">
    <div class="back-link"><a href="/select_linkedlist">⬅ Back</a></div>

    <h1>🔗 Doubly Linked List Visualizer
        <span class="info-icon" onclick="openInfoModal()">ℹ️ Learn and understand concept</span>
    </h1>

    <div class="badge">Time Complexity: Insert / Delete / Update → O(n)</div>

    <div class="input-card" id="inputCard">
        <div>
            <input type="number" id="arraySizeInput" placeholder="Max nodes" min="1">
            <input type="number" id="arrayCharInput" placeholder="Max characters per node" min="1">
        </div>
        <input type="hidden" id="editIndex">
        <input type="text" id="valueInput" placeholder="Enter value">
        <button class="primary" id="addUpdateBtn" onclick="addOrUpdate()">➕ Add</button>
    </div>

    <div style="display:flex;justify-content:space-between;align-items:center;">
        <h3>Doubly Linked List Elements</h3>
        <div style="margin:15px 0;display:flex;gap:8px;">
            <button class="primary" onclick="traverseForward()">➡ Forward Traverse</button>
            <button class="primary" onclick="traverseBackward()">⬅ Backward Traverse</button>
        </div>
    </div>

    <table>
        <thead>
            <tr><th>Index</th><th>Value</th><th>Actions</th></tr>
        </thead>
        <tbody id="listTable"></tbody>
    </table>

    <div id="complexityBox" style="margin-top:15px;padding:10px;border:1px solid #ccc;width:60%;background:#f9f9f9">
        <b>Last Operation</b><br>
        Time Complexity: <span id="timeComplexity">-</span><br>
        Space Complexity: <span id="spaceComplexity">O(n)</span><br>
        Time Taken (ms): <span id="timeTaken">-</span>
    </div>

    <div class="chart-card">
        <h3>📈 Operation Time Taken (ms)</h3>
        <canvas id="timeChart"></canvas>
    </div>
</div>
<!-- ══ END MAIN CONTAINER ══ -->


<!-- ══════════════════════════════════════════════════════
     DOUBLY LINKED LIST ANIMATION CARD
     (between main content and finish button)
══════════════════════════════════════════════════════ -->
<div class="dll-anim-card" id="dllAnimCard">
    <h3>🔗 Physical Doubly Linked List Memory</h3>
    <p class="dll-subtitle">
        Each node has 3 boxes:
        <b style="color:#c2185b">← PREV</b> (previous node address) ·
        <b style="color:#9c27b0">DATA</b> (value) ·
        <b style="color:#1565c0">NEXT →</b> (next node address)
    </p>

    <!-- legend -->
    <div class="dll-legend">
        <div class="dll-legend-item">
            <div class="dll-legend-box" style="background:linear-gradient(135deg,#fce4ec,#f8bbd9);border:1px solid #c2185b"></div>
            <span>PREV address</span>
        </div>
        <div class="dll-legend-item">
            <div class="dll-legend-box" style="background:linear-gradient(135deg,#f3f0ff,#ede7f6);border:1px solid #7c3aed"></div>
            <span>DATA value</span>
        </div>
        <div class="dll-legend-item">
            <div class="dll-legend-box" style="background:linear-gradient(135deg,#e3f2fd,#bbdefb);border:1px solid #1565c0"></div>
            <span>NEXT address</span>
        </div>
        <div class="dll-legend-item">
            <div style="width:24px;height:2px;background:#2575fc;position:relative;margin-top:6px;">
                <div style="position:absolute;right:-1px;top:-4px;border-left:7px solid #2575fc;border-top:4px solid transparent;border-bottom:4px solid transparent;"></div>
            </div>
            <span>→ forward link</span>
        </div>
        <div class="dll-legend-item">
            <div style="width:24px;height:2px;background:#c2185b;position:relative;margin-top:6px;">
                <div style="position:absolute;left:-1px;top:-4px;border-right:7px solid #c2185b;border-top:4px solid transparent;border-bottom:4px solid transparent;"></div>
            </div>
            <span>← backward link</span>
        </div>
    </div>

    <!-- traversal buttons inside anim card -->
    <div class="dll-traverse-row">
        <button class="dll-traverse-btn fwd" onclick="dllTraverseFwd()">➡ Animate Forward</button>
        <button class="dll-traverse-btn bwd" onclick="dllTraverseBwd()">⬅ Animate Backward</button>
    </div>

    <!-- direction badge -->
    <div style="text-align:center;">
        <span class="dll-dir-badge" id="dllDirBadge"></span>
    </div>

    <!-- capacity bar -->
    <div class="dll-cap-row">
        <span>Nodes: <b id="dllAnimUsed">0</b></span>
        <div class="dll-cap-bar-wrap">
            <div class="dll-cap-bar-fill" id="dllCapFill" style="width:0%"></div>
        </div>
        <span>Max: <b id="dllAnimCap">–</b></span>
    </div>

    <!-- THE CHAIN -->
    <div class="dll-scene" id="dllScene">
        <div class="dll-empty-msg" style="color:#ccc;font-size:12px;font-style:italic;padding:20px;text-align:center;width:100%;">
            Add nodes to see the doubly linked list appear here
        </div>
    </div>

    <!-- op flash -->
    <div class="dll-op-flash" id="dllOpFlash"></div>
</div>
<!-- ══ END ANIMATION CARD ══ -->


<!-- finish button -->
<div style="text-align:center; margin:0 0 40px;">
    <a href="/thank-you" class="thank-btn">Finish &amp; Go to Thank You Page</a>
</div>


<!-- info modal -->
<div class="modal-overlay" id="infoModal">
    <div class="modal-box">
        <div class="modal-header">
            <h3>📘 Doubly Linked List</h3>
            <span class="modal-close" onclick="closeInfoModal()">✖</span>
        </div>
        <p>A <b>Doubly Linked List</b> is a linear data structure where each node has <b>three parts</b>:</p>
        <ul>
            <li>🔹 <b>PREV</b> — memory address of the previous node (pink box, left)</li>
            <li>🔹 <b>DATA</b> — the actual value stored (purple box, middle)</li>
            <li>🔹 <b>NEXT</b> — memory address of the next node (blue box, right)</li>
        </ul>
        <p>Unlike singly linked lists, DLL allows traversal in <b>both directions</b> — forward and backward.</p>
        <p><b>Common operations:</b></p>
        <ul>
            <li>Insertion – O(n)</li>
            <li>Deletion – O(n)</li>
            <li>Update – O(n)</li>
            <li>Forward Traverse – O(n)</li>
            <li>Backward Traverse – O(n)</li>
        </ul>
        <p><b>Important:</b> HEAD node's PREV = NULL. TAIL node's NEXT = NULL.</p>
        <hr style="margin:12px 0">
        <div style="position:relative;padding-bottom:56.25%;height:0;">
            <iframe src="https://www.youtube.com/embed/JdQeNxWCguQ" title="Doubly Linked List"
                style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allowfullscreen></iframe>
        </div>
    </div>
</div>


<script>
/* ═══════════════════════════════════════════════════════
   DOUBLY LINKED LIST ANIMATION ENGINE
═══════════════════════════════════════════════════════ */
const DLL_BASE = 0x4A00;   // base memory address
let dllAnimArray = [];
let dllAnimCap   = null;

/* compute hex address for node i */
function dllAddr(i) {
    if (i < 0 || i >= dllAnimArray.length) return 'NULL';
    return '0x' + (DLL_BASE + i * 12).toString(16).toUpperCase();
}

/* full re-render of the DLL chain */
function dllRender(arr, op, changedIdx) {
    if (arr !== null) dllAnimArray = [...arr];

    const scene = document.getElementById('dllScene');

    document.getElementById('dllAnimUsed').textContent = dllAnimArray.length;
    document.getElementById('dllAnimCap').textContent  = dllAnimCap || '–';
    const pct = dllAnimCap
        ? Math.min((dllAnimArray.length / dllAnimCap) * 100, 100) : 0;
    document.getElementById('dllCapFill').style.width = pct + '%';

    scene.innerHTML = '';

    if (dllAnimArray.length === 0) {
        scene.innerHTML = `<div style="color:#ccc;font-size:12px;font-style:italic;
            padding:20px;text-align:center;width:100%;">
            Add nodes to see the doubly linked list appear here</div>`;
        return;
    }

    // NULL ← (left side)
    const leftNull = document.createElement('div');
    leftNull.className = 'dll-null';
    leftNull.textContent = 'NULL';
    scene.appendChild(leftNull);

    // backward arrow from first node to NULL
    scene.appendChild(makeDllConnector());

    // HEAD label
    const headTag = document.createElement('div');
    headTag.className = 'dll-head-tag';
    headTag.textContent = 'HEAD';
    scene.appendChild(headTag);

    dllAnimArray.forEach((val, i) => {
        const isHead    = (i === 0);
        const isLast    = (i === dllAnimArray.length - 1);
        const isNew     = (op === 'insert' && i === changedIdx);
        const isChanged = (op === 'update' && i === changedIdx);

        const prevAddr = isHead ? 'NULL' : dllAddr(i - 1);
        const nextAddr = isLast ? 'NULL'  : dllAddr(i + 1);

        // node wrapper
        const wrap = document.createElement('div');
        wrap.className = 'dll-node-wrap' + (isNew ? ' inserting' : '');

        // the node itself (3 boxes)
        const node = document.createElement('div');
        node.className = 'dll-node' +
            (isHead ? ' is-head' : '') +
            (isChanged ? ' updating' : '');

        // ── PREV box ──
        const prevBox = document.createElement('div');
        prevBox.className = 'dll-node-prev';
        prevBox.innerHTML = `
            <span class="dll-prev-label">← PREV</span>
            <span class="dll-prev-addr">${prevAddr}</span>`;

        // ── DATA box ──
        const dataBox = document.createElement('div');
        dataBox.className = 'dll-node-data';
        dataBox.innerHTML = `
            <span class="dll-data-label">DATA</span>
            <span class="dll-data-val">${val}</span>
            <span style="font-size:8px;color:#aaa;font-family:'Courier New',monospace;">${dllAddr(i)}</span>`;

        // ── NEXT box ──
        const nextBox = document.createElement('div');
        nextBox.className = 'dll-node-next';
        nextBox.innerHTML = `
            <span class="dll-next-label">NEXT →</span>
            <span class="dll-next-addr">${nextAddr}</span>`;

        node.appendChild(prevBox);
        node.appendChild(dataBox);
        node.appendChild(nextBox);
        wrap.appendChild(node);
        scene.appendChild(wrap);

        // connector between this node and the next (except after last)
        if (!isLast) {
            scene.appendChild(makeDllConnector());
        }
    });

    // TAIL label
    const tailTag = document.createElement('div');
    tailTag.className = 'dll-head-tag';
    tailTag.style.background = 'linear-gradient(135deg,#e53935,#e91e63)';
    tailTag.style.marginLeft = '6px';
    tailTag.style.marginRight = '0';
    tailTag.textContent = 'TAIL';
    scene.appendChild(tailTag);

    // forward arrow to NULL
    const fwdToNull = document.createElement('div');
    fwdToNull.className = 'dll-connector';
    const fa = document.createElement('div');
    fa.className = 'dll-arrow-fwd';
    const fl = document.createElement('div');
    fl.className = 'dll-line';
    fa.appendChild(fl);
    fwdToNull.appendChild(fa);
    scene.appendChild(fwdToNull);

    // NULL → (right side)
    const rightNull = document.createElement('div');
    rightNull.className = 'dll-null';
    rightNull.textContent = 'NULL';
    scene.appendChild(rightNull);
}

/* build a bidirectional connector (↔) */
function makeDllConnector() {
    const conn = document.createElement('div');
    conn.className = 'dll-connector';

    // forward top arrow
    const fwd = document.createElement('div');
    fwd.className = 'dll-arrow-fwd';
    const fl = document.createElement('div');
    fl.className = 'dll-line';
    fwd.appendChild(fl);

    // backward bottom arrow
    const bwd = document.createElement('div');
    bwd.className = 'dll-arrow-bwd';
    const bl = document.createElement('div');
    bl.className = 'dll-line';
    bwd.appendChild(bl);

    conn.appendChild(fwd);
    conn.appendChild(bwd);
    return conn;
}

/* flash message */
function dllFlash(type, msg) {
    const el = document.getElementById('dllOpFlash');
    el.className = 'dll-op-flash ' + type + ' show';
    el.textContent = msg;
    clearTimeout(el._t);
    el._t = setTimeout(() => el.classList.remove('show'), 2500);
}

/* direction badge */
function dllShowDir(dir) {
    const badge = document.getElementById('dllDirBadge');
    badge.className = 'dll-dir-badge ' + dir + ' show';
    badge.textContent = dir === 'fwd' ? '➡ Traversing Forward (HEAD → TAIL)' : '⬅ Traversing Backward (TAIL → HEAD)';
    clearTimeout(badge._t);
    badge._t = setTimeout(() => badge.classList.remove('show'), 3000);
}

/* ANIMATE FORWARD TRAVERSE — highlight nodes left to right */
function dllTraverseFwd() {
    if (dllAnimArray.length === 0) { dllFlash('traverse', '⚠️ List is empty'); return; }
    dllShowDir('fwd');
    const scene   = document.getElementById('dllScene');
    const nodes   = scene.querySelectorAll('.dll-node');
    const delay   = 420;   // ms between each node highlight

    nodes.forEach((node, i) => {
        setTimeout(() => {
            node.classList.remove('traversing-bwd');
            node.classList.remove('traversing-fwd');
            // force reflow to restart animation
            void node.offsetWidth;
            node.classList.add('traversing-fwd');
        }, i * delay);
    });

    dllFlash('traverse', `➡ Forward: ${dllAnimArray.join(' → ')} → NULL`);
}

/* ANIMATE BACKWARD TRAVERSE — highlight nodes right to left */
function dllTraverseBwd() {
    if (dllAnimArray.length === 0) { dllFlash('traverse', '⚠️ List is empty'); return; }
    dllShowDir('bwd');
    const scene   = document.getElementById('dllScene');
    const nodes   = Array.from(scene.querySelectorAll('.dll-node')).reverse();
    const delay   = 420;

    nodes.forEach((node, i) => {
        setTimeout(() => {
            node.classList.remove('traversing-fwd');
            node.classList.remove('traversing-bwd');
            void node.offsetWidth;
            node.classList.add('traversing-bwd');
        }, i * delay);
    });

    dllFlash('traverse', `⬅ Backward: ${[...dllAnimArray].reverse().join(' → ')} → NULL`);
}

/* delete animation: find node at index, play delete, then callback */
function dllAnimDelete(index, callback) {
    const scene = document.getElementById('dllScene');
    const wraps = scene.querySelectorAll('.dll-node-wrap');
    const target = wraps[index];
    if (target) {
        target.classList.add('deleting');
        setTimeout(callback, 420);
    } else {
        callback();
    }
}


/* ═══════════════════════════════════════════════════════
   ORIGINAL JS (unchanged logic, hooks added)
═══════════════════════════════════════════════════════ */
let isEdit = false, chart = null, timeLabels = [], timeData = [];
let MAX_NODES, MAX_CHARS, maxArraySize = null;

const charLimitInput = document.getElementById("arrayCharInput");
const valueInputBox  = document.getElementById("valueInput");

let lastAlertShown = false;
valueInputBox.addEventListener("input", function() {
    const limit = parseInt(charLimitInput.value);
    if (!limit || limit <= 0) return;
    if (this.value.length > limit) {
        if (!lastAlertShown) {
            alert("You have exceeded the character limit (" + limit + ")");
            lastAlertShown = true;
        }
        this.value = this.value.slice(0, limit);
    } else {
        lastAlertShown = false;
    }
});

function addOrUpdate() {
    const sizeInput = document.getElementById("arraySizeInput");
    const charInput = document.getElementById("arrayCharInput");
    const sizeVal   = parseInt(sizeInput.value);
    const charVal   = parseInt(charInput.value);

    if (!MAX_NODES || !MAX_CHARS) {
        if (!sizeVal || sizeVal <= 0) { alert("Enter valid max nodes"); return; }
        MAX_NODES = sizeVal; MAX_CHARS = charVal;
        maxArraySize  = MAX_NODES;
        dllAnimCap    = MAX_NODES;
        sizeInput.disabled = true; charInput.disabled = true;
        if (MAX_CHARS > 0) valueInput.maxLength = MAX_CHARS;
    }

    const value = valueInput.value.trim();
    const index = editIndex.value;
    if (!value) return alert("Enter a value");

    if (!isEdit && listTable.rows.length >= MAX_NODES) {
        alert(`Maximum ${MAX_NODES} nodes allowed`); return;
    }

    const start   = performance.now();
    const url     = isEdit ? '/doublylinkedlist/update' : '/doublylinkedlist/insert';
    const payload = isEdit ? { index: parseInt(index), value } : { value };

    fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    })
    .then(res => res.json())
    .then(data => {
        const label = isEdit ? `Update: ${value}` : `Insert: ${value}`;
        recordTime(label, start, data);

        if (isEdit) {
            dllRender(data.array, 'update', parseInt(index));
            dllFlash('update', `✏️ Updated node [${index}] → "${value}"`);
        } else {
            const newIdx = data.array.length - 1;
            dllRender(data.array, 'insert', newIdx);
            dllFlash('insert', `➕ Inserted "${value}" → node [${newIdx}] (${dllAddr(newIdx)})`);
        }
    });
}

function deleteItem(index) {
    const rowValue = document.querySelector(`#listTable tr:nth-child(${index+1}) td:nth-child(2)`).innerText;
    const start    = performance.now();

    dllAnimDelete(index, () => {
        fetch('/doublylinkedlist/delete', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ index })
        })
        .then(res => res.json())
        .then(data => {
            recordTime(`Delete: ${rowValue}`, start, data);
            dllRender(data.array, 'delete', index);
            dllFlash('delete', `🗑️ Deleted "${rowValue}" — PREV/NEXT pointers updated`);
        });
    });
}

function recordTime(label, start, data) {
    const time = (performance.now() - start).toFixed(3);
    timeLabels.push(label); timeData.push(time);
    reset(data.array); renderChart();
    document.getElementById("timeComplexity").innerText  = "O(n)";
    document.getElementById("spaceComplexity").innerText = "O(n)";
    document.getElementById("timeTaken").innerText       = time;
}

function reset(arr) {
    isEdit = false;
    valueInput.value = ""; editIndex.value = "";
    addUpdateBtn.innerText = "➕ Add";
    inputCard.classList.remove("edit-mode");
    renderTable(arr);
}

function editItem(index, value) {
    valueInput.value = value; editIndex.value = index;
    addUpdateBtn.innerText = "✏️ Update";
    inputCard.classList.add("edit-mode"); isEdit = true;
}

function renderTable(arr) {
    listTable.innerHTML = "";
    arr.forEach((v, i) => {
        const safe = String(v).replace(/'/g, "\\'");
        listTable.innerHTML += `
            <tr>
                <td>${i}</td><td>${v}</td>
                <td>
                    <button class="action-btn edit"   onclick="editItem(${i},'${safe}')">Edit</button>
                    <button class="action-btn delete" onclick="deleteItem(${i})">Delete</button>
                </td>
            </tr>`;
    });
}

function renderChart() {
    const ctx = timeChart.getContext("2d");
    if (chart) chart.destroy();
    const colors    = ["blue","red","yellow","purple","pink","green","brown"];
    const barColors = timeData.map((_, i) => colors[i % colors.length]);
    chart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: timeLabels,
            datasets: [{ label: 'Time (ms)', data: timeData, backgroundColor: barColors, borderWidth: 2 }]
        },
        options: { responsive: true, scales: { y: { beginAtZero: true } } }
    });
}

/* ── traverseForward / traverseBackward (original backend calls) ── */
function traverseForward() {
    fetch('/doublylinkedlist/forward')
    .then(res => res.json())
    .then(data => {
        renderTable(data.array);
        reorderChartByNodeOrder(data.array);
        document.getElementById("timeComplexity").innerText  = "O(n)";
        document.getElementById("spaceComplexity").innerText = "O(n)";
        document.getElementById("timeTaken").innerText       = "-";
        // also animate in the visual
        dllRender(data.array, null, -1);
        dllTraverseFwd();
    });
}

function traverseBackward() {
    fetch('/doublylinkedlist/backward')
    .then(res => res.json())
    .then(data => {
        renderTable(data.array);
        reorderChartByNodeOrder(data.array);
        document.getElementById("timeComplexity").innerText  = "O(n)";
        document.getElementById("spaceComplexity").innerText = "O(n)";
        document.getElementById("timeTaken").innerText       = "-";
        dllRender(data.array, null, -1);
        dllTraverseBwd();
    });
}

function reorderChartByNodeOrder(newOrderArr) {
    const labelMap = {};
    timeLabels.forEach((label, i) => {
        const parts = label.split(":");
        const val   = parts.length > 1 ? parts[1].trim() : label;
        labelMap[val] = i;
    });
    const newLabels = [], newData = [];
    newOrderArr.forEach(v => {
        const key = String(v);
        if (labelMap[key] !== undefined) {
            newLabels.push(timeLabels[labelMap[key]]);
            newData.push(timeData[labelMap[key]]);
        }
    });
    if (newLabels.length === timeLabels.length) {
        timeLabels = newLabels; timeData = newData;
    }
    renderChart();
}

window.onload = () => {
    fetch('/doublylinkedlist/data')
    .then(res => res.json())
    .then(data => {
        renderTable(data.array);
        dllRender(data.array, null, -1);
    });
};

function openInfoModal()  { document.getElementById("infoModal").style.display = "flex"; }
function closeInfoModal() { document.getElementById("infoModal").style.display = "none"; }
</script>
</body>
</html>