# ==============================================================================
# CRISP GEOMETRIC SVG ICONS
# ==============================================================================
ICONS = {
    "chip": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/></svg>',
    "play": '<svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><polygon points="6 4 20 12 6 20 6 4"/></svg>',
    "step": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 4 15 12 5 20 5 4" fill="currentColor"/><line x1="19" y1="5" x2="19" y2="19"/></svg>',
    "plus": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
}


def svg(name):
    return ICONS.get(name, "")


# ==============================================================================
# MODULAR HTML LAYOUT SECTIONS
# ==============================================================================
def render_masthead():
    return f"""
    <header class="masthead">
        <div class="brand">
            <div class="brand-badge">{svg("chip")}</div>
            <div>
                <span class="brand-title">CPU Scheduler Telemetry Studio</span>
                <span class="brand-sub">LinkedQueue &amp; LinkedPriorityQueue Kernel</span>
            </div>
        </div>

        <div class="policy-deck">
            <div class="policy-tabs">
                <div class="policy-glider" id="policy-glider"></div>
                <button type="button" class="policy-btn active" data-algo="FCFS" data-idx="0">FCFS</button>
                <button type="button" class="policy-btn" data-algo="RR" data-idx="1">Round Robin</button>
                <button type="button" class="policy-btn" data-algo="Priority" data-idx="2">Priority</button>
            </div>
            <div class="quantum-control locked" id="quantum-wrap">
                <span>Q=</span>
                <div class="q-box">
                    <button type="button" class="q-adj" id="q-dec">-</button>
                    <input id="in-quantum" class="q-val" type="text" value="2">
                    <button type="button" class="q-adj" id="q-inc">+</button>
                </div>
            </div>
        </div>

        <div class="transport-bar">
            <div class="speed-group" title="Simulation playback speed">
                <button type="button" class="spd-btn active" data-ms="230">1x</button>
                <button type="button" class="spd-btn" data-ms="90">2x</button>
                <button type="button" class="spd-btn" data-ms="0">Instant</button>
            </div>
            <button type="button" id="btn-step" class="btn btn-saffron">
                {svg("step")}
                <span>Step</span>
            </button>
            <button type="button" id="btn-run" class="btn btn-forsythia">
                {svg("play")}
                <span>Simulate</span>
            </button>
        </div>
    </header>
    """


def render_left_panel():
    return f"""
    <section class="left-col">
        <div class="panel composer">
            <div class="panel-head">
                <span class="panel-title"><span class="title-pip"></span>Process Composer</span>
                <div class="preset-strip">
                    <button type="button" id="preset-std" class="btn btn-sm" title="Balanced 4-process workload">Standard</button>
                    <button type="button" id="preset-convoy" class="btn btn-sm" title="Long P1 followed by short jobs">Convoy</button>
                    <button type="button" id="btn-random" class="btn btn-sm" title="Append random process">+ Rand</button>
                </div>
            </div>

            <div class="input-grid">
                <div class="field">
                    <label for="in-pid">PID</label>
                    <input id="in-pid" type="text" placeholder="P5" autocomplete="off">
                </div>
                <div class="field">
                    <label for="in-arrival">Arrival</label>
                    <input id="in-arrival" type="text" placeholder="0" autocomplete="off">
                </div>
                <div class="field">
                    <label for="in-burst">Burst</label>
                    <input id="in-burst" type="text" placeholder="3" autocomplete="off">
                </div>
                <div class="field">
                    <label for="in-priority">Priority</label>
                    <input id="in-priority" type="text" placeholder="1" autocomplete="off">
                </div>
            </div>

            <button type="button" id="btn-add" class="btn btn-nocturnal">
                {svg("plus")}
                <span>Add Process to Queue</span>
            </button>
        </div>

        <div class="panel ledger">
            <div class="panel-head">
                <span class="panel-title"><span class="title-pip" style="background:var(--saffron);"></span>Workload &amp; Metrics Ledger</span>
                <button type="button" id="btn-clear" class="btn btn-sm">Clear All</button>
            </div>
            <div id="ledger-box" class="table-box"></div>
        </div>
    </section>
    """


def render_right_panel():
    return """
    <section class="right-col">
        <div class="hero-deck">
            <div class="hero-top">
                <div class="hero-title">
                    <span>CPU Execution Timeline</span>
                    <div class="cpu-register">
                        <div class="reg-item"><span class="reg-key">ACTIVE:</span><span class="reg-val" id="reg-pid">IDLE</span></div>
                        <div class="reg-item"><span class="reg-key">CLOCK:</span><span class="reg-val" id="reg-clock">0</span></div>
                        <div class="reg-item"><span class="reg-key">SLICES:</span><span class="reg-val" id="reg-slices">0/0</span></div>
                    </div>
                </div>
                <div class="hero-zoom">
                    <button type="button" id="zoom-out" class="dark-chip">Zoom -</button>
                    <button type="button" id="zoom-reset" class="dark-chip">100%</button>
                    <button type="button" id="zoom-in" class="dark-chip">Zoom +</button>
                </div>
            </div>

            <div id="gantt-well" class="gantt-well">
                <div id="gantt-canvas" class="gantt-canvas"></div>
            </div>

            <div class="deck-footer">
                <span id="deck-caption" class="deck-caption">Click any execution block or scrub slices to inspect queue pointers</span>
                <div style="display:flex; gap:6px;">
                    <button type="button" id="scrub-prev" class="dark-chip">&larr; Prev Slice</button>
                    <button type="button" id="scrub-next" class="dark-chip">Next Slice &rarr;</button>
                </div>
            </div>
        </div>

        <div class="queue-panel">
            <div class="panel-head" style="margin-bottom:0;">
                <span class="panel-title"><span class="title-pip" style="background:var(--nocturnal);"></span>Kernel Ready Queue (Singly Linked List Nodes)</span>
                <span id="ds-label" style="font-family:var(--font-mono); font-size:11px; font-weight:800; color:var(--nocturnal);">FIFO LinkedQueue</span>
            </div>
            <div id="pointer-track" class="pointer-track"></div>
        </div>

        <div class="bottom-grid">
            <div class="kpi-trio">
                <div class="kpi-box">
                    <div class="kpi-stripe" style="background:var(--forsythia);"></div>
                    <div class="kpi-name">Avg Waiting</div>
                    <div class="kpi-num" id="kpi-wait">0.00</div>
                    <div class="kpi-sub" id="sub-wait">ticks / proc</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-stripe" style="background:var(--saffron);"></div>
                    <div class="kpi-name">Avg Turnaround</div>
                    <div class="kpi-num" id="kpi-tat">0.00</div>
                    <div class="kpi-sub" id="sub-tat">ticks / proc</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-stripe" style="background:var(--nocturnal);"></div>
                    <div class="kpi-name">CPU Utilization</div>
                    <div class="kpi-num" id="kpi-util">0%</div>
                    <div class="kpi-sub" id="sub-util">0 busy ticks</div>
                </div>
            </div>

            <div class="compare-card">
                <div class="panel-head" style="margin-bottom:2px;">
                    <span class="panel-title" style="font-size:12px;"><span class="title-pip" style="background:var(--forsythia);"></span>Live Policy Benchmark (Avg Wait)</span>
                    <span style="font-family:var(--font-mono); font-size:10px; color:var(--ink-muted);">Lower = Better</span>
                </div>
                <div id="compare-bars"></div>
            </div>
        </div>
    </section>
    """