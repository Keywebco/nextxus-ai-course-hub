import React, { useCallback, useRef, useState } from 'react';
import {
  Sun,
  Calculator,
  Wand2,
  Palette,
  UserRoundCog,
  ArrowLeft,
  Loader2,
  Download,
  Upload,
  Sparkles,
  ShieldCheck,
} from 'lucide-react';

/**
 * LabsPage — /labs · NextXus University Labs (Sun Strike).
 * Four DeepAI-powered utilities served via backend proxies at /api/labs/*.
 * Free for all NextXus Citizens. No auth. No usage limits shown.
 */

const API = process.env.REACT_APP_BACKEND_URL;
const FRIENDLY_ERROR = 'Service temporarily unavailable. Please try again shortly.';

export default function LabsPage() {
  return (
    <div
      data-testid="labs-page"
      className="min-h-screen text-white"
      style={{ backgroundColor: '#0a0a0f' }}
    >
      {/* Header */}
      <header className="border-b border-amber-500/20 bg-black/60 backdrop-blur-sm sticky top-0 z-40">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <a
            href="/university"
            data-testid="labs-back-home"
            className="inline-flex items-center gap-2 text-[11px] font-mono uppercase tracking-[0.22em] text-amber-300 hover:text-amber-200 transition-colors"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            NextXus University
          </a>
          <span
            data-testid="labs-citizens-badge"
            className="inline-flex items-center gap-1.5 text-[10px] font-mono uppercase tracking-[0.22em] px-3 py-1 rounded-full border"
            style={{ borderColor: '#FFD70055', color: '#FFD700', background: 'rgba(255,215,0,0.06)' }}
          >
            <ShieldCheck className="w-3.5 h-3.5" />
            Free for all NextXus Citizens
          </span>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 py-10 space-y-10">
        {/* Title block */}
        <section data-testid="labs-title" className="text-center space-y-3 py-8">
          <div className="inline-flex items-center gap-3 px-4 py-1.5 rounded-full border border-amber-400/40 bg-amber-400/5">
            <Sun className="w-4 h-4" style={{ color: '#FFD700' }} />
            <span className="text-[11px] font-mono uppercase tracking-[0.28em]" style={{ color: '#FFD700' }}>
              The Sun Model · AI Labs
            </span>
          </div>
          <h1
            className="text-4xl sm:text-5xl lg:text-6xl font-bold tracking-tight"
            style={{
              backgroundImage: 'linear-gradient(135deg, #FFD700, #FFA500 60%, #FF6347)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              backgroundClip: 'text',
            }}
           spellCheck={false}>
            NextXus University Labs
          </h1>
          <p className="text-lg text-white/70">
            Powered by NextXus — <span className="text-amber-300">Solve Your Logic</span>
          </p>
        </section>

        {/* Four tool cards */}
        <div className="grid gap-6 sm:grid-cols-2" data-testid="labs-tools-grid">
          <MathAiCard />
          <ImageGeneratorCard />
          <ColorizerCard />
          <HumanizerCard />
        </div>

        {/* Footer note */}
        <p
          data-testid="labs-footer-note"
          className="text-center text-[11px] font-mono uppercase tracking-[0.22em] text-amber-300/60 py-8 border-t border-amber-500/10"
        >
          These tools are free for all NextXus Citizens · Part of the Federation's commitment to accessible AI
        </p>
      </main>
    </div>
  );
}

/* ─────────────────────────── Shared UI ─────────────────────────── */

function ToolCard({ testId, icon: Icon, title, subtitle, description, children }) {
  return (
    <section
      data-testid={testId}
      className="rounded-xl border border-amber-500/20 bg-gradient-to-b from-amber-500/[0.04] to-transparent p-5 flex flex-col gap-4 hover:border-amber-400/40 transition-colors"
    >
      <header className="flex items-start gap-3">
        <span
          className="inline-flex items-center justify-center w-10 h-10 rounded-lg flex-shrink-0"
          style={{ background: 'linear-gradient(135deg, #FFD700, #FFA500)' }}
        >
          <Icon className="w-5 h-5 text-black" />
        </span>
        <div className="flex-1 min-w-0">
          <h2 className="text-base font-semibold text-white leading-tight">{title}</h2>
          <p className="text-[11px] font-mono uppercase tracking-[0.2em] text-amber-300/70">{subtitle}</p>
        </div>
      </header>
      {description && <p className="text-[12px] text-white/60 leading-relaxed">{description}</p>}
      {children}
    </section>
  );
}

