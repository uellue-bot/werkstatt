"""Unit tests of loop-state and loop-watch, without the network.

Run: python3 -I test_loop_state.py   (from any directory)
Inputs are gh outputs recorded on 2026-12-16 into fixtures/since-1215 (metadata only,
`loop-state --record`); some tests change one recorded record to get a case the trackers
did not have that day (an open PR from a bot branch, a reopened issue); each says which.
gh and werkstatt-read are replaced by fakes; no test reads or writes GitHub.
"""

import contextlib
import copy
import datetime as dt
import importlib.machinery
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_module(name, filename):
    loader = importlib.machinery.SourceFileLoader(name, os.path.join(HERE, filename))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


ls = load_module("loop_state", "loop-state")
lw = load_module("loop_watch", "loop-watch")

FIX = os.path.join(HERE, "fixtures", "since-1215")
SINCE = "2026-12-15T16:00:00Z"


def load(name):
    with open(os.path.join(FIX, name + ".json")) as f:
        return json.load(f)


with open(os.path.join(HERE, "config.json")) as _f:
    CFG = json.load(_f)
BASE = {
    "issues_open": load("issues_open"),
    "prs_open": load("prs_open"),
    "issues_upd": load("issues_upd"),
    "prs_upd": load("prs_upd"),
    "upstream_prs": {
        "modama-rdm/devvm": load("prlist_modama-rdm_devvm"),
        "uellue/werkstatt": load("prlist_uellue_werkstatt"),
        "uellue/skills": load("prlist_uellue_skills"),
    },
    "branches": {
        "uellue-bot/devvm": load("branches_uellue-bot_devvm"),
        "uellue-bot/werkstatt": load("branches_uellue-bot_werkstatt"),
    },
}


def data():
    return copy.deepcopy(BASE)


def session(handovers=(), items=(), steps=(), **extra):
    return dict(
        {
            "last_sync": SINCE,
            "handovers": list(handovers),
            "items": list(items),
            "principal_steps": list(steps),
            "routines": {},
        },
        **extra,
    )


def acts(rows):
    """(act, key) of the rows; "assigned" rows (open issues assigned to the principal in the
    recording) are left out where a test is about something else."""
    return sorted((r["act"], r.get("key")) for r in rows if r["act"] != "assigned")


def reopen_issue(d, repo, n):
    """Synthetic: the issue repo#n is open again (copied from its closed record)."""
    rec = next(r for r in d["issues_upd"] if r["repository"]["nameWithOwner"] == repo and r["number"] == n)
    rec = dict(rec, state="open", closedAt=None)
    d["issues_open"].append(rec)
    d["issues_upd"] = [
        r for r in d["issues_upd"] if not (r["repository"]["nameWithOwner"] == repo and r["number"] == n)
    ] + [rec]


def drop_issue(d, repo, n):
    """Synthetic: repo#n is in no search result (the index has not caught up)."""
    for k in ("issues_open", "issues_upd"):
        d[k] = [r for r in d[k] if not (r["repository"]["nameWithOwner"] == repo and r["number"] == n)]


def open_bot_pr(d, number, ci, mergeable="MERGEABLE", draft=False, updated=None, head="bb92801e"):
    """Synthetic: modama-rdm/devvm#number (a merged bot PR) is open with the given CI."""
    checks = {"none": []}.get(
        ci,
        [
            {
                "status": "COMPLETED" if ci != "pending" else "IN_PROGRESS",
                "conclusion": {"success": "SUCCESS", "failure": "FAILURE", "pending": ""}.get(ci, ""),
            }
        ],
    )
    for pr in d["upstream_prs"]["modama-rdm/devvm"]:
        if pr["number"] == number:
            pr.update(
                state="OPEN",
                mergedAt=None,
                closedAt=None,
                mergeable=mergeable,
                isDraft=draft,
                statusCheckRollup=checks,
                headRefOid=head,
            )
            if updated:
                pr["updatedAt"] = updated
            return pr
    raise KeyError(number)


def later(t, seconds):
    return ls.fmt_t(ls.parse_t(t) + dt.timedelta(seconds=seconds))


