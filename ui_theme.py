# ==============================================================================
# BESPOKE 6-COLOR EDITORIAL & HARDWARE TELEMETRY PALETTE
# ==============================================================================
ARCTIC_POWDER = "#F1F6F4"   # Primary crisp light canvas
MYSTIC_MINT = "#D9E8E3"     # Secondary recessed panels, headers & wells
FORSYTHIA = "#FFC801"       # Primary focal CTA, active tab & playhead spark
DEEP_SAFFRON = "#FF9932"    # Preemption, step controls & secondary highlight
NOCTURNAL = "#114C5A"       # Deep petrol teal execution deck & active surfaces
OCEANIC_NOIR = "#172B36"    # Primary obsidian-slate ink, masthead & borders

# Harmonized 8-process palette calibrated to your 6-color system
PROCESS_SWATCHES = [
    {"fill": "#114C5A", "soft": "#D9E8E3", "ink": "#FFFFFF", "accent": "#FFC801"},  # Nocturnal
    {"fill": "#FF9932", "soft": "#FFF0DF", "ink": "#172B36", "accent": "#172B36"},  # Deep Saffron
    {"fill": "#FFC801", "soft": "#FFF8D6", "ink": "#172B36", "accent": "#114C5A"},  # Forsythia
    {"fill": "#1F6E7D", "soft": "#DCF0F2", "ink": "#FFFFFF", "accent": "#FFC801"},  # Deep Lagoon
    {"fill": "#D96B27", "soft": "#FCE8DC", "ink": "#FFFFFF", "accent": "#FFF8D6"},  # Burnt Saffron
    {"fill": "#2C5E6B", "soft": "#E1ECEF", "ink": "#FFFFFF", "accent": "#FF9932"},  # Slate Petrol
    {"fill": "#E0A800", "soft": "#FDF4D7", "ink": "#172B36", "accent": "#172B36"},  # Warm Gold
    {"fill": "#3B7A75", "soft": "#DFEFEA", "ink": "#FFFFFF", "accent": "#FFC801"},  # Botanical Teal
]


