import { useState, useRef } from "react";
import axios from "axios";

const API = "http://localhost:8000";

export default function App() {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploaded, setUploaded] = useState(false);
  const [summary, setSummary] = useState("");
  const [summarizing, setSummarizing] = useState(false);
  const [question, setQuestion] = useState("");
  const [asking, setAsking] = useState(false);
  const [qaHistory, setQaHistory] = useState([]);
  const [status, setStatus] = useState("idle"); // idle | ready | processing
  const [dragOver, setDragOver] = useState(false);
  const fileRef = useRef();

  const handleFile = (f) => {
    setFile(f);
    setUploaded(false);
    setSummary("");
    setQaHistory([]);
    setStatus("idle");
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setDragOver(false);
    const f = e.dataTransfer.files[0];
    if (f) handleFile(f);
  };

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setStatus("processing");
    const formData = new FormData();
    formData.append("file", file);
    try {
      await axios.post(`${API}/upload`, formData);
      setUploaded(true);
      setStatus("ready");
    } catch {
      alert("Upload failed. Make sure the backend is running.");
      setStatus("idle");
    }
    setUploading(false);
  };

  const handleSummarize = async () => {
    setSummarizing(true);
    setStatus("processing");
    try {
      const res = await axios.get(`${API}/summarize`);
      setSummary(res.data.summary);
    } catch {
      alert("Summarization failed.");
    }
    setSummarizing(false);
    setStatus("ready");
  };

  const handleAsk = async () => {
    if (!question.trim()) return;
    setAsking(true);
    setStatus("processing");
    const q = question;
    setQuestion("");
    try {
      const res = await axios.post(`${API}/ask`, { question: q });
      setQaHistory((prev) => [{ q, a: res.data.answer }, ...prev]);
    } catch {
      alert("QA failed.");
    }
    setAsking(false);
    setStatus("ready");
  };

  const statusColor = { idle: "#94a3b8", ready: "#22c55e", processing: "#f59e0b" };
  const statusLabel = { idle: "Idle", ready: "Model Ready", processing: "Processing..." };

  return (
    <div style={{
      minHeight: "100vh",
      background: "#0a0a0f",
      fontFamily: "'IBM Plex Mono', monospace",
      color: "#e2e8f0",
      padding: "0",
    }}>
      {/* Google Font */}
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap');
        * { box-sizing: border-box; margin: 0; padding: 0; }
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #0a0a0f; }
        ::-webkit-scrollbar-thumb { background: #333; border-radius: 3px; }
        textarea:focus, input:focus { outline: none; }
        @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.4} }
        @keyframes fadeIn { from{opacity:0;transform:translateY(10px)} to{opacity:1;transform:translateY(0)} }
        @keyframes spin { to { transform: rotate(360deg); } }
        .spin { animation: spin 1s linear infinite; }
        .fadein { animation: fadeIn 0.4s ease forwards; }
      `}</style>

      {/* Top Bar */}
      <div style={{
        display: "flex", alignItems: "center", justifyContent: "space-between",
        padding: "16px 32px", borderBottom: "1px solid #1e1e2e",
        background: "#0d0d14",
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <div style={{
            width: 36, height: 36, borderRadius: 8,
            background: "linear-gradient(135deg, #7c3aed, #2563eb)",
            display: "flex", alignItems: "center", justifyContent: "center",
            fontSize: 18,
          }}>🤖</div>
          <div>
            <div style={{ fontFamily: "'Syne', sans-serif", fontSize: 20, fontWeight: 800, letterSpacing: "-0.5px", color: "#f1f5f9" }}>
              DocBot
            </div>
            <div style={{ fontSize: 10, color: "#64748b", letterSpacing: "0.1em" }}>OFFLINE DOCUMENT AI</div>
          </div>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
          <div style={{
            width: 8, height: 8, borderRadius: "50%",
            background: statusColor[status],
            animation: status === "processing" ? "pulse 1s ease infinite" : "none",
          }} />
          <span style={{ fontSize: 11, color: statusColor[status], letterSpacing: "0.08em" }}>
            {statusLabel[status]}
          </span>
          <div style={{
            marginLeft: 16, background: "#12121e", border: "1px solid #1e1e2e",
            borderRadius: 20, padding: "4px 12px", fontSize: 10, color: "#4ade80", letterSpacing: "0.1em"
          }}>
            🔒 100% OFFLINE
          </div>
        </div>
      </div>

      <div style={{ maxWidth: 900, margin: "0 auto", padding: "32px 24px" }}>

        {/* Upload Zone */}
        <div style={{ marginBottom: 24 }}>
          <div style={{ fontSize: 10, color: "#475569", letterSpacing: "0.15em", marginBottom: 10 }}>
            — STEP 01 / UPLOAD DOCUMENT
          </div>
          <div
            onClick={() => fileRef.current.click()}
            onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
            onDragLeave={() => setDragOver(false)}
            onDrop={handleDrop}
            style={{
              border: `2px dashed ${dragOver ? "#7c3aed" : file ? "#2563eb" : "#1e2030"}`,
              borderRadius: 12,
              padding: "40px 24px",
              textAlign: "center",
              cursor: "pointer",
              background: dragOver ? "#12001a" : file ? "#00061a" : "#0d0d14",
              transition: "all 0.2s",
            }}
          >
            <input ref={fileRef} type="file" accept=".pdf,.docx,.txt" style={{ display: "none" }} onChange={e => handleFile(e.target.files[0])} />
            <div style={{ fontSize: 32, marginBottom: 10 }}>
              {file ? "📄" : "⬆️"}
            </div>
            {file ? (
              <div>
                <div style={{ color: "#60a5fa", fontWeight: 600, fontSize: 14 }}>{file.name}</div>
                <div style={{ color: "#475569", fontSize: 11, marginTop: 4 }}>
                  {(file.size / 1024).toFixed(1)} KB · Click to change
                </div>
              </div>
            ) : (
              <div>
                <div style={{ color: "#64748b", fontSize: 13 }}>Drop your file here or click to browse</div>
                <div style={{ color: "#334155", fontSize: 11, marginTop: 4 }}>Supports PDF · DOCX · TXT</div>
              </div>
            )}
          </div>

          {file && !uploaded && (
            <button
              onClick={handleUpload}
              disabled={uploading}
              style={{
                marginTop: 12, width: "100%",
                padding: "13px",
                background: uploading ? "#1e1e2e" : "linear-gradient(135deg, #7c3aed, #2563eb)",
                border: "none", borderRadius: 10, color: "white",
                fontFamily: "'IBM Plex Mono', monospace",
                fontWeight: 600, fontSize: 13, cursor: uploading ? "not-allowed" : "pointer",
                letterSpacing: "0.05em",
                transition: "opacity 0.2s",
              }}
            >
              {uploading ? "⏳ Processing Document..." : "⚡ Upload & Process"}
            </button>
          )}
          {uploaded && (
            <div className="fadein" style={{
              marginTop: 10, padding: "10px 16px",
              background: "#001a0a", border: "1px solid #166534",
              borderRadius: 8, fontSize: 12, color: "#4ade80",
            }}>
              ✅ Document processed and indexed successfully
            </div>
          )}
        </div>

        {/* Summary Section */}
        {uploaded && (
          <div className="fadein" style={{ marginBottom: 24 }}>
            <div style={{ fontSize: 10, color: "#475569", letterSpacing: "0.15em", marginBottom: 10 }}>
              — STEP 02 / SUMMARIZE
            </div>
            <div style={{
              background: "#0d0d14", border: "1px solid #1e1e2e",
              borderRadius: 12, padding: 20,
            }}>
              <button
                onClick={handleSummarize}
                disabled={summarizing}
                style={{
                  padding: "11px 24px",
                  background: summarizing ? "#1e1e2e" : "#12121e",
                  border: "1px solid #7c3aed",
                  borderRadius: 8, color: "#a78bfa",
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontWeight: 600, fontSize: 12, cursor: summarizing ? "not-allowed" : "pointer",
                  letterSpacing: "0.05em",
                  marginBottom: summary ? 16 : 0,
                }}
              >
                {summarizing ? "🧠 Generating Summary..." : "📝 Generate Summary"}
              </button>
              {summary && (
                <div className="fadein" style={{
                  background: "#080810", border: "1px solid #1e2030",
                  borderRadius: 8, padding: 16,
                  fontSize: 13, color: "#cbd5e1", lineHeight: 1.7,
                }}>
                  <div style={{ fontSize: 10, color: "#475569", letterSpacing: "0.1em", marginBottom: 8 }}>SUMMARY OUTPUT</div>
                  {summary}
                  <button
                    onClick={() => navigator.clipboard.writeText(summary)}
                    style={{
                      marginTop: 12, padding: "6px 14px",
                      background: "transparent", border: "1px solid #334155",
                      borderRadius: 6, color: "#64748b",
                      fontFamily: "'IBM Plex Mono', monospace",
                      fontSize: 10, cursor: "pointer",
                    }}
                  >
                    📋 Copy
                  </button>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Q&A Section */}
        {uploaded && (
          <div className="fadein">
            <div style={{ fontSize: 10, color: "#475569", letterSpacing: "0.15em", marginBottom: 10 }}>
              — STEP 03 / ASK QUESTIONS
            </div>
            <div style={{
              background: "#0d0d14", border: "1px solid #1e1e2e",
              borderRadius: 12, padding: 20,
            }}>
              <div style={{ display: "flex", gap: 10 }}>
                <input
                  value={question}
                  onChange={e => setQuestion(e.target.value)}
                  onKeyDown={e => e.key === "Enter" && handleAsk()}
                  placeholder="Ask anything about your document..."
                  style={{
                    flex: 1, padding: "12px 16px",
                    background: "#080810", border: "1px solid #1e2030",
                    borderRadius: 8, color: "#e2e8f0",
                    fontFamily: "'IBM Plex Mono', monospace",
                    fontSize: 13,
                  }}
                />
                <button
                  onClick={handleAsk}
                  disabled={asking || !question.trim()}
                  style={{
                    padding: "12px 20px",
                    background: asking ? "#1e1e2e" : "linear-gradient(135deg, #2563eb, #7c3aed)",
                    border: "none", borderRadius: 8,
                    color: "white", fontFamily: "'IBM Plex Mono', monospace",
                    fontWeight: 600, fontSize: 13, cursor: asking ? "not-allowed" : "pointer",
                    whiteSpace: "nowrap",
                  }}
                >
                  {asking ? "⏳" : "Ask →"}
                </button>
              </div>

              {/* QA History */}
              {qaHistory.length > 0 && (
                <div style={{ marginTop: 20, display: "flex", flexDirection: "column", gap: 12 }}>
                  {qaHistory.map((item, i) => (
                    <div key={i} className="fadein" style={{
                      background: "#080810", border: "1px solid #1e2030",
                      borderRadius: 8, padding: 16,
                    }}>
                      <div style={{ fontSize: 11, color: "#60a5fa", marginBottom: 6, letterSpacing: "0.05em" }}>
                        ❓ {item.q}
                      </div>
                      <div style={{ fontSize: 13, color: "#cbd5e1", lineHeight: 1.7, borderTop: "1px solid #1e2030", paddingTop: 10 }}>
                        🤖 {item.a}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        )}

        {/* Footer */}
        <div style={{ marginTop: 40, textAlign: "center", fontSize: 10, color: "#1e2030", letterSpacing: "0.15em" }}>
          DOCBOT · TRANSFORMER-BASED · NO API · NO INTERNET · FULLY LOCAL
        </div>
      </div>
    </div>
  );
}
