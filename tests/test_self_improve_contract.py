"""The self-improvement loop's escalation protocol is split across two files.

`CONTRACT.md` states the rule; `SKILL.md` gives the worklog template the agent
actually writes. The rule is unexecutable if the template drops a field: before
2026-12-09 there was no `Blocker:`/`Notified:` pair, so a blocked run could only
conclude "no-action" and emit `[SILENT]`, which suppresses delivery. 17 blocked
runs (2026-11-23 → 2026-12-09) went unreported that way. These assertions keep
the two halves naming the same fields.
"""

from __future__ import annotations

from pathlib import Path

LOOP = Path(__file__).parent.parent


def _read(*parts: str) -> str:
    return LOOP.joinpath(*parts).read_text(encoding="utf-8")


def test_contract_defines_the_escalation_protocol():
    contract = _read("loops", "self-improve", "CONTRACT.md")
    assert "## Escalation" in contract
    assert "Notified: yes" in contract
    # A blocked run is explicitly not "nothing actionable".
    assert "Blocked is not the same as nothing to do" in contract


def test_skill_template_carries_the_fields_the_contract_reads():
    skill = _read("skills", "self-improvement", "SKILL.md")
    template = skill.split("## Append to worklog before stopping", 1)[1]
    for field in ("- Blocker:", "- Notified:", "Outcome:"):
        assert field in template, field


def test_skill_runs_the_escalation_check_before_concluding_no_action():
    skill = _read("skills", "self-improvement", "SKILL.md")
    assert "Escalation check" in skill
    assert "CONTRACT.md → Escalation" in skill