# ================================================================ loop-state: decide()
class HandOvers(unittest.TestCase):
    def test_branch_without_pr_is_to_open_with_compare_link(self):
        s = ls.decide(
            CFG,
            session([{"issue": "uellue-bot/devvm#46", "branch": "extra-keys", "covers": []}]),
            SINCE,
            data(),
            {},
        )
        self.assertEqual(acts(s["waits"]), [("to open", "uellue-bot/devvm#46")])
        self.assertEqual(
            s["waits"][0]["url"], "https://github.com/modama-rdm/devvm/compare/main...uellue-bot:extra-keys"
        )

    def test_no_branch_is_a_post(self):
        s = ls.decide(
            CFG, session([{"issue": "uellue-bot/devvm#52", "branch": None, "covers": []}]), SINCE, data(), {}
        )
        self.assertEqual(acts(s["waits"]), [("post", "uellue-bot/devvm#52")])

    def test_closed_hand_over_is_dropped_not_waiting(self):
        # recorded: d#45 was closed at 16:54 after #35 merged
        s = ls.decide(
            CFG,
            session([{"issue": "uellue-bot/devvm#45", "branch": "setup-dev-parts", "covers": []}]),
            SINCE,
            data(),
            {},
        )
        self.assertEqual(acts(s["waits"]), [])
        self.assertEqual(acts(s["for_session"]), [("drop", "uellue-bot/devvm#45")])

    def test_hand_over_missing_from_search_is_kept_not_dropped(self):
        # review 1: written right after the search snapshot (index lag); synthetic d#999
        s = ls.decide(
            CFG,
            session(
                [
                    {"issue": "uellue-bot/devvm#999", "branch": "new-branch", "covers": []},
                    {"issue": "uellue-bot/devvm#998", "branch": None, "covers": []},
                ]
            ),
            SINCE,
            data(),
            {},
        )
        self.assertEqual(acts(s["for_session"]), [])
        self.assertEqual(
            acts(s["waits"]), [("post", "uellue-bot/devvm#998"), ("to open", "uellue-bot/devvm#999")]
        )
        self.assertIn("state unknown", s["waits"][0]["note"] + s["waits"][1]["note"])

    def test_hand_over_lag_over_two_runs(self):
        # review 1: run 1 does not find d#46 yet (synthetic), run 2 does: never a drop
        d1 = data()
        drop_issue(d1, "uellue-bot/devvm", 46)
        ho = [{"issue": "uellue-bot/devvm#46", "branch": "extra-keys", "covers": []}]
        first = ls.decide(CFG, session(ho), SINCE, d1, {}, now=SINCE)
        self.assertEqual(acts(first["waits"]), [("to open", "uellue-bot/devvm#46")])
        second = ls.decide(CFG, session(ho), later(SINCE, 60), data(), first, now=later(SINCE, 60))
        self.assertEqual(acts(second["waits"]), [("to open", "uellue-bot/devvm#46")])
        self.assertEqual(second["waits"][0]["note"], "")

    def test_hand_over_closed_earlier_known_from_previous_state(self):
        # d#45 closed in run 1; run 2's searches no longer return it: still a drop
        ho = [{"issue": "uellue-bot/devvm#45", "branch": "setup-dev-parts", "covers": []}]
        first = ls.decide(CFG, session(ho), SINCE, data(), {})
        d2 = data()
        drop_issue(d2, "uellue-bot/devvm", 45)
        second = ls.decide(CFG, session(ho), "2026-12-16T09:00:00Z", d2, first)
        self.assertEqual(acts(second["for_session"]), [("drop", "uellue-bot/devvm#45")])

    def test_hand_over_on_a_repo_not_in_config_is_reported_not_a_crash(self):
        s = ls.decide(
            CFG,
            session(
                [
                    {"issue": "someone/else#3", "branch": "b", "covers": []},
                    {"issue": "garbage", "branch": "b", "covers": []},
                ]
            ),
            SINCE,
            data(),
            {},
        )
        self.assertEqual(acts(s["for_session"]), [("check", "garbage"), ("check", "someone/else#3")])

    def test_on_hold_is_neither_to_open_nor_drop(self):
        reason = "goes with the implementation"
        for issue in ("uellue-bot/devvm#46", "uellue-bot/devvm#45"):  # open, closed
            s = ls.decide(
                CFG,
                session([{"issue": issue, "branch": "extra-keys", "covers": []}], on_hold={issue: reason}),
                SINCE,
                data(),
                {},
            )
            self.assertEqual(acts(s["waits"]), [("on hold", issue)])
            self.assertEqual(acts(s["for_session"]), [])
            self.assertEqual(s["waits"][-1]["note"], reason)

    def test_merged_pr_gives_after_merge_and_upstream_close(self):
        d = data()
        reopen_issue(d, "uellue-bot/devvm", 45)  # synthetic: the hand-over still open
        reopen_issue(d, "uellue-bot/devvm", 39)  # synthetic: the covered issue still open
        ho = {
            "issue": "uellue-bot/devvm#45",
            "branch": "setup-dev-parts",
            "covers": ["uellue-bot/devvm#39", "modama-rdm/devvm#24"],
        }
        s = ls.decide(CFG, session([ho]), SINCE, d, {})
        self.assertEqual(acts(s["after_merge"]), [("close", "uellue-bot/devvm#39")])
        self.assertIn(("close upstream", "modama-rdm/devvm#24"), acts(s["waits"]))
        self.assertIn(("close hand-over", "uellue-bot/devvm#45"), acts(s["for_session"]))
        # recorded: branch setup-dev-parts is already deleted on the fork
        self.assertNotIn("delete branch", [f["act"] for f in s["for_session"]])

    def test_merged_pr_with_branch_left_asks_to_delete(self):
        d = data()
        d["branches"]["uellue-bot/devvm"].append("setup-dev-parts")  # synthetic
        s = ls.decide(CFG, session(), SINCE, d, {})
        self.assertIn(("delete branch", "modama-rdm/devvm#35"), acts(s["for_session"]))


