import { useState, useEffect } from "react";
import {
  Sparkles,
  Search,
  ArrowRight,
  Loader2,
  Briefcase,
  Plus,
  BookOpen,
  Building2,
  Terminal,
  PhoneCall,
  Copy,
  Check,
  AlertCircle,
} from "lucide-react";

const API_URL = (import.meta.env.VITE_API_URL || "http://127.0.0.1:8000").replace(/\/+$/, "");


const LOADING_STEPS = [
  "Deconstructing job title and industry context...",
  "Explaining the role in plain language...",
  "Running parallel LangGraph agents (Targets, Naukri & Pitch)...",
];

const EXAMPLES = [
  "AXA Global Business Services - Contract Management - Bangalore",
  "Senior Python Backend Engineer - Fintech",
];

function CopyButton({ text }) {
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    await navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };

  return (
    <button
      onClick={handleCopy}
      title="Copy"
      className="p-1.5 rounded-lg text-zinc-500 hover:text-zinc-200 hover:bg-zinc-800 transition-colors shrink-0"
    >
      {copied ? (
        <Check className="w-3.5 h-3.5 text-emerald-400" />
      ) : (
        <Copy className="w-3.5 h-3.5" />
      )}
    </button>
  );
}

export default function App() {
  const [role, setRole] = useState("");
  const [loading, setLoading] = useState(false);
  const [stepIdx, setStepIdx] = useState(0);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!loading) return;
    setStepIdx(0);
    const id = setInterval(() => {
      setStepIdx((prev) => (prev + 1) % LOADING_STEPS.length);
    }, 1400);
    return () => clearInterval(id);
  }, [loading]);

  const analyzeRole = async (targetRole) => {
    const query = (targetRole ?? role).trim();
    if (!query) return;

    setRole(query);
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const res = await fetch(`${API_URL}/api/analyze-role`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ role: query }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Failed to analyze role.");
      }

      setResult(data);
    } catch (err) {
      setError(err.message || "Could not connect to the FastAPI backend.");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    analyzeRole();
  };

  const handleReset = () => {
    setResult(null);
    setError("");
    setRole("");
  };

  const hasStarted = loading || Boolean(result) || Boolean(error);

  return (
    <div
      className="min-h-screen flex flex-col font-sans"
      style={{
        backgroundImage:
          "radial-gradient(circle at 50% 0%, rgba(99, 102, 241, 0.08) 0%, transparent 45%), linear-gradient(to right, rgba(255,255,255,0.02) 1px, transparent 1px), linear-gradient(to bottom, rgba(255,255,255,0.02) 1px, transparent 1px)",
        backgroundSize: "100% 100%, 40px 40px, 40px 40px",
      }}
    >
      {/* Header */}
      <header className="sticky top-0 z-50 border-b border-zinc-800/80 bg-[#09090b]/80 backdrop-blur-md">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
          <button onClick={handleReset} className="flex items-center gap-3 group text-left">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-violet-600 flex items-center justify-center shadow-lg shadow-indigo-500/20 group-hover:scale-105 transition-transform">
              <Sparkles className="w-4 h-4 text-white" />
            </div>
            <div className="flex flex-col">
              <span className="font-semibold text-sm tracking-tight text-zinc-100 leading-none">
                Next Candidate
              </span>
              <span className="text-[11px] text-zinc-400 mt-1 hidden sm:block">
                Help&apos;s You Prepare with your Next Candidate Hire
              </span>
            </div>
          </button>

          <div className="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-zinc-900 border border-zinc-800 text-[11px] font-mono text-zinc-400">
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
            LangGraph Ready
          </div>
        </div>
      </header>

      {/* Main Workspace */}
      <main className="flex-1 flex flex-col max-w-4xl w-full mx-auto px-4 sm:px-6">
        <div
          className={`flex flex-col items-center transition-all duration-300 ${
            hasStarted ? "pt-8 pb-6" : "flex-1 justify-center py-12"
          }`}
        >
          {!hasStarted && (
            <div className="text-center mb-8 max-w-xl">
              <h1 className="text-3xl sm:text-4xl font-semibold tracking-tight text-white mb-3">
                Understand any role in seconds.
              </h1>
              <p className="text-sm sm:text-base text-zinc-400">
                Enter a job role below. Your LangGraph workflow will break it down into
                plain language, target companies, Naukri queries, and a 60-second pitch.
              </p>
            </div>
          )}

          {/* Prompt Bar */}
          <form onSubmit={handleSubmit} className="w-full max-w-2xl">
            <div className="flex items-center bg-[#121215] border border-zinc-800 focus-within:border-indigo-500/60 focus-within:ring-1 focus-within:ring-indigo-500/40 rounded-2xl p-2 shadow-2xl transition-all">
              <Search className="w-5 h-5 text-zinc-500 ml-3 mr-2 shrink-0" />
              <input
                type="text"
                value={role}
                onChange={(e) => setRole(e.target.value)}
                placeholder="Enter New Job Role (e.g., AXA Global Business Services - Contract Management - Bangalore)"
                className="w-full bg-transparent text-zinc-100 placeholder-zinc-500 text-sm sm:text-base py-2.5 px-2 focus:outline-none"
                required
              />
              <button
                type="submit"
                disabled={loading}
                className="shrink-0 flex items-center gap-2 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 text-white text-sm font-medium px-4 py-2.5 rounded-xl transition-all"
              >
                {loading ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <>
                    <span>Generate</span>
                    <ArrowRight className="w-4 h-4" />
                  </>
                )}
              </button>
            </div>
          </form>

          {!hasStarted && (
            <div className="flex flex-wrap items-center justify-center gap-2 mt-5">
              <span className="text-xs text-zinc-600 mr-1">Try:</span>
              {EXAMPLES.map((ex) => (
                <button
                  key={ex}
                  type="button"
                  onClick={() => analyzeRole(ex)}
                  className="text-xs px-3 py-1.5 rounded-full bg-zinc-900/80 border border-zinc-800 text-zinc-400 hover:text-zinc-200 hover:border-zinc-700 transition-colors"
                >
                  {ex}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Loading State */}
        {loading && (
          <div className="w-full max-w-2xl mx-auto py-8">
            <div className="bg-[#121215] border border-zinc-800/80 rounded-2xl p-6 flex items-start gap-4">
              <div className="w-8 h-8 rounded-lg bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center shrink-0">
                <Loader2 className="w-4 h-4 text-indigo-400 animate-spin" />
              </div>
              <div className="space-y-2 flex-1">
                <p className="text-sm font-medium text-zinc-200">
                  Agent is analyzing the role...
                </p>
                <p className="text-xs font-mono text-zinc-500">{LOADING_STEPS[stepIdx]}</p>
                <div className="w-full bg-zinc-800/60 h-1 rounded-full overflow-hidden mt-3">
                  <div className="bg-indigo-500 h-full w-2/3 animate-pulse rounded-full" />
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Error State */}
        {error && !loading && (
          <div className="w-full max-w-2xl mx-auto my-4 bg-red-950/30 border border-red-900/50 rounded-2xl p-4 flex items-center gap-3 text-sm text-red-300">
            <AlertCircle className="w-5 h-5 shrink-0 text-red-400" />
            <span>{error}</span>
          </div>
        )}

        {/* Results Dashboard */}
        {result && !loading && (
          <div className="w-full max-w-3xl mx-auto pb-16 space-y-6">
            {/* Active Role Header */}
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div className="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-zinc-900 border border-zinc-800 text-xs sm:text-sm font-mono text-indigo-300">
                <Briefcase className="w-4 h-4 text-indigo-400 shrink-0" />
                <span className="truncate">{result.role}</span>
              </div>
              <button
                onClick={handleReset}
                className="self-start sm:self-auto inline-flex items-center gap-1.5 text-xs text-zinc-400 hover:text-zinc-200 px-3 py-1.5 rounded-lg border border-zinc-800/80 hover:bg-zinc-900 transition-colors"
              >
                <Plus className="w-3.5 h-3.5" />
                New Role
              </button>
            </div>

            {/* Layman Summary */}
            <section className="bg-[#121215] border border-zinc-800 rounded-2xl p-6 sm:p-8 shadow-xl">
              <div className="flex items-center gap-2.5 mb-4">
                <div className="w-7 h-7 rounded-lg bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center">
                  <BookOpen className="w-4 h-4 text-emerald-400" />
                </div>
                <h2 className="text-xl font-semibold tracking-tight text-white">
                  Role simple understanding
                </h2>
              </div>
              <p className="text-sm sm:text-base text-zinc-300 whitespace-pre-wrap leading-relaxed">
                {result.layman_summary}
              </p>
            </section>

            {/* 60-Second Pitch */}
            {result.candidate_pitch_60s && (
              <section className="bg-[#121215] border border-zinc-800 rounded-2xl p-6 shadow-xl">
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center gap-2.5">
                    <div className="w-7 h-7 rounded-lg bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center">
                      <PhoneCall className="w-4 h-4 text-indigo-400" />
                    </div>
                    <h3 className="text-base font-semibold text-white">
                      60-Second Candidate Pitch
                    </h3>
                  </div>
                  <CopyButton text={result.candidate_pitch_60s} />
                </div>
                <p className="text-sm text-zinc-300 whitespace-pre-wrap leading-relaxed">
                  {result.candidate_pitch_60s}
                </p>
              </section>
            )}

            {/* Target Companies & Naukri Queries */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="bg-[#121215]/80 border border-zinc-800/80 rounded-2xl p-5">
                <div className="flex items-center gap-2 text-xs font-mono uppercase tracking-wider text-zinc-400 mb-3">
                  <Building2 className="w-4 h-4 text-amber-400" />
                  Target Companies &amp; Designations
                </div>
                <ul className="space-y-2.5 text-sm text-zinc-300">
                  {(result.target_companies_and_designations || []).map((item, i) => (
                    <li key={i} className="flex items-start gap-2">
                      <span className="text-amber-400 mt-0.5">•</span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div className="bg-[#121215]/80 border border-zinc-800/80 rounded-2xl p-5">
                <div className="flex items-center gap-2 text-xs font-mono uppercase tracking-wider text-zinc-400 mb-3">
                  <Terminal className="w-4 h-4 text-cyan-400" />
                  Naukri Search Queries
                </div>
                <div className="space-y-2.5">
                  {(result.naukri_search_query || []).map((q, i) => (
                    <div
                      key={i}
                      className="flex items-start justify-between gap-2 bg-zinc-950/70 border border-zinc-800/80 rounded-xl p-2.5"
                    >
                      <code className="text-xs font-mono text-cyan-300 break-words leading-relaxed">
                        {q}
                      </code>
                      <CopyButton text={q} />
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-zinc-800/60 bg-[#09090b]/50 py-5 mt-auto">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-zinc-500">
          <p>&copy; 2026 Next Candidate. AI-assisted recruiting workspace.</p>
          <p className="font-mono text-[11px] text-zinc-600">
            Powered by FastAPI &amp; LangGraph
          </p>
        </div>
      </footer>
    </div>
  );
}