# ==============================================================================
# STYLESHEET GENERATOR
# ==============================================================================
def get_css_styles():
    """Return the complete CSS stylesheet built from the 6-color palette."""
    return r"""
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }

    :root {
        --arctic: #F1F6F4;
        --mint: #D9E8E3;
        --mint-border: #B8CFC7;
        --forsythia: #FFC801;
        --forsythia-hover: #F2BC00;
        --saffron: #FF9932;
        --saffron-soft: #FFEAD4;
        --nocturnal: #114C5A;
        --nocturnal-deep: #0D3B46;
        --noir: #172B36;
        --ink-muted: #4A636E;
        --white: #FFFFFF;
        --font-sans: "Inter", "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
        --font-mono: "JetBrains Mono", "Cascadia Code", "Consolas", monospace;
        --ease: cubic-bezier(0.16, 1, 0.3, 1);
    }

    body {
        background: var(--arctic);
        color: var(--noir);
        font-family: var(--font-sans);
        font-size: 13px;
        line-height: 1.45;
        height: 100vh;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        -webkit-font-smoothing: antialiased;
    }

    /* ==========================================================================
       MASTHEAD HEADER (OCEANIC NOIR + FORSYTHIA)
       ========================================================================== */
    .masthead {
        height: 60px;
        background: var(--noir);
        color: var(--arctic);
        padding: 0 24px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        border-bottom: 2px solid var(--nocturnal);
        flex-shrink: 0;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-badge {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        background: var(--forsythia);
        color: var(--noir);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        box-shadow: 2px 2px 0 var(--saffron);
        flex-shrink: 0;
    }

    .brand-title {
        font-size: 15px;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: var(--white);
    }

    .brand-sub {
        display: block;
        font-family: var(--font-mono);
        font-size: 10.5px;
        color: var(--mint);
        opacity: 0.82;
    }

    /* Policy Switcher Deck */
    .policy-deck {
        display: flex;
        align-items: center;
        gap: 8px;
        background: var(--nocturnal-deep);
        border: 1px solid rgba(217, 232, 227, 0.22);
        padding: 4px;
        border-radius: 9px;
    }

    .policy-tabs {
        position: relative;
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        width: 294px;
    }

    .policy-glider {
        position: absolute;
        top: 0;
        left: 0;
        width: 33.333%;
        height: 100%;
        background: var(--forsythia);
        border-radius: 6px;
        transition: transform 0.24s var(--ease);
        pointer-events: none;
    }

    .policy-btn {
        position: relative;
        z-index: 1;
        border: none;
        background: transparent;
        height: 30px;
        font-family: var(--font-sans);
        font-size: 12px;
        font-weight: 700;
        color: var(--mint);
        cursor: pointer;
        transition: color 0.16s ease;
    }

    .policy-btn.active {
        color: var(--noir);
    }

    .quantum-control {
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 0 8px 0 10px;
        border-left: 1px solid rgba(217, 232, 227, 0.2);
        transition: opacity 0.2s ease;
    }

    .quantum-control.locked {
        opacity: 0.35;
        pointer-events: none;
    }

    .quantum-control span {
        font-family: var(--font-mono);
        font-size: 11px;
        font-weight: 600;
        color: var(--mint);
    }

    .q-box {
        display: inline-flex;
        align-items: center;
        background: var(--noir);
        border: 1px solid rgba(217, 232, 227, 0.3);
        border-radius: 6px;
        overflow: hidden;
    }

    .q-adj {
        width: 24px;
        height: 26px;
        border: none;
        background: transparent;
        color: var(--forsythia);
        font-weight: 800;
        cursor: pointer;
    }

    .q-adj:hover {
        background: var(--nocturnal);
    }

    .q-val {
        width: 30px;
        height: 26px;
        border: none;
        border-left: 1px solid rgba(217, 232, 227, 0.2);
        border-right: 1px solid rgba(217, 232, 227, 0.2);
        background: transparent;
        color: var(--white);
        text-align: center;
        font-family: var(--font-mono);
        font-size: 12px;
        font-weight: 700;
        outline: none;
    }

    /* Playback Buttons in Masthead */
    .transport-bar {
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .speed-group {
        display: inline-flex;
        background: var(--nocturnal-deep);
        border: 1px solid rgba(217, 232, 227, 0.22);
        border-radius: 7px;
        padding: 2px;
    }

    .spd-btn {
        border: none;
        background: transparent;
        color: var(--mint);
        font-family: var(--font-mono);
        font-size: 11px;
        font-weight: 600;
        padding: 4px 8px;
        border-radius: 5px;
        cursor: pointer;
    }

    .spd-btn.active {
        background: var(--nocturnal);
        color: var(--forsythia);
    }

    /* ==========================================================================
       TACTILE HARDWARE BUTTONS
       ========================================================================== */
    .btn {
        height: 34px;
        padding: 0 13px;
        border-radius: 7px;
        border: 1.5px solid var(--noir);
        background: var(--white);
        color: var(--noir);
        font-family: var(--font-sans);
        font-size: 12.5px;
        font-weight: 700;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 7px;
        cursor: pointer;
        box-shadow: 2px 2px 0 var(--noir);
        transition: transform 0.08s ease, box-shadow 0.08s ease, background 0.14s ease;
        white-space: nowrap;
    }

    .btn:hover {
        background: var(--mint);
    }

    .btn:active {
        transform: translate(2px, 2px);
        box-shadow: 0 0 0 var(--noir);
    }

    .btn-forsythia {
        background: var(--forsythia);
        color: var(--noir);
        border-color: #091318;
        box-shadow: 2px 2px 0 var(--saffron);
    }

    .btn-forsythia:hover {
        background: var(--forsythia-hover);
    }

    .btn-saffron {
        background: var(--saffron);
        color: var(--noir);
        border-color: #091318;
        box-shadow: 2px 2px 0 rgba(0, 0, 0, 0.35);
    }

    .btn-saffron:hover {
        background: #FF8C1A;
    }

    .btn-nocturnal {
        background: var(--nocturnal);
        color: var(--white);
        border-color: var(--noir);
        width: 100%;
    }

    .btn-nocturnal:hover {
        background: var(--noir);
    }

    .btn-sm {
        height: 27px;
        padding: 0 9px;
        font-size: 11px;
        border-radius: 6px;
        box-shadow: 1.5px 1.5px 0 var(--noir);
    }

    .btn-sm:active {
        transform: translate(1.5px, 1.5px);
        box-shadow: none;
    }

    /* ==========================================================================
       MAIN WORKSPACE GRID
       ========================================================================== */
    .workbench {
        flex: 1;
        display: grid;
        grid-template-columns: 430px 1fr;
        gap: 18px;
        padding: 18px 24px;
        min-height: 0;
    }

    .panel {
        background: var(--white);
        border: 1.5px solid var(--noir);
        border-radius: 11px;
        box-shadow: 3px 3px 0 rgba(23, 43, 54, 0.10);
        display: flex;
        flex-direction: column;
        min-height: 0;
    }

    /* ==========================================================================
       LEFT COLUMN: WORKLOAD COMPOSER + PROCESS LEDGER
       ========================================================================== */
    .left-col {
        display: flex;
        flex-direction: column;
        gap: 16px;
        min-height: 0;
    }

    .composer {
        padding: 15px 18px;
        background: var(--white);
        flex-shrink: 0;
    }

    .panel-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        margin-bottom: 11px;
    }

    .panel-title {
        font-size: 13px;
        font-weight: 800;
        letter-spacing: -0.01em;
        color: var(--noir);
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .title-pip {
        width: 9px;
        height: 9px;
        border-radius: 2px;
        background: var(--forsythia);
        border: 1.5px solid var(--noir);
    }

    .preset-strip {
        display: flex;
        align-items: center;
        gap: 5px;
    }

    .input-grid {
        display: grid;
        grid-template-columns: 1.1fr 1fr 1fr 1fr;
        gap: 8px;
        margin-bottom: 11px;
    }

    .field label {
        display: block;
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 700;
        text-transform: uppercase;
        color: var(--ink-muted);
        margin-bottom: 4px;
    }

    .field input {
        width: 100%;
        height: 33px;
        padding: 0 9px;
        background: var(--arctic);
        border: 1.5px solid var(--mint-border);
        border-radius: 6px;
        color: var(--noir);
        font-family: var(--font-mono);
        font-size: 12.5px;
        font-weight: 700;
        outline: none;
        transition: border-color 0.14s ease, background 0.14s ease;
    }

    .field input:focus {
        background: var(--white);
        border-color: var(--nocturnal);
        box-shadow: 0 0 0 3px var(--mint);
    }

    .field input.error {
        border-color: var(--saffron);
        background: var(--saffron-soft);
        animation: wobble 0.24s ease;
    }

    @keyframes wobble {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-4px); }
        75% { transform: translateX(4px); }
    }

    /* Unified Process & Metrics Table */
    .ledger {
        flex: 1;
        padding: 15px 18px;
        min-height: 0;
    }

    .table-box {
        flex: 1;
        overflow-y: auto;
        border: 1.5px solid var(--noir);
        border-radius: 8px;
        background: var(--arctic);
    }

    table {
        width: 100%;
        border-collapse: collapse;
    }

    thead th {
        position: sticky;
        top: 0;
        background: var(--mint);
        color: var(--noir);
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 800;
        text-transform: uppercase;
        padding: 8px 8px;
        text-align: right;
        border-bottom: 1.5px solid var(--noir);
        z-index: 2;
    }

    thead th:first-child, tbody td:first-child {
        text-align: left;
        padding-left: 10px;
    }

    tbody td {
        padding: 8px 8px;
        text-align: right;
        font-family: var(--font-mono);
        font-size: 12px;
        font-weight: 600;
        color: var(--ink-muted);
        border-bottom: 1px solid var(--mint-border);
        background: var(--white);
    }

    tbody tr {
        cursor: pointer;
        transition: background 0.12s ease;
    }

    tbody tr:hover td {
        background: var(--arctic);
    }

    tbody tr.active-row td {
        background: #FFF9DB;
    }

    .pid-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 2px 8px;
        border-radius: 5px;
        font-weight: 800;
        font-size: 11.5px;
        border: 1.5px solid var(--noir);
    }

    .metric-bold {
        color: var(--noir);
        font-weight: 800;
    }

    .wait-tag {
        display: inline-block;
        padding: 1px 7px;
        border-radius: 4px;
        font-weight: 800;
        font-size: 11px;
    }

    .wait-zero {
        background: var(--mint);
        color: var(--nocturnal);
    }

    .wait-delay {
        background: var(--saffron-soft);
        color: #B45309;
    }

    .row-remove {
        border: none;
        background: transparent;
        color: var(--ink-muted);
        font-size: 15px;
        font-weight: 800;
        width: 22px;
        height: 22px;
        border-radius: 4px;
        cursor: pointer;
    }

    .row-remove:hover {
        background: var(--saffron);
        color: var(--noir);
    }

    /* ==========================================================================
       RIGHT COLUMN: NOCTURNAL EXECUTION DECK + LINKED LIST + METRICS
       ========================================================================== */
    .right-col {
        display: flex;
        flex-direction: column;
        gap: 16px;
        min-width: 0;
        min-height: 0;
    }

    /* Dark Petrol Teal & Oceanic Noir Hero Instrument Deck */
    .hero-deck {
        background: var(--nocturnal);
        color: var(--arctic);
        border: 1.5px solid var(--noir);
        border-radius: 11px;
        box-shadow: 3px 3px 0 var(--noir);
        padding: 16px 20px;
        flex: 1;
        display: flex;
        flex-direction: column;
        min-height: 255px;
    }

    .hero-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin-bottom: 12px;
    }

    .hero-title {
        font-size: 14px;
        font-weight: 800;
        color: var(--white);
        display: flex;
        align-items: center;
        gap: 10px;
    }

    /* Live CPU Core Telemetry Strip */
    .cpu-register {
        display: flex;
        align-items: center;
        gap: 14px;
        background: var(--noir);
        border: 1px solid rgba(217, 232, 227, 0.25);
        padding: 6px 14px;
        border-radius: 8px;
        font-family: var(--font-mono);
        font-size: 11.5px;
    }

    .reg-item {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .reg-key {
        color: var(--mint);
        opacity: 0.75;
    }

    .reg-val {
        color: var(--forsythia);
        font-weight: 800;
    }

    .hero-zoom {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .dark-chip {
        background: var(--noir);
        border: 1px solid rgba(217, 232, 227, 0.28);
        color: var(--mint);
        font-family: var(--font-mono);
        font-size: 11px;
        font-weight: 700;
        padding: 4px 9px;
        border-radius: 6px;
        cursor: pointer;
    }

    .dark-chip:hover {
        background: var(--forsythia);
        color: var(--noir);
        border-color: var(--forsythia);
    }

    /* Gantt Viewport inside Hero Deck */
    .gantt-well {
        flex: 1;
        background: var(--noir);
        border: 1.5px solid rgba(217, 232, 227, 0.25);
        border-radius: 9px;
        overflow-x: auto;
        overflow-y: hidden;
        position: relative;
        min-height: 152px;
    }

    .gantt-canvas {
        position: relative;
        height: 100%;
        min-height: 152px;
        min-width: 100%;
    }

    .time-ruler {
        height: 28px;
        background: rgba(17, 76, 90, 0.55);
        border-bottom: 1px solid rgba(217, 232, 227, 0.2);
        position: relative;
    }

    .ruler-mark {
        position: absolute;
        top: 0;
        bottom: 0;
        border-left: 1px dashed rgba(217, 232, 227, 0.14);
        pointer-events: none;
    }

    .ruler-num {
        position: absolute;
        top: 6px;
        left: 5px;
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 700;
        color: var(--mint);
    }

    .gantt-lane {
        position: relative;
        height: calc(100% - 28px);
        min-height: 122px;
    }

    .exec-block {
        position: absolute;
        top: 16px;
        bottom: 16px;
        border-radius: 7px;
        border: 1.5px solid rgba(255, 255, 255, 0.25);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transform-origin: left center;
        animation: expandSlice 0.24s var(--ease) forwards;
        transition: transform 0.14s ease, box-shadow 0.14s ease, opacity 0.15s ease;
    }

    .exec-block:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
        z-index: 5;
    }

    .exec-block.dimmed {
        opacity: 0.24;
    }

    .exec-block.cursor-focus {
        outline: 2.5px solid var(--forsythia);
        outline-offset: 2px;
        z-index: 6;
    }

    .exec-pid {
        font-family: var(--font-mono);
        font-size: 13.5px;
        font-weight: 800;
    }

    .exec-span {
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 700;
        opacity: 0.88;
        margin-top: 2px;
    }

    .exec-block.idle-slot {
        background: repeating-linear-gradient(
            -45deg,
            #172B36,
            #172B36 7px,
            #213B4A 7px,
            #213B4A 14px
        );
        border: 1px dashed rgba(217, 232, 227, 0.35);
        color: var(--mint);
    }

    @keyframes expandSlice {
        from { transform: scaleX(0.12); opacity: 0.25; }
        to { transform: scaleX(1); opacity: 1; }
    }

    .cursor-needle {
        position: absolute;
        top: 28px;
        bottom: 0;
        width: 2.5px;
        background: var(--forsythia);
        z-index: 7;
        pointer-events: none;
        transition: left 0.2s var(--ease);
    }

    .cursor-flag {
        position: absolute;
        top: -23px;
        left: -19px;
        background: var(--forsythia);
        color: var(--noir);
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 800;
        padding: 2px 6px;
        border-radius: 4px;
    }

    .deck-footer {
        margin-top: 11px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
    }

    .deck-caption {
        font-family: var(--font-mono);
        font-size: 11.5px;
        color: var(--mint);
    }

    /* ==========================================================================
       MIDDLE CARD: MYSTIC MINT READY QUEUE POINTER DIAGRAM
       ========================================================================== */
    .queue-panel {
        background: var(--mint);
        border: 1.5px solid var(--noir);
        border-radius: 11px;
        box-shadow: 3px 3px 0 rgba(23, 43, 54, 0.10);
        padding: 13px 18px;
        flex-shrink: 0;
    }

    .pointer-track {
        margin-top: 9px;
        background: var(--arctic);
        border: 1.5px solid var(--noir);
        border-radius: 8px;
        padding: 10px 14px;
        display: flex;
        align-items: center;
        gap: 9px;
        overflow-x: auto;
        min-height: 54px;
    }

    .node-anchor {
        font-family: var(--font-mono);
        font-size: 11px;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 5px;
        flex-shrink: 0;
    }

    .anchor-head {
        background: var(--noir);
        color: var(--forsythia);
    }

    .anchor-null {
        background: var(--white);
        color: var(--ink-muted);
        border: 1.5px solid var(--mint-border);
    }

    .mem-node {
        display: inline-flex;
        align-items: stretch;
        border: 1.5px solid var(--noir);
        border-radius: 6px;
        overflow: hidden;
        box-shadow: 2px 2px 0 var(--noir);
        flex-shrink: 0;
        animation: nodeSlide 0.2s var(--ease);
    }

    .mem-data {
        padding: 4px 10px;
        font-family: var(--font-mono);
        font-size: 12px;
        font-weight: 800;
    }

    .mem-ptr {
        padding: 4px 7px;
        background: var(--white);
        color: var(--noir);
        border-left: 1.5px solid var(--noir);
        font-family: var(--font-mono);
        font-size: 10px;
        font-weight: 700;
        display: flex;
        align-items: center;
    }

    .ptr-arrow {
        font-family: var(--font-mono);
        font-size: 14px;
        font-weight: 800;
        color: var(--nocturnal);
        flex-shrink: 0;
    }

    @keyframes nodeSlide {
        from { opacity: 0; transform: translateX(6px); }
        to { opacity: 1; transform: translateX(0); }
    }

    /* ==========================================================================
       BOTTOM METRICS + LIVE POLICY BENCHMARK BAR
       ========================================================================== */
    .bottom-grid {
        display: grid;
        grid-template-columns: 1.35fr 1fr;
        gap: 16px;
        flex-shrink: 0;
    }

    .kpi-trio {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 10px;
    }

    .kpi-box {
        background: var(--white);
        border: 1.5px solid var(--noir);
        border-radius: 10px;
        padding: 13px 14px;
        box-shadow: 2px 2px 0 rgba(23, 43, 54, 0.10);
        position: relative;
        overflow: hidden;
    }

    .kpi-stripe {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
    }

    .kpi-name {
        font-family: var(--font-mono);
        font-size: 10.5px;
        font-weight: 800;
        text-transform: uppercase;
        color: var(--ink-muted);
    }

    .kpi-num {
        font-family: var(--font-mono);
        font-size: 25px;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: var(--noir);
        margin: 3px 0 2px 0;
    }

    .kpi-sub {
        font-family: var(--font-mono);
        font-size: 10.5px;
        color: var(--nocturnal);
        font-weight: 600;
    }

    /* Live Policy Comparison Card */
    .compare-card {
        background: var(--white);
        border: 1.5px solid var(--noir);
        border-radius: 10px;
        padding: 12px 15px;
        box-shadow: 2px 2px 0 rgba(23, 43, 54, 0.10);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .cmp-row {
        display: grid;
        grid-template-columns: 62px 1fr 88px;
        align-items: center;
        gap: 8px;
        margin-top: 6px;
        font-family: var(--font-mono);
        font-size: 11px;
    }

    .cmp-label {
        font-weight: 800;
        color: var(--noir);
    }

    .cmp-track {
        height: 10px;
        background: var(--arctic);
        border: 1px solid var(--mint-border);
        border-radius: 99px;
        overflow: hidden;
    }

    .cmp-fill {
        height: 100%;
        border-radius: 99px;
        transition: width 0.35s var(--ease);
    }

    .cmp-val {
        text-align: right;
        font-weight: 700;
        color: var(--ink-muted);
    }

    /* Floating Hover Inspector & Toast */
    .hover-card {
        position: fixed;
        pointer-events: none;
        background: var(--noir);
        color: var(--white);
        border: 1.5px solid var(--forsythia);
        font-family: var(--font-mono);
        font-size: 11.5px;
        padding: 7px 11px;
        border-radius: 7px;
        box-shadow: 0 10px 24px rgba(23, 43, 54, 0.28);
        z-index: 100;
        opacity: 0;
        transition: opacity 0.1s ease;
    }

    .toast-pill {
        position: fixed;
        right: 24px;
        bottom: 22px;
        background: var(--noir);
        color: var(--forsythia);
        border: 1.5px solid var(--forsythia);
        font-family: var(--font-mono);
        font-size: 12px;
        font-weight: 700;
        padding: 9px 15px;
        border-radius: 8px;
        box-shadow: 3px 3px 0 var(--nocturnal);
        transform: translateY(150%);
        transition: transform 0.24s var(--ease);
        z-index: 200;
    }

    .toast-pill.show {
        transform: translateY(0);
    }

    .empty-msg {
        padding: 36px 16px;
        text-align: center;
        color: var(--ink-muted);
        font-weight: 600;
    }
    """