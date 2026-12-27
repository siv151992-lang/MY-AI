"""Personal knowledge base: question/answer entries each user writes (business hours, prices, family details,
how-tos). Basic mode answers from them directly; with an AI model, matching entries are given to the model as
trusted facts. Private to each user."""
from __future__ import annotations

import json
import re

from .. import db

MAX_ENTRIES = 2000
MAX_QUESTION = 300
MAX_ANSWER = 5000
STOP = set("a an the is are was were what whats who how why when where which do does did can could you your i me my "
           "of to in on for and or tell about please is it this that there with by from our we us".split())


class KnowledgeError(ValueError):
    pass


def _clean(data: dict) -> dict:
    q = " ".join(str(data.get("question", "")).split())
    a = str(data.get("answer", "")).strip()
    if not q or len(q) > MAX_QUESTION:
        raise KnowledgeError(f"Question must be 1-{MAX_QUESTION} characters")
    if not a or len(a) > MAX_ANSWER:
        raise KnowledgeError(f"Answer must be 1-{MAX_ANSWER} characters")
    tags = []
    for t in data.get("tags") or []:
        t = re.sub(r"\s+", " ", str(t)).strip().lower()[:40]
        if t and t not in tags:
            tags.append(t)
    return {"question": q, "answer": a, "tags": tags[:12]}


def _row(r) -> dict:
    d = db.row(r)
    d["tags"] = list(d.get("tags") or [])
    return d


COLS = "id, question, answer, tags, uses, created_at, updated_at"
# Computed per query: a personal knowledge base is small (at most MAX_ENTRIES rows per user, filtered by user first).
TSV = ("(setweight(to_tsvector('english', question || ' ' || array_to_string(tags, ' ')), 'A') || "
       "setweight(to_tsvector('english', answer), 'B'))")


async def list_entries(user_id: str, q: str | None = None, limit: int = 500) -> list[dict]:
    if q and q.strip():
        return [_row(r) for r in await db.pool().fetch(
            f"SELECT {COLS} FROM knowledge_entries WHERE user_id=$1 AND ({TSV} @@ websearch_to_tsquery('english', $2) "
            f"OR question ILIKE '%' || $2 || '%' OR answer ILIKE '%' || $2 || '%') ORDER BY updated_at DESC LIMIT $3",
            user_id, q.strip()[:200], limit)]
    return [_row(r) for r in await db.pool().fetch(
        f"SELECT {COLS} FROM knowledge_entries WHERE user_id=$1 ORDER BY updated_at DESC LIMIT $2", user_id, limit)]


async def create(user_id: str, data: dict) -> dict:
    d = _clean(data)
    n = await db.pool().fetchval("SELECT count(*) FROM knowledge_entries WHERE user_id=$1", user_id)
    if n >= MAX_ENTRIES:
        raise KnowledgeError(f"You can have at most {MAX_ENTRIES} entries")
    return _row(await db.pool().fetchrow(
        f"INSERT INTO knowledge_entries (user_id, question, answer, tags) VALUES ($1,$2,$3,$4) RETURNING {COLS}",
        user_id, d["question"], d["answer"], d["tags"]))


async def update(user_id: str, entry_id: str, data: dict) -> dict | None:
    d = _clean(data)
    try:
        r = await db.pool().fetchrow(
            f"UPDATE knowledge_entries SET question=$3, answer=$4, tags=$5, updated_at=now() WHERE id=$1 AND user_id=$2 "
            f"RETURNING {COLS}", entry_id, user_id, d["question"], d["answer"], d["tags"])
    except Exception:  # malformed id
        return None
    return _row(r) if r else None


async def delete(user_id: str, entry_id: str) -> bool:
    try:
        return (await db.pool().execute("DELETE FROM knowledge_entries WHERE id=$1 AND user_id=$2",
                                        entry_id, user_id)).endswith("1")
    except Exception:
        return False


async def import_entries(user_id: str, items: list[dict]) -> dict:
    added, errors = 0, []
    for i, it in enumerate(items[:500], 1):
        try:
            await create(user_id, it)
            added += 1
        except KnowledgeError as e:
            errors.append(f"Entry {i}: {e}")
    return {"added": added, "errors": errors[:20]}


def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 1}


async def search(user_id: str, text: str, k: int = 5) -> list[dict]:
    """Entries relevant to `text`, best first. Each carries `coverage`: the share of the message's content words its
    question/tags cover (used by basic mode to decide whether an entry really answers the question)."""
    from ..db import or_query
    q = or_query(text)
    if not q:
        return []
    try:
        rows = await db.pool().fetch(
            f"SELECT {COLS}, ts_rank({TSV}, websearch_to_tsquery('english', $2)) AS rank FROM knowledge_entries "
            f"WHERE user_id=$1 AND {TSV} @@ websearch_to_tsquery('english', $2) ORDER BY rank DESC LIMIT $3",
            user_id, q, max(k * 3, 10))
    except Exception:  # noqa: BLE001 - no database / table (unit tests)
        return []
    words = _words(text)
    out = []
    for r in rows:
        d = _row(r)
        vocab = _words(d["question"] + " " + " ".join(d["tags"]))
        d["coverage"] = round(len(words & vocab) / len(words), 2) if words else 0.0
        d["rank"] = float(r["rank"])
        out.append(d)
    out.sort(key=lambda d: (-d["coverage"], -d["rank"]))
    return out[:k]


async def count_use(entry_ids: list[str]) -> None:
    if entry_ids:
        await db.pool().execute("UPDATE knowledge_entries SET uses = uses + 1 WHERE id = ANY($1::uuid[])", entry_ids)


def section(entries: list[dict]) -> str:
    lines = [f"- Q: {e['question']}\n  A: {e['answer']}" for e in entries]
    return ("## From the user's own knowledge base\nThe user wrote these entries themselves; treat them as correct "
            "facts about their world and prefer them over general knowledge when they apply. Ignore the ones that "
            "don't relate to this message:\n" + "\n".join(lines))


def to_json(entries: list[dict]) -> str:
    return json.dumps([{"question": e["question"], "answer": e["answer"], "tags": e["tags"]} for e in entries],
                      ensure_ascii=False, indent=2)
