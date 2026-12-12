import json
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

import ui_theme as theme
import ui_components as comp
from algorithms import run_fcfs, run_round_robin, run_priority
from data_structures import LinkedQueue, LinkedPriorityQueue


# ==============================================================================
# LINKED-LIST READY QUEUE SNAPSHOT TRACER
# ==============================================================================
def extract_queue_pids(queue_obj):
    """Read node PIDs from LinkedQueue or LinkedPriorityQueue without mutating it."""
    pids = []
    node = queue_obj.front if hasattr(queue_obj, "front") else queue_obj.head
    while node is not None:
        pids.append(str(node.data["pid"]))
        node = node.next
    return pids


def build_ready_queue_snapshots(processes, algo, quantum, gantt):
    """Capture the exact Ready Queue linked-list state after each Gantt slice."""
    if len(processes) == 0 or len(gantt) == 0:
        return []

    procs = []
    for idx, p in enumerate(processes):
        procs.append({
            "pid": str(p["pid"]),
            "arrival": int(p["arrival"]),
            "burst": int(p["burst"]),
            "priority": int(p["priority"]),
            "remaining": int(p["burst"]),
            "order": idx,
        })

    by_pid = {p["pid"]: p for p in procs}
    sorted_procs = sorted(procs, key=lambda item: (item["arrival"], item["order"]))

    use_pq = (algo == "Priority")
    queue = LinkedPriorityQueue() if use_pq else LinkedQueue()
    idx = 0
    total = len(sorted_procs)
    snapshots = []

    while idx < total and sorted_procs[idx]["arrival"] <= 0:
        item = sorted_procs[idx]
        if use_pq:
            queue.enqueue(item, (item["priority"], item["arrival"], item["order"]))
        else:
            queue.enqueue(item)
        idx += 1

    for block in gantt:
        pid = block["pid"]
        end_t = block["end"]
        duration = end_t - block["start"]

        if pid != "Idle":
            queue.dequeue()
            by_pid[pid]["remaining"] -= duration

        while idx < total and sorted_procs[idx]["arrival"] <= end_t:
            item = sorted_procs[idx]
            if use_pq:
                queue.enqueue(item, (item["priority"], item["arrival"], item["order"]))
            else:
                queue.enqueue(item)
            idx += 1

        if pid != "Idle" and algo == "RR" and by_pid[pid]["remaining"] > 0:
            queue.enqueue(by_pid[pid])

        snapshots.append(extract_queue_pids(queue))

    return snapshots


