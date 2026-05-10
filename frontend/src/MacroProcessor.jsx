import { useState, useRef } from "react";
import axios from "axios";

const API_BASE = "http://localhost:8000";

const SAMPLE_CODE = `macro
define SUM &A,&B
MOV AX,&A
ADD AX,&B
MOV RESULT,AX
mend

START
use SUM NUM1,NUM2
HALT`;

const TABS = ["MNT", "MDT", "PNTAB", "KPDTAB", "ALA", "Expanded"];


export default function MacroProcessor() {
  const [code, setCode]       = useState(SAMPLE_CODE);
  const [result, setResult]   = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError]     = useState(null);
  const [activeTab, setActiveTab] = useState("MNT");
  const resultRef = useRef(null);

  async function handleSubmit() {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const { data } = await axios.post(`${API_BASE}/process`, { code });
      if (data.error) {
        setError(data.error);
      } else {
        setResult(data);
        setActiveTab("MNT");
        setTimeout(() => resultRef.current?.scrollIntoView({ behavior: "smooth" }), 100);
      }
    } catch (e) {
      setError(
        e?.response?.data?.detail ||
        "Could not reach backend. Is the FastAPI server running on port 8000?"
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-paper font-mono relative">
      {/* Grain texture overlay */}
      <div className="grain-overlay" />

      <div className="relative z-10 max-w-5xl mx-auto px-6 pb-20">

        {/* ── HEADER ── */}
        <header className="border-b-2 border-ink py-9 flex items-end justify-between">
          <div>
            <span className="inline-block bg-ink text-paper text-[10px] tracking-[0.15em] uppercase px-2.5 py-1 mb-3">
              Compiler Design
            </span>
            <h1
              className="text-[clamp(2rem,5vw,3rem)] leading-none tracking-tight text-ink"
              style={{ fontFamily: "var(--font-display)", fontWeight: 900 }}
            >
              MiniMacro
            </h1>
            <p className="text-[11px] text-ink-faint tracking-[0.14em] uppercase mt-1">
              Two-Pass Macroprocessor
            </p>
          </div>

          <div className="text-right text-[11px] text-ink-faint tracking-[0.08em] leading-relaxed hidden sm:block">
            <div>Pass 1 · Pass 2</div>
            <div className="mt-1">MNT · MDT · PNTAB · ALA</div>
            <div className="mt-1 text-paper-dark">v1.0</div>
          </div>
        </header>

        {/* ── SECTION 01: INPUT ── */}
        <p className="section-label">01 — Source Program</p>

        <div className="brutal-card relative">
          {/* Terminal top bar */}
          <div className="terminal-bar">
            <div className="flex gap-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-[#FF5F57]" />
              <span className="w-2.5 h-2.5 rounded-full bg-[#FFBD2E]" />
              <span className="w-2.5 h-2.5 rounded-full bg-[#28C840]" />
            </div>
            <span className="opacity-60">MACRO SOURCE · input.mac</span>
          </div>

          {/* Line numbers + editor */}
          <div className="relative">
            <LineNumbers code={code} />
            <textarea
              className="code-textarea"
              value={code}
              onChange={e => setCode(e.target.value)}
              spellCheck={false}
              placeholder="Enter macro program…"
            />
          </div>
        </div>

        {/* ── SUBMIT ── */}
        <button
          className="btn-run"
          onClick={handleSubmit}
          disabled={loading}
        >
          {loading ? (
            <>
              <span className="spinner" />
              <span>Processing…</span>
            </>
          ) : (
            <>
              <span className="text-base leading-none">▶</span>
              <span>Run Macroprocessor</span>
            </>
          )}
        </button>

        {/* ── ERROR ── */}
        {error && (
          <div className="mt-5 border border-accent-red bg-[#FDF0EE] px-4 py-3.5 flex gap-3 items-start text-accent-red text-[12.5px] results-animate">
            <span className="mt-px font-bold">✕</span>
            <span>{error}</span>
          </div>
        )}

        {/* ── SUCCESS BADGE ── */}
        {result && (
          <div className="mt-5 border border-accent-green bg-[#EEF8F2] px-4 py-3 flex items-center gap-3 text-accent-green text-[11.5px] tracking-wide results-animate">
            <span className="text-lg leading-none">✓</span>
            Processing complete — both passes succeeded.
          </div>
        )}

        {/* ── SECTION 02: RESULTS ── */}
        {result && (
          <div ref={resultRef} className="results-animate">
            <p className="section-label">02 — Tables &amp; Output</p>

            {/* Tab bar */}
            <div className="tab-bar">
              {TABS.map(tab => (
                <button
                  key={tab}
                  className={`tab-item ${activeTab === tab ? "tab-active" : ""}`}
                  onClick={() => setActiveTab(tab)}
                >
                  {tab}
                </button>
              ))}
            </div>

            {activeTab === "MNT"      && <MNTPanel      data={result.MNT} />}
            {activeTab === "MDT"      && <MDTPanel      data={result.MDT} />}
            {activeTab === "PNTAB"    && <PNTABPanel    data={result.PNTAB} />}
            {activeTab === "KPDTAB"   && <KPDTABPanel   data={result.KPDTAB} />}
            {activeTab === "ALA"      && <ALAPanel      data={result.ALA} />}
            {activeTab === "Expanded" && <ExpandedPanel data={result.expanded_code} />}
          </div>
        )}

      </div>
    </div>
  );
}

/* ─────────────────────────────────────────────────────────────
   LINE NUMBERS
───────────────────────────────────────────────────────────── */
function LineNumbers({ code }) {
  const lines = code.split("\n");
  return (
    <div className="line-numbers">
      {lines.map((_, i) => (
        <span key={i} className="leading-[1.75]">{i + 1}</span>
      ))}
    </div>
  );
}

