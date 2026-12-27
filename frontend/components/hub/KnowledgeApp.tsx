"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { BookMarked, Download, Loader2, Pencil, Plus, Search, Trash2, Upload } from "lucide-react";
import { api } from "@/lib/api";
import { ago } from "@/lib/hub";
import { Button } from "@/components/ui/button";
import { Card, ErrorNote, Field, inputCls, Shell } from "./Shell";

type Entry = { id: string; question: string; answer: string; tags: string[]; uses: number; updated_at: string };
type Draft = { id?: string; question: string; answer: string; tags: string };
const EMPTY: Draft = { question: "", answer: "", tags: "" };

/** The user's own knowledge base: facts about their world that Aria answers from. */
export function KnowledgeApp() {
  const [list, setList] = useState<Entry[] | null>(null);
  const [q, setQ] = useState("");
  const [draft, setDraft] = useState<Draft | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [note, setNote] = useState<string | null>(null);
  const fileInput = useRef<HTMLInputElement>(null);
  const load = useCallback((query = "") => api<Entry[]>(`/api/knowledge${query ? `?q=${encodeURIComponent(query)}` : ""}`)
    .then(setList).catch((e) => setError(e.message)), []);
  useEffect(() => { load(); }, [load]);
  useEffect(() => { const t = setTimeout(() => load(q.trim()), 250); return () => clearTimeout(t); }, [q, load]);

  async function save() {
    if (!draft) return;
    setError(null);
    const body = { question: draft.question, answer: draft.answer, tags: draft.tags.split(",").map((t) => t.trim()).filter(Boolean) };
    try {
      await api(draft.id ? `/api/knowledge/${draft.id}` : "/api/knowledge", { method: draft.id ? "PUT" : "POST", body });
      setDraft(null); load(q.trim());
    } catch (e: any) { setError(e.message); }
  }

  async function importFile(f: File) {
    setError(null); setNote(null);
    try {
      const data = JSON.parse(await f.text());
      const entries = Array.isArray(data) ? data : data.entries;
      if (!Array.isArray(entries)) throw new Error("Expected a JSON list of {question, answer, tags} entries");
      const r = await api<{ added: number; errors: string[] }>("/api/knowledge/import", { method: "POST", body: { entries } });
      setNote(`Imported ${r.added} entr${r.added === 1 ? "y" : "ies"}.${r.errors.length ? " Skipped: " + r.errors.join("; ") : ""}`);
      load();
    } catch (e: any) { setError(e.message || "Couldn't read that file"); }
  }

  return (
    <Shell title="Knowledge" icon={BookMarked} actions={<>
      <Button size="sm" variant="ghost" title="Import a JSON file" onClick={() => fileInput.current?.click()}><Upload /> Import</Button>
      <Button size="sm" variant="ghost" asChild title="Download all entries as JSON"><a href="/api/knowledge/export"><Download /> Export</a></Button>
      <Button size="sm" onClick={() => setDraft({ ...EMPTY })}><Plus /> New entry</Button>
    </>}>
      <input ref={fileInput} type="file" accept=".json,application/json" className="hidden"
        onChange={(e) => { const f = e.target.files?.[0]; if (f) importFile(f); e.target.value = ""; }} />
      <p className="mb-4 text-sm text-muted-foreground">Facts about your world that a general AI can't know: opening hours, prices, contacts,
        how things work at home or at work. With no AI model connected, Aria answers from these first. With a model, the entries that match
        your message are given to it as trusted facts. Only you see them.</p>
      <ErrorNote error={error} />
      {note && <p className="mb-3 text-sm text-emerald-700 dark:text-emerald-400">{note}</p>}
      {draft && (
        <Card className="mb-4 space-y-3">
          <Field label="Question" hint="Write it the way you'd ask it, e.g. 'What are the shop opening hours?'">
            <input className={inputCls} value={draft.question} maxLength={300} onChange={(e) => setDraft({ ...draft, question: e.target.value })} autoFocus />
          </Field>
          <Field label="Answer"><textarea className={inputCls} rows={4} value={draft.answer} maxLength={5000} onChange={(e) => setDraft({ ...draft, answer: e.target.value })} /></Field>
          <Field label="Tags (optional)" hint="Comma-separated words that help find it, e.g. shop, hours"><input className={inputCls} value={draft.tags} onChange={(e) => setDraft({ ...draft, tags: e.target.value })} /></Field>
          <div className="flex gap-2"><Button disabled={!draft.question.trim() || !draft.answer.trim()} onClick={save}>Save entry</Button><Button variant="ghost" onClick={() => setDraft(null)}>Cancel</Button></div>
        </Card>
      )}
      <div className="relative mb-3">
        <Search className="absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
        <input className={`${inputCls} pl-9`} placeholder="Search your knowledge" value={q} onChange={(e) => setQ(e.target.value)} />
      </div>
      {!list ? <Loader2 className="animate-spin text-muted-foreground" /> : list.length === 0 ? (
        <Card><p className="text-sm text-muted-foreground">{q ? "Nothing matches." : "No entries yet. Add your first one with New entry."}</p></Card>
      ) : (
        <div className="space-y-2">
          {list.map((e) => (
            <Card key={e.id} className="p-3">
              <div className="flex items-start gap-2">
                <div className="min-w-0 flex-1">
                  <div className="font-medium">{e.question}</div>
                  <div className="whitespace-pre-wrap text-sm text-muted-foreground">{e.answer}</div>
                  <div className="mt-1 flex flex-wrap gap-1 text-xs text-muted-foreground">
                    {e.tags.map((t) => <span key={t} className="rounded bg-muted px-1.5 py-0.5">{t}</span>)}
                    <span>used {e.uses}× · updated {ago(e.updated_at)}</span>
                  </div>
                </div>
                <Button size="icon-sm" variant="ghost" title="Edit" onClick={() => setDraft({ id: e.id, question: e.question, answer: e.answer, tags: e.tags.join(", ") })}><Pencil /></Button>
                <Button size="icon-sm" variant="ghost" title="Delete" onClick={() => confirm("Delete this entry?") && api(`/api/knowledge/${e.id}`, { method: "DELETE" }).then(() => load(q.trim()))}><Trash2 /></Button>
              </div>
            </Card>
          ))}
        </div>
      )}
    </Shell>
  );
}