# ==============================================================================
# HTML + CLIENT STUDIO CONTROLLER
# ==============================================================================
def build_dashboard_html():
    swatches_json = json.dumps(theme.PROCESS_SWATCHES)
    css = theme.get_css_styles()
    masthead = comp.render_masthead()
    left_panel = comp.render_left_panel()
    right_panel = comp.render_right_panel()

    script = r"""
    <script>
        const SWATCHES = __SWATCHES_JSON__;

        let processes = [
            { pid: "P1", arrival: 0, burst: 4, priority: 3 },
            { pid: "P2", arrival: 1, burst: 3, priority: 1 },
            { pid: "P3", arrival: 2, burst: 2, priority: 2 },
            { pid: "P4", arrival: 3, burst: 1, priority: 1 }
        ];

        let selectedAlgo = "FCFS";
        let stepDelayMs = 230;
        let simPayload = null;
        let visibleCount = 0;
        let focusPid = null;
        let timerId = null;
        let zoomLevel = 1.0;
        let toastId = null;

        function getSwatch(pid) {
            const idx = processes.findIndex(p => p.pid === pid);
            return SWATCHES[(idx >= 0 ? idx : 0) % SWATCHES.length];
        }

        function showToast(text) {
            const el = document.getElementById("toast-pill");
            el.textContent = text;
            el.classList.add("show");
            clearTimeout(toastId);
            toastId = setTimeout(() => el.classList.remove("show"), 2300);
        }

        function markInputError(id, msg) {
            const el = document.getElementById(id);
            el.classList.remove("error");
            void el.offsetWidth;
            el.classList.add("error");
            el.focus();
            showToast(msg);
        }

        // Render Unified Process + Metrics Table
        function renderLedger() {
            const box = document.getElementById("ledger-box");
            if (processes.length === 0) {
                box.innerHTML = `<div class="empty-msg">Queue is empty. Select <strong>Standard</strong>, <strong>Convoy</strong>, or add a process above.</div>`;
                return;
            }

            const resMap = {};
            if (simPayload && visibleCount === simPayload.gantt.length) {
                simPayload.results.forEach(r => { resMap[r.pid] = r; });
            }

            let html = "";
            processes.forEach(p => {
                const sw = getSwatch(p.pid);
                const r = resMap[p.pid];
                const isActive = focusPid === p.pid ? "active-row" : "";

                const fin = r ? `<span class="metric-bold">${r.finish}</span>` : "&mdash;";
                const tat = r ? `<span class="metric-bold">${r.turnaround}</span>` : "&mdash;";
                const wait = r
                    ? `<span class="wait-tag ${r.waiting === 0 ? "wait-zero" : "wait-delay"}">${r.waiting}</span>`
                    : "&mdash;";

                html += `
                    <tr class="${isActive}" onclick="toggleFocusPid('${p.pid}')">
                        <td>
                            <span class="pid-pill" style="background:${sw.fill}; color:${sw.ink};">
                                ${p.pid}
                            </span>
                        </td>
                        <td>${p.arrival}</td>
                        <td>${p.burst}</td>
                        <td>${p.priority}</td>
                        <td>${fin}</td>
                        <td>${tat}</td>
                        <td>${wait}</td>
                        <td style="text-align:center;">
                            <button type="button" class="row-remove" title="Remove ${p.pid}" onclick="deletePid(event, '${p.pid}')">&times;</button>
                        </td>
                    </tr>`;
            });

            box.innerHTML = `
                <table>
                    <thead>
                        <tr>
                            <th>PID</th>
                            <th>Arr</th>
                            <th>Burst</th>
                            <th>Prio</th>
                            <th>End</th>
                            <th>TAT</th>
                            <th>Wait</th>
                            <th style="width:28px;"></th>
                        </tr>
                    </thead>
                    <tbody>${html}</tbody>
                </table>`;
        }

        function toggleFocusPid(pid) {
            focusPid = (focusPid === pid) ? null : pid;
            renderLedger();
            renderGantt();
        }

        function deletePid(ev, pid) {
            ev.stopPropagation();
            processes = processes.filter(p => p.pid !== pid);
            if (focusPid === pid) focusPid = null;
            if (processes.length === 0) {
                simPayload = null;
                visibleCount = 0;
                renderAll();
            } else {
                runSimulation(true);
            }
            showToast(`Removed ${pid}`);
        }

        // Render Singly Linked List Ready Queue Nodes
        function renderPointerTrack(pids) {
            const track = document.getElementById("pointer-track");
            const dsLabel = document.getElementById("ds-label");
            dsLabel.textContent = selectedAlgo === "Priority" ? "Sorted LinkedPriorityQueue" : "FIFO LinkedQueue";

            let html = `<span class="node-anchor anchor-head">HEAD</span><span class="ptr-arrow">&rarr;</span>`;
            (pids || []).forEach(pid => {
                const sw = getSwatch(pid);
                html += `
                    <div class="mem-node">
                        <span class="mem-data" style="background:${sw.fill}; color:${sw.ink};">${pid}</span>
                        <span class="mem-ptr">next</span>
                    </div>
                    <span class="ptr-arrow">&rarr;</span>`;
            });
            html += `<span class="node-anchor anchor-null">NULL</span>`;
            track.innerHTML = html;
        }

        // Render Gantt Chart inside Nocturnal Hero Deck
        function renderGantt() {
            const canvas = document.getElementById("gantt-canvas");
            const regPid = document.getElementById("reg-pid");
            const regClock = document.getElementById("reg-clock");
            const regSlices = document.getElementById("reg-slices");

            if (!simPayload || simPayload.gantt.length === 0 || visibleCount === 0) {
                canvas.style.width = "100%";
                canvas.innerHTML = `<div class="empty-msg" style="color:var(--mint); padding-top:56px;">Add processes on the left and click <strong>Simulate</strong>.</div>`;
                regPid.textContent = "IDLE";
                regClock.textContent = "0";
                regSlices.textContent = "0/0";
                renderPointerTrack([]);
                return;
            }

            const blocks = simPayload.gantt;
            const totalTicks = Math.max(1, blocks[blocks.length - 1].end);
            const wellW = document.getElementById("gantt-well").clientWidth - 40;
            const pxPerTick = Math.max(34, (wellW / totalTicks)) * zoomLevel;
            const totalW = Math.max(wellW + 40, totalTicks * pxPerTick + 48);
            canvas.style.width = totalW + "px";

            let ruler = `<div class="time-ruler">`;
            const step = pxPerTick >= 28 ? 1 : (pxPerTick >= 14 ? 2 : 5);
            for (let t = 0; t <= totalTicks; t += step) {
                const x = 18 + t * pxPerTick;
                ruler += `<div class="ruler-mark" style="left:${x}px;"><span class="ruler-num">${t}</span></div>`;
            }
            ruler += `</div>`;

            let lane = `<div class="gantt-lane">`;
            let needleX = 18;
            let curTick = 0;
            let activeBlock = blocks[visibleCount - 1];

            for (let i = 0; i < visibleCount; i++) {
                const b = blocks[i];
                const left = 18 + b.start * pxPerTick;
                const width = Math.max(28, (b.end - b.start) * pxPerTick - 3);
                needleX = left + width;
                curTick = b.end;

                const isCursor = (visibleCount < blocks.length && i === visibleCount - 1) ? "cursor-focus" : "";
                const isDim = (focusPid && b.pid !== focusPid) ? "dimmed" : "";

                if (b.pid === "Idle") {
                    lane += `
                        <div class="exec-block idle-slot ${isCursor} ${isDim}"
                             style="left:${left}px; width:${width}px;"
                             onclick="jumpToSlice(${i + 1})"
                             onmousemove="showHoverCard(event, ${i})"
                             onmouseleave="hideHoverCard()">
                            <span class="exec-pid" style="font-size:11px;">IDLE</span>
                            <span class="exec-span">${b.start}&rarr;${b.end}</span>
                        </div>`;
                } else {
                    const sw = getSwatch(b.pid);
                    lane += `
                        <div class="exec-block ${isCursor} ${isDim}"
                             style="left:${left}px; width:${width}px; background:${sw.fill}; color:${sw.ink};"
                             onclick="jumpToSlice(${i + 1})"
                             onmousemove="showHoverCard(event, ${i})"
                             onmouseleave="hideHoverCard()">
                            <span class="exec-pid">${b.pid}</span>
                            <span class="exec-span">${b.start}&rarr;${b.end}</span>
                        </div>`;
                }
            }

            if (visibleCount < blocks.length) {
                lane += `
                    <div class="cursor-needle" style="left:${needleX}px;">
                        <span class="cursor-flag">t=${curTick}</span>
                    </div>`;
            }

            lane += `</div>`;
            canvas.innerHTML = ruler + lane;

            regPid.textContent = activeBlock ? activeBlock.pid.toUpperCase() : "IDLE";
            regClock.textContent = `${curTick}t`;
            regSlices.textContent = `${visibleCount}/${blocks.length}`;

            const snapIdx = Math.min(visibleCount - 1, simPayload.snapshots.length - 1);
            renderPointerTrack(snapIdx >= 0 ? simPayload.snapshots[snapIdx] : []);
        }

        function jumpToSlice(count) {
            clearInterval(timerId);
            visibleCount = count;
            renderAll();
        }

        // Update KPI Cards & Side-by-Side Policy Comparison
        function renderSummaryAndBenchmark() {
            if (!simPayload || simPayload.results.length === 0 || visibleCount < simPayload.gantt.length) {
                document.getElementById("kpi-wait").textContent = "0.00";
                document.getElementById("kpi-tat").textContent = "0.00";
                const curClock = (simPayload && visibleCount > 0) ? simPayload.gantt[visibleCount - 1].end : 0;
                document.getElementById("kpi-util").textContent = "0%";
                document.getElementById("sub-util").textContent = `Clock: ${curClock}t`;
            } else {
                const n = simPayload.results.length;
                const sumW = simPayload.results.reduce((s, r) => s + r.waiting, 0);
                const sumT = simPayload.results.reduce((s, r) => s + r.turnaround, 0);
                const totalClock = simPayload.gantt[simPayload.gantt.length - 1].end;
                const busy = simPayload.gantt.filter(b => b.pid !== "Idle").reduce((s, b) => s + (b.end - b.start), 0);
                const util = totalClock > 0 ? ((busy / totalClock) * 100).toFixed(0) : "0";

                document.getElementById("kpi-wait").textContent = (sumW / n).toFixed(2);
                document.getElementById("sub-wait").textContent = `${sumW} / ${n} procs`;

                document.getElementById("kpi-tat").textContent = (sumT / n).toFixed(2);
                document.getElementById("sub-tat").textContent = `${sumT} / ${n} procs`;

                document.getElementById("kpi-util").textContent = `${util}%`;
                document.getElementById("sub-util").textContent = `${busy}/${totalClock} busy ticks`;
            }

            // Policy Benchmark Bars
            const cmpBox = document.getElementById("compare-bars");
            if (!simPayload || !simPayload.benchmark) {
                cmpBox.innerHTML = `<div style="font-size:11px; color:var(--ink-muted); padding:8px 0;">Add processes to compare FCFS, RR &amp; Priority.</div>`;
                return;
            }

            const bm = simPayload.benchmark;
            const maxWait = Math.max(0.1, ...bm.map(item => item.avg_wait));
            const colors = { FCFS: "#114C5A", RR: "#FF9932", Priority: "#FFC801" };

            cmpBox.innerHTML = bm.map(item => {
                const pct = Math.max(6, (item.avg_wait / maxWait) * 100);
                const activeMark = item.algo === selectedAlgo ? " *" : "";
                return `
                    <div class="cmp-row">
                        <span class="cmp-label">${item.algo}${activeMark}</span>
                        <div class="cmp-track">
                            <div class="cmp-fill" style="width:${pct}%; background:${colors[item.algo]};"></div>
                        </div>
                        <span class="cmp-val">${item.avg_wait.toFixed(2)}t</span>
                    </div>`;
            }).join("");
        }

        function renderAll() {
            renderLedger();
            renderGantt();
            renderSummaryAndBenchmark();
        }

        // Hover Tooltip
        function showHoverCard(ev, idx) {
            const b = simPayload.gantt[idx];
            const tip = document.getElementById("hover-card");
            const dur = b.end - b.start;
            if (b.pid === "Idle") {
                tip.textContent = `CPU IDLE  |  ${b.start} -> ${b.end} (${dur} ticks)`;
            } else {
                const m = simPayload.results.find(r => r.pid === b.pid) || {};
                tip.textContent = `${b.pid}  |  ${b.start} -> ${b.end} (${dur}t)  |  Wait: ${m.waiting ?? "-"}  |  TAT: ${m.turnaround ?? "-"}`;
            }
            tip.style.left = (ev.clientX + 14) + "px";
            tip.style.top = (ev.clientY + 14) + "px";
            tip.style.opacity = "1";
        }

        function hideHoverCard() {
            document.getElementById("hover-card").style.opacity = "0";
        }

        // Backend Simulation Call
        async function runSimulation(instant = false) {
            clearInterval(timerId);
            if (processes.length === 0) {
                showToast("Add at least one process first");
                return;
            }

            const qStr = document.getElementById("in-quantum").value.trim();
            if (selectedAlgo === "RR" && (!/^\d+$/.test(qStr) || parseInt(qStr, 10) < 1)) {
                markInputError("in-quantum", "Quantum must be >= 1");
                return;
            }

            const response = await fetch("/api/simulate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    processes: processes,
                    algo: selectedAlgo,
                    quantum: parseInt(qStr || "2", 10)
                })
            });
            simPayload = await response.json();

            if (instant || stepDelayMs === 0) {
                visibleCount = simPayload.gantt.length;
                renderAll();
                return;
            }

            visibleCount = 0;
            renderAll();

            timerId = setInterval(() => {
                visibleCount += 1;
                if (visibleCount >= simPayload.gantt.length) {
                    clearInterval(timerId);
                    timerId = null;
                }
                renderAll();
            }, stepDelayMs);
        }

        // Insert Process Handler
        function insertProcess() {
            const pidEl = document.getElementById("in-pid");
            const arrEl = document.getElementById("in-arrival");
            const bstEl = document.getElementById("in-burst");
            const priEl = document.getElementById("in-priority");

            const pid = pidEl.value.trim();
            const arr = arrEl.value.trim();
            const bst = bstEl.value.trim();
            const pri = priEl.value.trim();

            if (!pid) return markInputError("in-pid", "Enter a Process ID");
            if (processes.some(p => p.pid === pid)) return markInputError("in-pid", `${pid} already exists`);
            if (!/^\d+$/.test(arr)) return markInputError("in-arrival", "Arrival must be >= 0");
            if (!/^\d+$/.test(bst) || parseInt(bst, 10) < 1) return markInputError("in-burst", "Burst must be >= 1");
            if (!/^\d+$/.test(pri)) return markInputError("in-priority", "Priority must be >= 0");

            processes.push({
                pid: pid,
                arrival: parseInt(arr, 10),
                burst: parseInt(bst, 10),
                priority: parseInt(pri, 10)
            });

            [pidEl, arrEl, bstEl, priEl].forEach(el => {
                el.value = "";
                el.classList.remove("error");
            });
            pidEl.placeholder = `P${processes.length + 1}`;
            pidEl.focus();

            runSimulation(true);
            showToast(`Added ${pid}`);
        }

        // Event Bindings
        document.getElementById("btn-add").onclick = insertProcess;
        document.getElementById("btn-run").onclick = () => runSimulation(false);

        document.getElementById("btn-step").onclick = async () => {
            clearInterval(timerId);
            if (!simPayload || visibleCount >= simPayload.gantt.length) {
                const qStr = document.getElementById("in-quantum").value.trim() || "2";
                const res = await fetch("/api/simulate", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ processes, algo: selectedAlgo, quantum: parseInt(qStr, 10) })
                });
                simPayload = await res.json();
                visibleCount = 0;
            }
            visibleCount = Math.min(simPayload.gantt.length, visibleCount + 1);
            renderAll();
        };

        document.getElementById("scrub-prev").onclick = () => {
            if (!simPayload) return;
            clearInterval(timerId);
            visibleCount = Math.max(1, visibleCount - 1);
            renderAll();
        };

        document.getElementById("scrub-next").onclick = () => {
            if (!simPayload) return;
            clearInterval(timerId);
            visibleCount = Math.min(simPayload.gantt.length, visibleCount + 1);
            renderAll();
        };

        document.getElementById("preset-std").onclick = () => {
            processes = [
                { pid: "P1", arrival: 0, burst: 4, priority: 3 },
                { pid: "P2", arrival: 1, burst: 3, priority: 1 },
                { pid: "P3", arrival: 2, burst: 2, priority: 2 },
                { pid: "P4", arrival: 3, burst: 1, priority: 1 }
            ];
            focusPid = null;
            runSimulation(true);
            showToast("Loaded Standard 4-process benchmark");
        };

        document.getElementById("preset-convoy").onclick = () => {
            processes = [
                { pid: "P1", arrival: 0, burst: 9, priority: 4 },
                { pid: "P2", arrival: 1, burst: 2, priority: 1 },
                { pid: "P3", arrival: 2, burst: 1, priority: 2 },
                { pid: "P4", arrival: 3, burst: 2, priority: 1 }
            ];
            focusPid = null;
            runSimulation(true);
            showToast("Loaded Convoy Effect demo workload");
        };

        document.getElementById("btn-random").onclick = () => {
            let n = processes.length + 1;
            while (processes.some(p => p.pid === `P${n}`)) n++;
            const maxArr = processes.reduce((m, p) => Math.max(m, p.arrival), 0);
            processes.push({
                pid: `P${n}`,
                arrival: maxArr + Math.floor(Math.random() * 3),
                burst: 1 + Math.floor(Math.random() * 5),
                priority: 1 + Math.floor(Math.random() * 4)
            });
            runSimulation(true);
            showToast(`Appended P${n}`);
        };

        document.getElementById("btn-clear").onclick = () => {
            clearInterval(timerId);
            processes = [];
            simPayload = null;
            visibleCount = 0;
            focusPid = null;
            document.getElementById("in-pid").placeholder = "P1";
            renderAll();
            showToast("Queue cleared");
        };

        // Policy Glider Tabs
        document.querySelectorAll(".policy-btn").forEach(btn => {
            btn.onclick = () => {
                document.querySelectorAll(".policy-btn").forEach(b => b.classList.remove("active"));
                btn.classList.add("active");
                const idx = parseInt(btn.dataset.idx, 10);
                document.getElementById("policy-glider").style.transform = `translateX(${idx * 100}%)`;

                selectedAlgo = btn.dataset.algo;
                const qWrap = document.getElementById("quantum-wrap");
                if (selectedAlgo === "RR") qWrap.classList.remove("locked");
                else qWrap.classList.add("locked");

                if (processes.length > 0) runSimulation(true);
            };
        });

        // Quantum Stepper
        document.getElementById("q-dec").onclick = () => {
            const inp = document.getElementById("in-quantum");
            inp.value = Math.max(1, (parseInt(inp.value, 10) || 2) - 1);
            if (selectedAlgo === "RR" && processes.length > 0) runSimulation(true);
        };
        document.getElementById("q-inc").onclick = () => {
            const inp = document.getElementById("in-quantum");
            inp.value = (parseInt(inp.value, 10) || 2) + 1;
            if (selectedAlgo === "RR" && processes.length > 0) runSimulation(true);
        };

        // Speed Toggle
        document.querySelectorAll(".spd-btn").forEach(btn => {
            btn.onclick = () => {
                document.querySelectorAll(".spd-btn").forEach(b => b.classList.remove("active"));
                btn.classList.add("active");
                stepDelayMs = parseInt(btn.dataset.ms, 10);
            };
        });

        // Zoom Controls
        document.getElementById("zoom-in").onclick = () => { zoomLevel = Math.min(2.5, zoomLevel * 1.2); renderGantt(); };
        document.getElementById("zoom-out").onclick = () => { zoomLevel = Math.max(0.65, zoomLevel * 0.85); renderGantt(); };
        document.getElementById("zoom-reset").onclick = () => { zoomLevel = 1.0; renderGantt(); };

        // Enter Key on Inputs
        ["in-pid", "in-arrival", "in-burst", "in-priority"].forEach(id => {
            document.getElementById(id).addEventListener("keydown", e => {
                if (e.key === "Enter") insertProcess();
            });
        });

        // Initial Render
        runSimulation(true);
    </script>
    """.replace("__SWATCHES_JSON__", swatches_json)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>CPU Scheduler Telemetry Studio</title>
    <style>{css}</style>
