"use client";

import { useEffect, useState } from "react";
import { Loader2, RotateCcw, Settings } from "lucide-react";
import { api } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Card, ErrorNote, Shell } from "./Shell";

type Instr = { text: string; enabled: boolean; saved: boolean; max_chars: number; template: string };

/** Personal instructions: standing guidance Aria follows in all of this user's chats, skills, agents and automations. */
export function SettingsApp() {
  const [data, setData] = useState<Instr | null>(null);
  const [text, setText] = useState("");
  const [enabled, setEnabled] = useState(true);
  const [busy, setBusy] = useState(false);
  const [saved, setSaved] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api<Instr>("/api/me/instructions").then((d) => { setData(d); setText(d.text); setEnabled(d.saved ? d.enabled : true); })
      .catch((e) => setError(e.message));
  }, []);

  async function save() {
    setBusy(true); setError(null);
    try {
      const d = await api<Instr>("/api/me/instructions", { method: "PUT", body: { text, enabled } });
      setData(d); setSaved(true); setTimeout(() => setSaved(false), 2000);
    } catch (e: any) { setError(e.message); } finally { setBusy(false); }
  }

  const dirty = data && (text !== data.text || enabled !== data.enabled || !data.saved);
  return (
    <Shell title="Settings" icon={Settings}>
      <Card className="space-y-3">
        <div>
          <h2 className="font-medium">Your instructions</h2>
          <p className="text-sm text-muted-foreground">Standing instructions Aria follows in all your chats, and in skills, custom agents and
            automations that run for you. Only you see them. A request in a chat always wins over these.</p>
        </div>
        {!data ? <Loader2 className="animate-spin text-muted-foreground" /> : <>
          {!data.saved && (
            <p className="rounded-lg border border-amber-500/40 bg-amber-500/10 px-3 py-2 text-sm">
              Pre-filled with the "personal AI agent" instructions. They aren't active until you press <b>Save</b>.
            </p>
          )}
          <textarea value={text} onChange={(e) => setText(e.target.value)} rows={18} maxLength={data.max_chars}
            className="w-full rounded-lg border bg-background px-3 py-2 font-mono text-sm leading-6 outline-none focus:ring-1 focus:ring-ring" />
          <div className="flex flex-wrap items-center gap-3 text-sm">
            <label className="flex items-center gap-2"><input type="checkbox" checked={enabled} onChange={(e) => setEnabled(e.target.checked)} /> Use these instructions</label>
            <span className="text-xs text-muted-foreground">{text.length.toLocaleString()} / {data.max_chars.toLocaleString()} characters</span>
            <button className="inline-flex items-center gap-1 text-xs text-muted-foreground underline" onClick={() => setText(data.template)}>
              <RotateCcw className="h-3 w-3" /> Reset to the personal-agent template</button>
          </div>
          <p className="text-xs text-muted-foreground">Tip: with a free local model, long instructions make every answer start a little later.</p>
          <ErrorNote error={error} />
          <Button onClick={save} disabled={busy || !dirty}>{busy && <Loader2 className="animate-spin" />}{saved ? "Saved" : "Save"}</Button>
        </>}
      </Card>
    </Shell>
  );
}