class OpenPullRequests(unittest.TestCase):
    def run_case(self, now=None, **kw):
        d = data()
        open_bot_pr(d, 35, **kw)
        reopen_issue(d, "uellue-bot/devvm", 45)
        ho = {"issue": "uellue-bot/devvm#45", "branch": "setup-dev-parts", "covers": []}
        s = ls.decide(CFG, session([ho]), SINCE, d, {}, now=now)
        s["waits"] = [w for w in s["waits"] if w["act"] != "assigned"]  # recorded assignments
        return s

    def test_green_and_mergeable_is_to_merge(self):
        s = self.run_case(ci="success")
        self.assertEqual(acts(s["waits"]), [("to merge", "modama-rdm/devvm#35")])

    def test_red_pending_draft_conflict(self):
        self.assertEqual(self.run_case(ci="failure")["waits"][0]["act"], "red")
        self.assertEqual(self.run_case(ci="pending")["waits"][0]["act"], "pending")
        self.assertEqual(self.run_case(ci="success", draft=True)["waits"][0]["act"], "draft")
        self.assertEqual(self.run_case(ci="success", mergeable="CONFLICTING")["waits"][0]["act"], "conflict")

    def test_no_checks_is_pending_then_no_ci_never_to_merge(self):
        # review 4: right after opening or a push the rollup is empty
        t = "2026-12-16T09:00:00Z"
        self.assertEqual(self.run_case(ci="none", updated=t, now=later(t, 60))["waits"][0]["act"], "pending")
        self.assertEqual(self.run_case(ci="none", updated=t, now=later(t, 601))["waits"][0]["act"], "no CI")
        self.assertEqual(
            self.run_case(ci="none", updated=t)["waits"][0]["act"], "pending"
        )  # no time: not final

    def test_new_head_restarts_the_grace_time(self):
        t = "2026-12-16T09:00:00Z"
        d = data()
        open_bot_pr(d, 35, ci="none", updated=t, head="aaa")
        first = ls.decide(CFG, session(), SINCE, d, {}, now=later(t, 700))
        self.assertEqual(first["items"]["modama-rdm/devvm#35"]["head_seen_at"], t)
        d2 = data()
        open_bot_pr(d2, 35, ci="none", updated=later(t, 650), head="bbb")  # pushed at +650 s
        second = ls.decide(CFG, session(), SINCE, d2, first, now=later(t, 700))
        self.assertEqual(
            next(w for w in second["waits"] if w["key"] == "modama-rdm/devvm#35")["act"], "pending"
        )
        d3 = data()
        open_bot_pr(d3, 35, ci="none", updated=later(t, 900), head="bbb")  # a comment, same head
        third = ls.decide(CFG, session(), SINCE, d3, second, now=later(t, 1300))
        self.assertEqual(next(w for w in third["waits"] if w["key"] == "modama-rdm/devvm#35")["act"], "no CI")

    def test_order_waits_for_before_draft_on_hold_last(self):
        d = data()
        open_bot_pr(d, 35, ci="success")
        open_bot_pr(d, 34, ci="success", draft=True)
        s = ls.decide(
            CFG,
            session(
                [{"issue": "uellue-bot/devvm#46", "branch": "extra-keys", "covers": []}],
                items=[{"n": 3, "gist": "g", "asked_at": SINCE, "where": "chat"}],
                waiting={"modama-rdm/devvm#35": "sk1p"},
                on_hold={"uellue-bot/werkstatt#128": "later"},
            ),
            SINCE,
            d,
            {},
        )
        self.assertEqual(
            [w["act"] for w in s["waits"] if w["act"] != "assigned"],
            ["to open", "item", "waits for sk1p", "draft", "on hold"],
        )

    def test_to_merge_comes_first(self):
        d = data()
        open_bot_pr(d, 35, ci="success")
        s = ls.decide(
            CFG,
            session(
                [{"issue": "uellue-bot/devvm#46", "branch": "extra-keys", "covers": []}],
                items=[{"n": 3, "gist": "g", "asked_at": SINCE, "where": "chat"}],
            ),
            SINCE,
            d,
            {},
        )
        self.assertEqual(
            [w["act"] for w in s["waits"] if w["act"] != "assigned"], ["to merge", "to open", "item"]
        )

    def test_ci_change_against_previous_state(self):
        d = data()
        open_bot_pr(d, 35, ci="success")
        prev = {"items": {"modama-rdm/devvm#35": {"ci": "pending", "state": "open"}}, "since": SINCE}
        s = ls.decide(CFG, session(), SINCE, d, prev)
        row = next(c for c in s["changed"] if c["key"] == "modama-rdm/devvm#35")
        self.assertIn("CI pending->success", row["what"])


class ItemsAndAssigned(unittest.TestCase):
    def test_item_on_a_closed_issue_is_flagged(self):
        # review 7: recorded d#45 closed; URL form and owner/repo#n form
        s = ls.decide(
            CFG,
            session(
                items=[
                    {
                        "n": 1,
                        "gist": "g",
                        "asked_at": SINCE,
                        "where": "https://github.com/uellue-bot/devvm/issues/45",
                    },
                    {"n": 2, "gist": "g", "asked_at": SINCE, "where": "uellue-bot/devvm#51"},
                    {"n": 3, "gist": "g", "asked_at": SINCE, "where": "uellue-bot/devvm#9"},
                    {"n": 4, "gist": "g", "asked_at": SINCE, "where": "uellue-bot/devvm#4444"},
                    {"n": 5, "gist": "g", "asked_at": SINCE, "where": "chat"},
                ]
            ),
            SINCE,
            data(),
            {},
        )
        flags = {w["n"]: w.get("flag") for w in s["waits"] if w["act"] == "item"}
        self.assertIn("closed", flags[1])
        self.assertIn("updated 2026-12-15T17:01:02Z", flags[2])  # recorded update
        self.assertIsNone(flags[3])  # open, not updated
        self.assertIn("not among the open", flags[4])
        self.assertIsNone(flags[5])
        self.assertIn("uellue-bot/devvm#45", s["shown"])

    def test_open_issue_assigned_to_principal_without_cover_is_reported(self):
        # review 8: recorded w#94 is assigned to the principal; d#46 too, but a hand-over covers it
        s = ls.decide(
            CFG,
            session([{"issue": "uellue-bot/devvm#46", "branch": "extra-keys", "covers": []}]),
            SINCE,
            data(),
            {},
        )
        assigned = {w["key"] for w in s["waits"] if w["act"] == "assigned"}
        self.assertIn("uellue-bot/werkstatt#94", assigned)
        self.assertNotIn("uellue-bot/devvm#46", assigned)
        s2 = ls.decide(
            CFG,
            session(items=[{"n": 1, "gist": "g", "asked_at": SINCE, "where": "uellue-bot/werkstatt#94"}]),
            SINCE,
            data(),
            {},
        )
        self.assertNotIn("uellue-bot/werkstatt#94", {w["key"] for w in s2["waits"] if w["act"] == "assigned"})