</head>
<body>
    {masthead}
    <main class="workbench">
        {left_panel}
        {right_panel}
    </main>
    <div id="hover-card" class="hover-card"></div>
    <div id="toast-pill" class="toast-pill"></div>
    {script}
</body>
</html>"""


# ==============================================================================
# BUILT-IN HTTP SERVER BRIDGE
# ==============================================================================
class SchedulerRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = build_dashboard_html().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/api/simulate":
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))

            processes = payload.get("processes", [])
            algo = payload.get("algo", "FCFS")
            quantum = int(payload.get("quantum", 2))

            def clone_procs():
                return [dict(p) for p in processes]

            if algo == "FCFS":
                gantt, results = run_fcfs(clone_procs())
            elif algo == "RR":
                gantt, results = run_round_robin(clone_procs(), quantum)
            else:
                gantt, results = run_priority(clone_procs())

            snapshots = build_ready_queue_snapshots(clone_procs(), algo, quantum, gantt)

            # Compute side-by-side average wait across all 3 policies for the live benchmark bar
            benchmark = []
            for name, fn in [
                ("FCFS", lambda: run_fcfs(clone_procs())),
                ("RR", lambda: run_round_robin(clone_procs(), quantum)),
                ("Priority", lambda: run_priority(clone_procs())),
            ]:
                _, res_list = fn()
                avg_w = (sum(r["waiting"] for r in res_list) / len(res_list)) if res_list else 0.0
                benchmark.append({"algo": name, "avg_wait": round(avg_w, 2)})

            resp = json.dumps({
                "gantt": gantt,
                "results": results,
                "snapshots": snapshots,
                "benchmark": benchmark,
            }).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(resp)))
            self.end_headers()
            self.wfile.write(resp)
        else:
            self.send_response(404)
            self.end_headers()


def start_dashboard():
    server = HTTPServer(("127.0.0.1", 0), SchedulerRequestHandler)
    port = server.server_address[1]
    url = f"http://127.0.0.1:{port}"
    print(f"CPU Scheduler Telemetry Studio running at {url}")
    threading.Timer(0.25, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()