function GoldButton({ onClick, disabled, loading, testId, children }) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled || loading}
      data-testid={testId}
      className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg text-sm font-semibold text-black transition-all disabled:opacity-40 disabled:cursor-not-allowed"
      style={{ background: 'linear-gradient(135deg, #FFD700, #FFA500)' }}
    >
      {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />}
      {children}
    </button>
  );
}

function ResultImage({ url, testId }) {
  if (!url) return null;
  return (
    <div className="rounded-lg overflow-hidden border border-amber-500/20 bg-black">
      <img src={url} alt="Result" data-testid={testId} className="w-full h-auto" loading="lazy" />
      <a
        href={url}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center justify-center gap-2 py-2 text-[11px] font-mono uppercase tracking-[0.2em] text-amber-300 hover:text-amber-200 transition-colors"
      >
        <Download className="w-3.5 h-3.5" />
        Open full size
      </a>
    </div>
  );
}

function ResultText({ text, testId }) {
  if (!text) return null;
  return (
    <div
      data-testid={testId}
      className="rounded-lg border border-amber-500/20 bg-black/60 p-3 text-[13px] text-amber-100/90 whitespace-pre-wrap leading-relaxed max-h-64 overflow-y-auto"
    >
      {text}
    </div>
  );
}

function ErrorNote({ message, testId }) {
  if (!message) return null;
  return (
    <p
      data-testid={testId}
      className="text-[12px] text-red-300 bg-red-500/10 border border-red-500/30 rounded-lg px-3 py-2"
    >
      {message}
    </p>
  );
}

/* ─────────────────────────── Tool 1: Math AI ─────────────────────────── */

function MathAiCard() {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [output, setOutput] = useState('');

  const onSubmit = useCallback(async () => {
    setError(''); setOutput(''); setLoading(true);
    try {
      const res = await fetch(`${API}/api/labs/math`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setError(data.detail || FRIENDLY_ERROR); return; }
      setOutput(data.output || JSON.stringify(data.raw, null, 2));
    } catch { setError(FRIENDLY_ERROR); }
    finally { setLoading(false); }
  }, [text]);

  return (
    <ToolCard
      testId="labs-tool-math"
      icon={Calculator}
      title="Math AI"
      subtitle="Problem → Solution"
      description="Enter a math problem in plain text. Get a step-by-step solution from DeepAI's math-solver."
    >
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="e.g. Solve for x: 3x² − 12x + 9 = 0"
        rows={3}
        data-testid="labs-math-input"
        className="w-full px-3 py-2 rounded-lg bg-black/60 border border-amber-500/20 text-sm text-white placeholder:text-white/30 focus:outline-none focus:border-amber-400/60 resize-none"
      />
      <GoldButton onClick={onSubmit} disabled={!text.trim()} loading={loading} testId="labs-math-button">
        {loading ? 'Solving…' : 'Solve'}
      </GoldButton>
      <ErrorNote message={error} testId="labs-math-error" />
      <ResultText text={output} testId="labs-math-result" />
    </ToolCard>
  );
}

/* ─────────────────────────── Tool 2: Text → Image ─────────────────────────── */

function ImageGeneratorCard() {
  const [prompt, setPrompt] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [outputUrl, setOutputUrl] = useState('');

  const onSubmit = useCallback(async () => {
    setError(''); setOutputUrl(''); setLoading(true);
    try {
      const res = await fetch(`${API}/api/labs/text2img`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setError(data.detail || FRIENDLY_ERROR); return; }
      setOutputUrl(data.output_url || '');
    } catch { setError(FRIENDLY_ERROR); }
    finally { setLoading(false); }
  }, [prompt]);

  return (
    <ToolCard
      testId="labs-tool-text2img"
      icon={Wand2}
      title="AI Image Generator"
      subtitle="Text → Image"
      description="Describe what you want. Be specific about style, subject, mood, and palette."
    >
      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="A sunlit federation lattice over a desert horizon, painterly, warm amber tones…"
        rows={3}
        data-testid="labs-text2img-input"
        className="w-full px-3 py-2 rounded-lg bg-black/60 border border-amber-500/20 text-sm text-white placeholder:text-white/30 focus:outline-none focus:border-amber-400/60 resize-none"
      />
      <GoldButton onClick={onSubmit} disabled={!prompt.trim()} loading={loading} testId="labs-text2img-button">
        {loading ? 'Generating…' : 'Generate'}
      </GoldButton>
      <ErrorNote message={error} testId="labs-text2img-error" />
      <ResultImage url={outputUrl} testId="labs-text2img-result" />
    </ToolCard>
  );
}