class Changed(unittest.TestCase):
    def test_merged_closed_new(self):
        s = ls.decide(CFG, session(), SINCE, data(), {})
        what = {c["key"]: c["what"][0] for c in s["changed"]}
        self.assertEqual(what["modama-rdm/devvm#35"], "merged")
        self.assertEqual(what["uellue-bot/werkstatt#76"], "closed")
        self.assertEqual(what["uellue-bot/devvm#52"], "new")

    def test_fork_pr_merged_in_search_is_merged(self):
        # review 18: search gives "merged" with closedAt only (recorded w#126 changed to merged)
        d = data()
        for r in d["prs_upd"]:
            if r["number"] == 126:
                r["state"] = "merged"
        s = ls.decide(CFG, session(), SINCE, d, {})
        self.assertEqual({c["key"]: c["what"][0] for c in s["changed"]}["uellue-bot/werkstatt#126"], "merged")

    def test_later_record_wins_over_open_search(self):
        # review 18: the open search ran before d#52 closed; the updated search after it (synthetic)
        d = data()
        for r in d["issues_upd"]:
            if r["repository"]["nameWithOwner"] == "uellue-bot/devvm" and r["number"] == 52:
                r.update(state="closed", closedAt="2026-12-16T09:26:45Z", updatedAt="2026-12-16T09:26:45Z")
        s = ls.decide(CFG, session(), SINCE, d, {})
        self.assertEqual(s["items"]["uellue-bot/devvm#52"]["state"], "closed")

    def test_reported_in_an_earlier_window_is_not_repeated(self):
        first = ls.decide(CFG, session(), SINCE, data(), {})
        later_ = ls.decide(CFG, session(), "2026-12-15T16:01:00Z", data(), first)
        keys = {c["key"] for c in later_["changed"]}
        self.assertNotIn("modama-rdm/devvm#35", keys)  # reported in the first window

    def test_three_overlapping_runs_report_once(self):
        # review 5: #35 merged 16:50:58; runs at since 16:50:00, 16:51:30, 16:52:30 (windows overlap)
        r1 = ls.decide(CFG, session(), "2026-12-15T16:50:00Z", data(), {})
        r2 = ls.decide(CFG, session(), "2026-12-15T16:51:30Z", data(), r1)
        r3 = ls.decide(CFG, session(), "2026-12-15T16:52:30Z", data(), r2)
        self.assertIn("modama-rdm/devvm#35", {c["key"] for c in r1["changed"]})
        self.assertNotIn("modama-rdm/devvm#35", {c["key"] for c in r2["changed"]})
        self.assertNotIn("modama-rdm/devvm#35", {c["key"] for c in r3["changed"]})
        r4 = ls.decide(CFG, session(), "2026-12-16T09:00:00Z", data(), r3)  # pruned once out of the window
        self.assertNotIn("modama-rdm/devvm#35", r4["reported"])

    def test_same_window_repeats(self):
        first = ls.decide(CFG, session(), SINCE, data(), {})
        again = ls.decide(CFG, session(), SINCE, data(), first)
        self.assertEqual(first["changed"], again["changed"])


class Reads(unittest.TestCase):
    def test_principal_wrote_during_index_lag_gives_a_read_once(self):
        # review 6: the principal wrote at 16:59:30; the run with since 17:00:00 finds it
        # through the overlap; the next run (since 17:01:00) does not repeat it
        s = ls.decide(CFG, session(), "2026-12-15T17:00:00Z", data(), {})
        titles = {
            "uellue-bot/devvm#51": {"principal_times": ["2026-12-15T16:59:30Z"], "title": [], "author": "x"}
        }
        self.assertIn("uellue-bot/devvm#51", s["shown"])
        self.assertEqual(ls.reads_due(s, titles, s["reported"]), ["uellue-bot/devvm#51"])
        d2 = data()
        for r in d2["issues_upd"] + d2["issues_open"]:
            if r["repository"]["nameWithOwner"] == "uellue-bot/devvm" and r["number"] == 51:
                r["updatedAt"] = "2026-12-15T17:01:30Z"  # synthetic: a bot comment
        s2 = ls.decide(CFG, session(), "2026-12-15T17:01:00Z", d2, s)
        self.assertIn("uellue-bot/devvm#51", s2["shown"])
        self.assertEqual(ls.reads_due(s2, titles, s2["reported"]), [])
        titles["uellue-bot/devvm#51"]["principal_times"].append("2026-12-15T17:00:30Z")
        self.assertEqual(ls.reads_due(s2, titles, dict(s2["reported"])), ["uellue-bot/devvm#51"])