/* ─────────────────────────────────────────────────────────────
   EMPTY STATE
───────────────────────────────────────────────────────────── */
function EmptyState({ msg = "No data available." }) {
  return <div className="empty-state">{msg}</div>;
}

/* ─────────────────────────────────────────────────────────────
   TABLE SHELL
───────────────────────────────────────────────────────────── */
function TablePanel({ headers, children, empty }) {
  if (empty) return <EmptyState msg={empty} />;
  return (
    <div className="table-panel">
      <table className="data-table">
        <thead>
          <tr>
            {headers.map(h => <th key={h}>{h}</th>)}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}

/* ─────────────────────────────────────────────────────────────
   MNT
───────────────────────────────────────────────────────────── */
function MNTPanel({ data }) {
  const entries = Object.entries(data || {});
  return (
    <TablePanel
      headers={["#", "Macro Name", "Parameters", "MDT Index"]}
      empty={!entries.length ? "No macros defined." : null}
    >
      {entries.map(([name, info], i) => (
        <tr key={name}>
          <td className="text-ink-faint text-[11px] w-12">{i + 1}</td>
          <td className="font-medium text-ink">{name}</td>
          <td>
            {(info.params || []).map(p => (
              <span key={p} className="param-tag">{p}</span>
            ))}
            {!(info.params || []).length && (
              <span className="text-paper-dark text-[11px]">—</span>
            )}
          </td>
          <td className="text-ink-faint text-[11px]">{info.mdt_index}</td>
        </tr>
      ))}
    </TablePanel>
  );
}

/* ─────────────────────────────────────────────────────────────
   MDT
───────────────────────────────────────────────────────────── */
function MDTPanel({ data }) {
  return (
    <TablePanel
      headers={["Index", "Instruction"]}
      empty={!data?.length ? "MDT is empty." : null}
    >
      {(data || []).map((line, i) => (
        <tr key={i}>
          <td className="text-ink-faint text-[11px] w-14">{i}</td>
          <td className={line.toLowerCase() === "mend" ? "text-accent-green font-medium" : "text-ink-mid"}>
            {line || <span className="text-paper-dark">(blank)</span>}
          </td>
        </tr>
      ))}
    </TablePanel>
  );
}

/* ─────────────────────────────────────────────────────────────
   PNTAB
───────────────────────────────────────────────────────────── */
function PNTABPanel({ data }) {
  const entries = Object.entries(data || {});
  return (
    <TablePanel
      headers={["Macro", "Index", "Parameter"]}
      empty={!entries.length ? "No parameters defined." : null}
    >
      {entries.flatMap(([macro, params]) =>
        params.map((p, i) => (
          <tr key={`${macro}-${i}`}>
            {i === 0 && (
              <td className="font-medium text-ink align-top" rowSpan={params.length}>
                {macro}
              </td>
            )}
            <td className="text-ink-faint text-[11px] w-14">{i + 1}</td>
            <td className="text-[#6B3A3A]">{p}</td>
          </tr>
        ))
      )}
    </TablePanel>
  );
}

/* ─────────────────────────────────────────────────────────────
   KPDTAB
───────────────────────────────────────────────────────────── */
function KPDTABPanel({ data }) {
  const entries = Object.entries(data || {});
  return (
    <TablePanel
      headers={["#", "Parameter", "Default Value"]}
      empty={!entries.length ? "No keyword parameters defined." : null}
    >
      {entries.map(([k, v], i) => (
        <tr key={k}>
          <td className="text-ink-faint text-[11px] w-12">{i + 1}</td>
          <td className="text-ink-mid">{k}</td>
          <td className="text-accent-green">{v}</td>
        </tr>
      ))}
    </TablePanel>
  );
}

/* ─────────────────────────────────────────────────────────────
   ALA
───────────────────────────────────────────────────────────── */
function ALAPanel({ data }) {
  return (
    <TablePanel
      headers={["#", "Formal Parameter", "Actual Argument"]}
      empty={!data?.length ? "ALA is empty." : null}
    >
      {(data || []).map((entry, i) => (
        <tr key={i}>
          <td className="text-ink-faint text-[11px] w-12">{i + 1}</td>
          <td className="text-[#6B3A3A]">{entry.formal}</td>
          <td className="text-[#2C6E8A]">{entry.actual}</td>
        </tr>
      ))}
    </TablePanel>
  );
}

/* ─────────────────────────────────────────────────────────────
   EXPANDED CODE
───────────────────────────────────────────────────────────── */
function ExpandedPanel({ data }) {
  if (!data?.length) {
    return (
      <div
        className="border border-ink border-t-0 px-6 py-12 text-center text-[12px] tracking-widest"
        style={{ background: "var(--color-ink)", color: "var(--color-ink-faint)" }}
      >
        No expanded output.
      </div>
    );
  }
  return (
    <div className="expanded-panel">
      <div
        className="flex gap-4 mb-3 text-[10px] tracking-[0.16em] uppercase"
        style={{ color: "#5A5349" }}
      >
        <span className="w-7 text-right">ln</span>
        <span>instruction</span>
      </div>
      {data.map((line, i) => (
        <div key={i} className="flex gap-4 font-mono text-[13px] leading-[1.8] group">
          <span
            className="w-7 text-right shrink-0 select-none transition-colors"
            style={{ color: "#5A5349" }}
          >
            {i + 1}
          </span>
          <span style={{ color: "#E8E2D4" }}>{line || " "}</span>
        </div>
      ))}
    </div>
  );
}