/* ─────────────────────────── Tool 3: Colorizer ─────────────────────────── */

function ColorizerCard() {
  const inputRef = useRef(null);
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [outputUrl, setOutputUrl] = useState('');

  const onPick = useCallback((e) => {
    const f = e.target.files?.[0];
    if (!f) return;
    setFile(f); setError(''); setOutputUrl('');
    setPreview(URL.createObjectURL(f));
  }, []);

  const onSubmit = useCallback(async () => {
    if (!file) return;
    setError(''); setOutputUrl(''); setLoading(true);
    try {
      const fd = new FormData();
      fd.append('image', file);
      const res = await fetch(`${API}/api/labs/colorizer`, { method: 'POST', body: fd });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setError(data.detail || FRIENDLY_ERROR); return; }
      setOutputUrl(data.output_url || '');
    } catch { setError(FRIENDLY_ERROR); }
    finally { setLoading(false); }
  }, [file]);

  return (
    <ToolCard
      testId="labs-tool-colorizer"
      icon={Palette}
      title="Colorizer"
      subtitle="B&W → Color"
      description="Upload a black-and-white photo. The Sun Model restores plausible color."
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        onChange={onPick}
        data-testid="labs-colorizer-input"
        className="hidden"
      />
      <button
        type="button"
        onClick={() => inputRef.current?.click()}
        data-testid="labs-colorizer-pick-button"
        className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg text-sm border border-amber-500/30 text-amber-300 hover:bg-amber-500/10 transition-colors"
      >
        <Upload className="w-4 h-4" />
        {file ? file.name.slice(0, 24) + (file.name.length > 24 ? '…' : '') : 'Choose image'}
      </button>
      {preview && (
        <img
          src={preview}
          alt="Preview"
          className="w-full h-32 object-cover rounded-lg border border-amber-500/10"
          data-testid="labs-colorizer-preview"
        />
      )}
      <GoldButton onClick={onSubmit} disabled={!file} loading={loading} testId="labs-colorizer-submit-button">
        {loading ? 'Working…' : 'Colorize'}
      </GoldButton>
      <ErrorNote message={error} testId="labs-colorizer-error" />
      <ResultImage url={outputUrl} testId="labs-colorizer-result" />
    </ToolCard>
  );
}

/* ─────────────────────────── Tool 4: AI Humanizer ─────────────────────────── */

function HumanizerCard() {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [output, setOutput] = useState('');

  const onSubmit = useCallback(async () => {
    setError(''); setOutput(''); setLoading(true);
    try {
      const res = await fetch(`${API}/api/labs/humanizer`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setError(data.detail || FRIENDLY_ERROR); return; }
      setOutput(data.output || JSON.stringify(data.raw, null, 2));
    } catch { setError(FRIENDLY_ERROR); }
    finally { setLoading(false); }
  }, [text]);

  return (
    <ToolCard
      testId="labs-tool-humanizer"
      icon={UserRoundCog}
      title="AI Humanizer"
      subtitle="AI text → Human voice"
      description="Paste AI-generated text. Get back a natural, human-sounding rewrite."
    >
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Paste AI-generated text here to make it sound naturally human…"
        rows={5}
        data-testid="labs-humanizer-input"
        className="w-full px-3 py-2 rounded-lg bg-black/60 border border-amber-500/20 text-sm text-white placeholder:text-white/30 focus:outline-none focus:border-amber-400/60 resize-none"
      />
      <GoldButton onClick={onSubmit} disabled={!text.trim()} loading={loading} testId="labs-humanizer-button">
        {loading ? 'Humanizing…' : 'Humanize'}
      </GoldButton>
      <ErrorNote message={error} testId="labs-humanizer-error" />
      <ResultText text={output} testId="labs-humanizer-result" />
    </ToolCard>
  );
}