class Plumbing(unittest.TestCase):
    def test_upstreams_to_fetch_uses_cache(self):
        d = data()
        part = {"fetched_at": "2026-12-15T16:30:00Z", "prs": []}
        cache = {
            up: {"open": dict(part), "closed": dict(part)}
            for up in ("modama-rdm/devvm", "uellue/werkstatt", "uellue/skills")
        }
        # recorded: devvm #34 and #35 merged after 16:30, werkstatt #31 before
        self.assertEqual(
            ls.upstreams_to_fetch(CFG, d, cache),
            [("modama-rdm/devvm", "open"), ("modama-rdm/devvm", "closed")],
        )
        d["prs_open"].append(
            {
                "repository": {"nameWithOwner": "uellue/skills"},
                "number": 99,
                "state": "open",
                "updatedAt": "2026-12-15T10:00:00Z",
            }
        )  # synthetic
        self.assertEqual(
            ls.upstreams_to_fetch(CFG, d, cache),
            [("modama-rdm/devvm", "open"), ("modama-rdm/devvm", "closed"), ("uellue/skills", "open")],
        )
        self.assertEqual(len(ls.upstreams_to_fetch(CFG, d, {})), 6)

    def test_open_prs_without_limit_closed_without_ci(self):
        # review 11 and 16: an old open PR cannot fall out; closed ones carry no CI
        o = ls.pr_list_args("a/b", "open", 50)
        c = ls.pr_list_args("a/b", "closed", 50)
        self.assertEqual(o[o.index("--state") + 1], "open")
        self.assertEqual(o[o.index("--limit") + 1], "1000")
        self.assertIn("statusCheckRollup", o[-1])
        self.assertNotIn("statusCheckRollup", c[-1])
        self.assertEqual(c[c.index("--limit") + 1], "50")

    def test_merge_pr_lists_prefers_later_record(self):
        cache = {
            "a/b": {
                "open": {"prs": [{"number": 1, "state": "OPEN", "updatedAt": "2026-12-16T09:00:00Z"}]},
                "closed": {
                    "prs": [
                        {"number": 1, "state": "MERGED", "updatedAt": "2026-12-16T09:05:00Z"},
                        {"number": 2, "state": "CLOSED", "updatedAt": "2026-12-16T08:00:00Z"},
                    ]
                },
            }
        }
        got = ls.merge_pr_lists(cache)["a/b"]
        self.assertEqual([(p["number"], p["state"]) for p in got], [(1, "MERGED"), (2, "CLOSED")])

    def test_parse_read_keeps_title_and_principal_times_only(self):
        text = "\n".join(
            [
                "werkstatt-read: header",
                "",
                "=== DATA | title of the issue | 0 renames",
                "    opened by uellue-bot (account 1)",
                "[data] A title",
                "",
                "=== DATA | the issue's text | id I_1 | created 2026-12-15T10:00:00Z, not edited",
                "    by uellue-bot (account 1)",
                "[data] body line",
                "",
                "=== THE PRINCIPAL'S | comment 1 of 1 | id IC_1 | last edited 2026-12-15T17:00:00Z, 1 edit",
                "    by uellue (account 2)",
                "[principal] secret words",
                "",
                "Text not visible in the browser: none found.",
            ]
        )
        r = ls.parse_read(text)
        self.assertEqual(r["title"], ["[data] A title"])
        self.assertEqual(r["author"], "uellue-bot")
        self.assertEqual(r["principal_times"], ["2026-12-15T17:00:00Z"])
        self.assertIsNone(r["hidden"])
        self.assertNotIn("secret", json.dumps(r))

    def test_parse_read_carries_the_hidden_line(self):
        # review 12: werkstatt-read's own line, counts and kinds only
        line = (
            "Text not visible in the browser: 2 HTML comments, in comment 1 of 2 (2). "
            "Report them to the principal."
        )
        r = ls.parse_read(
            "=== DATA | title of the issue | 0 renames\n[data] T\n\n[data: hidden in the browser] x\n" + line
        )
        self.assertEqual(r["hidden"], line)
        st = {
            "since": SINCE,
            "window": SINCE,
            "collected_at": SINCE,
            "changed": [],
            "after_merge": [],
            "for_session": [],
            "routines": {},
            "shown": ["a/b#1"],
            "waits": [{"act": "assigned", "key": "a/b#1", "note": "n"}],
        }
        out = ls.render(st, {"a/b#1": r}, "uellue", {"gh": 0, "reads": 0, "wall": 0})
        self.assertIn("report hidden   a/b#1 werkstatt-read: " + line, out)
        self.assertNotIn("] x", out)

    def test_ci_rollup(self):
        self.assertEqual(ls.ci_rollup([]), "none")
        self.assertEqual(
            ls.ci_rollup(
                [
                    {"status": "COMPLETED", "conclusion": "SUCCESS"},
                    {"status": "IN_PROGRESS", "conclusion": ""},
                ]
            ),
            "pending",
        )
        self.assertEqual(
            ls.ci_rollup([{"status": "COMPLETED", "conclusion": "FAILURE"}, {"status": "IN_PROGRESS"}]),
            "failure",
        )
        self.assertEqual(ls.ci_rollup([{"state": "SUCCESS"}]), "success")

    def test_run_cmd_times_out(self):
        # review 13
        old = ls.GH_TIMEOUT
        ls.GH_TIMEOUT = 1
        try:
            p = ls.run_cmd(["sleep", "5"])
        finally:
            ls.GH_TIMEOUT = old
        self.assertEqual(p.returncode, 124)


