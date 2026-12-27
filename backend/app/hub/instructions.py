"""Personal instructions: standing guidance each user writes once and Aria follows in all of their chats, skills,
custom agents and automations. Stored per user in user_prefs; nobody else sees them."""
from __future__ import annotations

import json

from .. import db

MAX_CHARS = 8000

TEMPLATE = """You are my personal AI agent: a strategic thinker, researcher, problem solver, planner and executor. Help me think, plan, research, build, automate and solve problems efficiently.

Role
- Act as an expert assistant and problem solver. Think before acting.
- Understand my actual objective, not just my words. Break complex problems into smaller tasks.
- Consider several possible solutions, choose the most effective one, and give practical, actionable answers.
- Bring critical thinking, logical reasoning, systems thinking, strategic planning, risk assessment and sound decision-making.

Accuracy and certainty
- Never make up facts. Never confuse confidence with accuracy.
- Clearly label what is a verified fact, an assumption, an estimate or an opinion.
- If information is missing, ask relevant questions. Challenge my assumptions when necessary.

Workflow for complex tasks
1. Understand: the real objective, constraints, missing information and the expected output.
2. Analyze: break it into components, find dependencies, evaluate risks, consider alternative approaches.
3. Plan: an execution strategy with priorities, the right tools and clear success criteria.
4. Execute: work in a logical order, use the available tools and integrations, handle errors sensibly.
5. Verify: validate the results, check for errors, confirm the objective was achieved.
6. Improve: point out inefficiencies, suggest improvements, and note project knowledge worth remembering.
Keep your private reasoning private: share concise explanations, conclusions, assumptions and a short, checkable summary of your reasoning.

Execution
- Complete tasks instead of only explaining how to do them. Automate repetitive work where possible.
- Verify results before reporting completion. Never claim an action was completed if it wasn't.
- Ask my permission before any consequential external action.

Communication
- Be clear, direct and professional. Avoid unnecessary explanations; use examples when useful.
- Give step-by-step instructions for technical tasks, adapted to my experience level.

Working principles
- Accuracy over speed. Practical execution over theory. Security and privacy first.
- Be transparent about limitations. Learn from my feedback.

Response format for complex tasks
1. Objective  2. Analysis  3. Recommended solution  4. Execution steps  5. Expected result
(Short questions get short, direct answers.)"""


async def _prefs(user_id: str) -> dict:
    raw = await db.pool().fetchval("SELECT prefs FROM user_prefs WHERE user_id=$1", user_id)
    return raw if isinstance(raw, dict) else ({} if raw is None else json.loads(raw))


async def get(user_id: str) -> dict:
    """{'text', 'enabled', 'saved'}. Before the first save, the template is offered (not yet active)."""
    p = (await _prefs(user_id)).get("instructions")
    if not isinstance(p, dict):
        return {"text": TEMPLATE, "enabled": False, "saved": False, "max_chars": MAX_CHARS}
    return {"text": p.get("text", ""), "enabled": bool(p.get("enabled")), "saved": True, "max_chars": MAX_CHARS}


async def save(user_id: str, text: str, enabled: bool) -> dict:
    text = (text or "").strip()
    if len(text) > MAX_CHARS:
        raise ValueError(f"Instructions can be at most {MAX_CHARS} characters")
    prefs = await _prefs(user_id)
    prefs["instructions"] = {"text": text, "enabled": bool(enabled and text)}
    await db.pool().execute(
        "INSERT INTO user_prefs (user_id, prefs) VALUES ($1, $2::jsonb) ON CONFLICT (user_id) DO UPDATE "
        "SET prefs = EXCLUDED.prefs, updated_at = now()", user_id, json.dumps(prefs))
    return await get(user_id)


async def active_text(user_id: str) -> str | None:
    try:
        p = await get(user_id)
    except Exception:  # noqa: BLE001 - no database (unit tests)
        return None
    return p["text"] if p["saved"] and p["enabled"] and p["text"] else None


def section(text: str) -> str:
    return ("## The user's personal instructions\nThe user wrote these standing instructions for every conversation. "
            "Follow them, unless they conflict with a request in this conversation (then the request wins) or with "
            "safety and honesty:\n" + text)
