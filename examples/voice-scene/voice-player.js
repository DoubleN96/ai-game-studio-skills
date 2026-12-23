// Dialogue voices for a web game: one clip per line, subtitles always, mute remembered, safe if a clip fails.
const KEY = 'voices-muted';
const store = { get: () => { try { return localStorage.getItem(KEY) === '1'; } catch { return false; } }, set: v => { try { localStorage.setItem(KEY, v ? '1' : '0'); } catch { /* private mode */ } } };
const wait = (ms, signal) => new Promise(r => { const t = setTimeout(r, ms); signal.addEventListener('abort', () => { clearTimeout(t); r(); }, { once: true }); });

export class VoicePlayer {
  // onLine(line or null): draw or clear the subtitle. duck(on): lower your music while someone speaks.
  constructor({ base, onLine, duck = () => {} }) {
    Object.assign(this, { base, onLine, duck, muted: store.get(), audio: new Audio(), run: null });
    this.audio.muted = this.muted;
  }
  setMuted(on) { this.muted = this.audio.muted = on; store.set(on); }
  stop() { this.run?.abort(); this.run = null; this.audio.pause(); this.duck(false); this.onLine(null); }
  async play(lines) {
    this.stop();
    const run = this.run = new AbortController();
    for (const line of lines) {
      await wait(line.pause_ms ?? 400, run.signal);
      if (run.signal.aborted) return false;
      this.onLine(line);
      this.duck(!this.muted);
      await this.say(line, run.signal);
      if (run.signal.aborted) return false;
      this.duck(false);
    }
    await wait(700, run.signal);
    if (run.signal.aborted) return false;
    this.stop();
    return true;
  }
  say(line, signal) {
    const readingTime = 700 + line.text.length * 55; // used when the clip is missing or blocked
    return new Promise(resolve => {
      const a = this.audio;
      const done = () => { a.onended = a.onerror = null; resolve(); };
      const fallback = () => { a.onended = a.onerror = null; wait(readingTime, signal).then(resolve); };
      signal.addEventListener('abort', done, { once: true });
      a.onended = done;
      a.onerror = fallback;
      a.src = this.base + (line.file ?? line.id + '.mp3');
      a.play().catch(() => { if (!signal.aborted && a.onended) fallback(); });
    });
  }
}