# ================================================================ loop-state: main() I/O
def fake_runner(on_call=None):
    """A run_cmd that answers gh with the recorded fixtures and werkstatt-read with a title."""
    calls = []

    def run(argv):
        calls.append(argv)
        if on_call:
            on_call(len(calls), argv)
        if argv[0] == "werkstatt-read":
            out = "=== DATA | title of the issue | 0 renames\n    opened by uellue-bot (account 1)\n[data] T\n\n"
            return subprocess.CompletedProcess(argv, 0, out, "")
        a = argv[1:]
        if a[0] == "search":
            kind = "issues" if a[1] == "issues" else "prs"
            part = "open" if "--state" in a else "upd"
            name = "%s_%s" % (kind, part)
        elif a[:2] == ["pr", "list"]:
            name = "prlist_" + a[a.index("-R") + 1].replace("/", "_")
            state = a[a.index("--state") + 1]
            recs = [r for r in load(name) if (r["state"] == "OPEN") == (state == "open")]
            return subprocess.CompletedProcess(argv, 0, json.dumps(recs), "")
        elif a[0] == "api":
            return subprocess.CompletedProcess(argv, 0, "main\n", "")
        else:
            raise AssertionError(argv)
        return subprocess.CompletedProcess(argv, 0, json.dumps(load(name)), "")

    return run, calls


class Main(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        with open(os.path.join(self.d, "config.json"), "w") as f:
            json.dump(CFG, f)
        self.old = ls.run_cmd

    def tearDown(self):
        ls.run_cmd = self.old
        self.tmp.cleanup()

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ls.main(["--dir", self.d] + list(args))
        return rc, out.getvalue(), err.getvalue()

    def test_missing_session_fails_without_writing(self):
        # review 9
        ls.run_cmd, calls = fake_runner()
        rc, out, err = self.run_main("--since", SINCE)
        self.assertEqual(rc, 2)
        self.assertIn("--init-session", err)
        self.assertEqual(calls, [])
        self.assertFalse(os.path.exists(os.path.join(self.d, "state.json")))

    def test_dangling_link_fails(self):
        os.symlink(os.path.join(self.d, "gone", "session.json"), os.path.join(self.d, "session.json"))
        ls.run_cmd, calls = fake_runner()
        rc, out, err = self.run_main("--since", SINCE)
        self.assertEqual(rc, 2)
        self.assertIn("a link to the missing", err)

    def test_init_session_creates_it_through_the_link(self):
        os.mkdir(os.path.join(self.d, "st"))
        target = os.path.join(self.d, "st", "session.json")
        os.symlink(target, os.path.join(self.d, "session.json"))
        ls.run_cmd, calls = fake_runner()
        rc, out, err = self.run_main("--since", SINCE, "--init-session")
        self.assertEqual(rc, 0, err)
        self.assertTrue(os.path.islink(os.path.join(self.d, "session.json")))
        with open(target) as f:
            self.assertEqual(json.load(f)["handovers"], [])
        self.assertIn("calls: gh ", out.splitlines()[-1])

    def test_update_last_sync_keeps_a_concurrent_edit(self):
        # review 10: the session adds an item while loop-state collects
        path = os.path.join(self.d, "session.json")
        with open(path, "w") as f:
            json.dump(session(), f)

        def edit(n, argv):
            if n == 1:
                with open(path) as f:
                    s = json.load(f)
                s["items"].append({"n": 9, "gist": "added meanwhile", "asked_at": SINCE, "where": "chat"})
                with open(path, "w") as f:
                    json.dump(s, f)

        ls.run_cmd, calls = fake_runner(edit)
        rc, out, err = self.run_main("--update-last-sync")
        self.assertEqual(rc, 0, err)
        with open(path) as f:
            s = json.load(f)
        self.assertEqual([i["n"] for i in s["items"]], [9])
        self.assertNotEqual(s["last_sync"], SINCE)

    def test_second_run_fetches_less_and_repeats_nothing(self):
        path = os.path.join(self.d, "session.json")
        with open(path, "w") as f:
            json.dump(session(), f)
        ls.run_cmd, calls = fake_runner()
        rc, out1, err = self.run_main("--since", SINCE)
        n1 = len(calls)
        rc, out2, err = self.run_main("--since", "2026-12-16T09:30:00Z")
        self.assertIn("CHANGED since last sync (0)", out2)
        self.assertLess(len(calls) - n1, n1)
        with open(os.path.join(self.d, "state.json")) as f:
            st = json.load(f)
        self.assertEqual(st["inputs"]["prev"]["since"], SINCE)


# ================================================================ loop-watch
T0 = "2026-12-16T10:00:00Z"


class WatchDecisions(unittest.TestCase):
    def test_since_kept_when_a_search_failed(self):
        # review 2
        a, b = ls.parse_t(T0), ls.parse_t(later(T0, 120))
        self.assertEqual(lw.next_since(a, b, False), a)
        self.assertEqual(lw.next_since(a, b, True), b)

    def test_restart_policy(self):
        # review 14: also after exit 0; a few times with backoff; not for a PR no longer watched
        self.assertEqual(lw.restart_delay(0, 0, True, False), 1)
        self.assertEqual(lw.restart_delay(1, 3, True, False), 8)
        self.assertIsNone(lw.restart_delay(1, lw.MAX_RESTARTS, True, False))
        self.assertIsNone(lw.restart_delay(0, 0, False, False))
        self.assertEqual(lw.restart_delay(1, lw.MAX_RESTARTS, True, True), 0)

    def test_interval(self):
        self.assertEqual(lw.interval_from("45\n", {}, []), 45)
        self.assertEqual(lw.interval_from("5", {}, []), 30)
        self.assertEqual(lw.interval_from("auto", {}, []), 600)
        self.assertEqual(lw.interval_from(None, {"a/b#1": "u"}, []), 120)
        self.assertEqual(lw.interval_from(None, {}, [{"issue": "a/b#1"}]), 120)

    def test_ci_none_is_final_after_grace(self):
        # review 16: no endless 30 s polls for a PR without checks
        self.assertTrue(lw.ci_pending("none", T0, later(T0, 60)))
        self.assertFalse(lw.ci_pending("none", T0, later(T0, 600)))
        self.assertTrue(lw.ci_pending("pending", T0, later(T0, 6000)))
        self.assertFalse(lw.ci_pending("success", T0, T0))

    def test_refused_check_suite_not_asked_again_for_a_day(self):
        self.assertTrue(lw.refused_recently({lw.CHECK: T0}, lw.CHECK, later(T0, 3600)))
        self.assertFalse(lw.refused_recently({lw.CHECK: T0}, lw.CHECK, later(T0, 86400)))
        self.assertFalse(lw.refused_recently({}, lw.CHECK, T0))

    def test_touched(self):
        text = "a/b#1 %s\na/b#1 %s\nc/d#2 %s\nbad line\nx 2026\n" % (T0, later(T0, 10), later(T0, -7200))
        self.assertEqual(lw.read_touched(text, later(T0, 60)), {"a/b#1": later(T0, 10)})

    def test_urgency(self):
        cfg = {"principal": "uellue"}
        ups = ["modama-rdm/devvm"]
        win = later(T0, -60)

        def rec(key, kind="issue", author="uellue-bot", upd=T0, created="2026-12-01T00:00:00Z"):
            return {
                "key": key,
                "repo": key.rsplit("#", 1)[0],
                "kind": kind,
                "author": author,
                "updatedAt": upd,
                "createdAt": created,
            }

        self.assertFalse(lw.changed_is_urgent(rec("uellue-bot/devvm#5"), cfg, ups, set(), {}, win))
        self.assertTrue(
            lw.changed_is_urgent(rec("uellue-bot/devvm#5", author="uellue"), cfg, ups, set(), {}, win)
        )
        self.assertTrue(
            lw.changed_is_urgent(rec("uellue-bot/devvm#5"), cfg, ups, {"uellue-bot/devvm#5"}, {}, win)
        )
        self.assertTrue(
            lw.changed_is_urgent(rec("modama-rdm/devvm#40", kind="pr", created=T0), cfg, ups, set(), {}, win)
        )
        touched = {"uellue-bot/devvm#5": later(T0, -100)}
        self.assertFalse(
            lw.changed_is_urgent(rec("uellue-bot/devvm#5"), cfg, ups, {"uellue-bot/devvm#5"}, touched, win)
        )
        touched = {"uellue-bot/devvm#5": later(T0, -121)}
        self.assertTrue(
            lw.changed_is_urgent(rec("uellue-bot/devvm#5"), cfg, ups, {"uellue-bot/devvm#5"}, touched, win)
        )
        self.assertTrue(lw.line_is_urgent("EVENT a/b#1 state.changed -"))
        self.assertTrue(lw.line_is_urgent("CI a/b#1 failure"))
        self.assertFalse(lw.line_is_urgent("CI a/b#1 pending"))

    def test_session_keys(self):
        s = {
            "handovers": [{"issue": "a/b#1", "covers": ["c/d#2"]}],
            "waiting": {"e/f#3": "x"},
            "on_hold": {"g/h#4": "y"},
            "items": [{"where": "https://github.com/i/j/issues/5"}, {"where": "chat"}],
        }
        self.assertEqual(lw.session_keys(s), {"a/b#1", "c/d#2", "e/f#3", "g/h#4", "i/j#5"})

    def test_batcher(self):
        b = lw.Batcher()
        self.assertEqual(b.add("CHANGED x", False, T0), [])
        self.assertEqual(b.add("CHANGED y", False, later(T0, 5)), [])
        self.assertEqual(b.due(later(T0, 599), 600), [])
        self.assertEqual(b.due(later(T0, 600), 600), ["CHANGED x", "CHANGED y"])
        b.add("CHANGED z", False, T0)
        self.assertEqual(b.add("EVENT a", True, T0), ["CHANGED z", "EVENT a"])
        self.assertEqual(b.held, [])

    def test_reap_orphans(self):
        # review 15: listeners left by a watcher killed with SIGKILL
        killed = []
        keep = lw.reap_orphans(
            {"101": 1, "102": 1, "103": 2, "104": 1},
            alive=lambda p: p == 2,
            is_listener=lambda p: p != 104,
            kill_pid=killed.append,
        )
        self.assertEqual(sorted(killed), [101, 102])
        self.assertEqual(keep, {"103": 2})

    def test_malformed_listen_is_an_error(self):
        # review 23
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as cm:
            lw.main(["--dir", HERE, "--listen", "no-equals-sign"])
        self.assertEqual(cm.exception.code, 2)


class WatchRuns(unittest.TestCase):
    """Watch with gh replaced: persistence of since, seen and held lines across runs."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        with open(os.path.join(self.d, "session.json"), "w") as f:
            json.dump({"handovers": [{"issue": "uellue-bot/devvm#46", "covers": []}]}, f)
        # The clock stands a minute after T0: the window and the pruning of seen items are
        # measured from now, and the tests' records are at T0 (they failed after 11:00 UTC)
        self.real_now = lw.now
        lw.now = lambda: ls.parse_t(later(T0, 60))

    def tearDown(self):
        lw.now = self.real_now
        self.tmp.cleanup()

    def watch(self, answers, since=None, commented=None):
        """answers(args) for the plain searches; commented(args) for those with --commenter
        (default: the principal commented on nothing)."""
        wstate = lw.load_json(os.path.join(self.d, "watch-state.json"), {})
        since = since or ls.parse_t(wstate.get("since") or T0)
        w = lw.Watch(self.d, CFG, since, [], wstate)
        w.gh = lambda args: (commented or (lambda a: []))(args) if "--commenter" in args else answers(args)
        return w

    def test_an_item_the_principal_commented_on_is_urgent_even_after_a_touch(self):
        # findings.md 11:04: the principal's comment on an issue the bot opened, right after the
        # session's own comment there, must not wait for the batch
        with open(os.path.join(self.d, "touched"), "w") as f:
            f.write("uellue-bot/devvm#40 %s\n" % later(T0, 20))
        w = self.watch(
            lambda a: [self.rec(40, later(T0, 30))] if a[1] == "issues" else [],
            commented=lambda a: [self.rec(40, later(T0, 30))] if a[1] == "issues" else [],
        )
        self.assertEqual(self.poll(w), ["CHANGED uellue-bot/devvm#40 issue uellue-bot %s" % later(T0, 30)])

    def test_without_a_comment_the_touched_echo_is_still_held(self):
        with open(os.path.join(self.d, "touched"), "w") as f:
            f.write("uellue-bot/devvm#40 %s\n" % later(T0, 20))
        w = self.watch(lambda a: [self.rec(40, later(T0, 30))] if a[1] == "issues" else [])
        self.assertEqual(self.poll(w), [])

    def poll(self, w):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            w.poll()
        return out.getvalue().splitlines()

    @staticmethod
    def rec(n, upd, author="uellue-bot"):
        return {
            "repository": {"nameWithOwner": "uellue-bot/devvm"},
            "number": n,
            "author": {"login": author},
            "updatedAt": upd,
            "createdAt": "2026-12-01T00:00:00Z",
            "state": "open",
        }

    def test_failed_search_keeps_since_and_nothing_is_lost(self):
        w = self.watch(lambda a: None)
        self.poll(w)
        self.assertEqual(lw.fmt_t(w.since), T0)
        w2 = self.watch(lambda a: [self.rec(46, later(T0, 30))] if a[1] == "issues" else [])
        self.assertEqual(self.poll(w2), ["CHANGED uellue-bot/devvm#46 issue uellue-bot %s" % later(T0, 30)])
        self.assertNotEqual(lw.fmt_t(w2.since), T0)

    def test_next_run_starts_where_the_last_stopped_and_skips_seen(self):
        # review 3: since and seen are kept in the directory
        w = self.watch(lambda a: [self.rec(46, later(T0, 30))] if a[1] == "issues" else [])
        self.poll(w)
        w2 = self.watch(lambda a: [self.rec(46, later(T0, 30))] if a[1] == "issues" else [])
        self.assertEqual(lw.fmt_t(w2.since), lw.fmt_t(w.since))
        self.assertEqual(self.poll(w2), [])

    def test_held_lines_survive_a_restart_and_print_at_exit(self):
        w = self.watch(lambda a: [self.rec(7, later(T0, 30))] if a[1] == "issues" else [])
        self.assertEqual(self.poll(w), [])  # not urgent: held
        w2 = self.watch(lambda a: [])  # the next run: held from the file
        self.assertEqual(
            [h[0] for h in w2.batcher.held],
            ["CHANGED uellue-bot/devvm#7 issue uellue-bot %s" % later(T0, 30)],
        )
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            w2.flush_held()
        self.assertEqual(
            out.getvalue().splitlines(), ["CHANGED uellue-bot/devvm#7 issue uellue-bot %s" % later(T0, 30)]
        )
        self.assertEqual(self.watch(lambda a: []).batcher.held, [])

    def test_urgent_line_brings_held_ones_in_one_burst(self):
        w = self.watch(
            lambda a: [self.rec(7, later(T0, 30)), self.rec(46, later(T0, 40))] if a[1] == "issues" else []
        )
        self.assertEqual(
            self.poll(w),
            [
                "CHANGED uellue-bot/devvm#7 issue uellue-bot %s" % later(T0, 30),
                "CHANGED uellue-bot/devvm#46 issue uellue-bot %s" % later(T0, 40),
            ],
        )

    def test_touched_echo_is_held(self):
        with open(os.path.join(self.d, "touched"), "w") as f:
            f.write("uellue-bot/devvm#46 %s\n" % lw.fmt_t(lw.now()))
        upd = lw.fmt_t(lw.now())
        w = self.watch(lambda a: [self.rec(46, upd)] if a[1] == "issues" else [])
        self.assertEqual(self.poll(w), [])
        self.assertEqual(len(w.batcher.held), 1)

    def test_known_refusal_starts_with_state_events_only(self):
        lw.write_json(
            os.path.join(self.d, "watch-state.json"), {"since": T0, "refused": {lw.CHECK: lw.fmt_t(lw.now())}}
        )
        self.assertEqual(self.watch(lambda a: []).events, [lw.STATE])

    def test_concurrent_subscription_records_keep_a_valid_file(self):
        # review 17
        w = self.watch(lambda a: [{"id": "s%d" % i, "resourceUrl": "u"} for i in range(50)])
        w.listeners = {"a/b#1": (None, "u", lw.now(), [])}
        with contextlib.redirect_stderr(io.StringIO()):
            ts = [threading.Thread(target=w.record_subscriptions) for _ in range(8)]
            for t in ts:
                t.start()
            for t in ts:
                t.join()
        self.assertEqual(len(lw.load_json(os.path.join(self.d, "subscriptions.json"), {})), 50)


if __name__ == "__main__":
    unittest.main()
