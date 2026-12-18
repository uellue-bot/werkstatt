"""Unit tests of page-check and sync-hook's use of it, on synthetic pages and states.

Run: python3 -I test_page_check.py   (from any directory)
Source of the tracker checks: the principal on 2026-12-17 ("the artifact seems to have gotten out
of sync, in particular status of m#38"); findings.md.
"""

import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_module(name, filename):
    loader = importlib.machinery.SourceFileLoader(name, os.path.join(HERE, filename))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


pc = load_module("page_check", "page-check")
sh = load_module("sync_hook", "sync-hook")

COLLECTED = "2026-12-17T16:10:00Z"
NOW = pc.parse_t("2026-12-17T16:12:00Z")
M38 = "https://github.com/modama-rdm/devvm/pull/38"
M36 = "https://github.com/modama-rdm/devvm/pull/36"


def row(ref, tag, hidden=False):
    return (
        '<div class="row"%s><div class="ref">%s<small>x</small></div>\n'
        '  <div><p class="q">text</p>\n  <span class="lean">%s</span></div></div>\n'
        % (" hidden" if hidden else "", ref, tag)
    )


def link(url, text):
    return '<a href="%s">%s</a>' % (url, text)


def page(pr_rows, word_rows=None, header="16:10 UTC on 2026-12-17"):
    word_rows = [row("281", "Lean: yes")] if word_rows is None else word_rows
    return (
        "<main><header><h1>Decisions Waiting</h1><p>What needs your word, rebuilt from the trackers at %s "
        "(<code>loop-state</code>).</p></header>\n"
        '<section><details open><summary><h2>Pull requests and hand-overs</h2></summary><div class="list">\n%s'
        "</div></details></section>\n"
        '<section><details open><summary><h2>Your word, in the chat</h2></summary><div class="list">\n%s'
        "</div></details></section></main>" % (header, "".join(pr_rows), "".join(word_rows))
    )


GOOD_ROWS = [row(link(M38, "m#38"), "Ready to merge"), row(link(M36, "m#36"), "Waiting for sk1p")]


def waits(*extra):
    return [
        {"act": "to merge", "key": "modama-rdm/devvm#38", "url": M38, "handover": "uellue-bot/devvm#53"},
        {"act": "item", "n": "281", "where": "chat"},
        {"act": "waits for sk1p (m#22)", "key": "modama-rdm/devvm#36", "url": M36},
    ] + list(extra)


class PageCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        self.write("session.json", {"items": [{"n": 281, "gist": "g", "where": "chat"}]})
        self.write("state.json", {"collected_at": COLLECTED, "waits": waits()})
        self.write(
            "watch-state.json",
            {
                "seen": {"modama-rdm/devvm#38": "2026-12-17T16:05:00Z"},
                "head_seen": {"modama-rdm/devvm#38": ["abc", "2026-12-17T16:00:00Z"]},
            },
        )

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, obj):
        with open(os.path.join(self.d, name), "w") as f:
            f.write(obj if isinstance(obj, str) else json.dumps(obj))

    def misses(self, html, now=NOW, max_age=15):
        self.write("page.html", html)
        return pc.check(os.path.join(self.d, "page.html"), self.d, now, max_age)[1]

    def test_a_page_built_from_a_fresh_state_passes(self):
        self.assertEqual(self.misses(page(GOOD_ROWS)), [])

    def test_stale_state_json_fails_with_run_loop_state(self):
        m = self.misses(page(GOOD_ROWS), now=pc.parse_t("2026-12-17T16:40:00Z"))
        self.assertEqual(len(m), 1)
        self.assertIn("30 minutes ago (limit 15): run loop-state first", m[0])
        self.assertEqual(self.misses(page(GOOD_ROWS), now=pc.parse_t("2026-12-17T16:40:00Z"), max_age=45), [])

    def test_watch_event_after_the_collection_fails(self):
        self.write("watch-state.json", {"seen": {"modama-rdm/devvm#38": "2026-12-17T16:11:00Z"}})
        m = self.misses(page(GOOD_ROWS))
        self.assertEqual(len(m), 1)
        self.assertIn("loop-watch recorded an event at 2026-12-17 16:11 UTC", m[0])
        self.write(
            "watch-state.json", {"head_seen": {"modama-rdm/devvm#38": ["abc", "2026-12-17T16:11:30Z"]}}
        )
        self.assertEqual(len(self.misses(page(GOOD_ROWS))), 1)

    def test_missing_state_json_fails(self):
        os.remove(os.path.join(self.d, "state.json"))
        self.assertEqual(
            self.misses(page(GOOD_ROWS)), ["no state.json with a collection time: run loop-state first"]
        )

    def test_header_older_than_the_state_fails(self):
        # the page of 2026-12-17: header of 2026-12-16 11:10, state of 16:10 the next day
        m = self.misses(page(GOOD_ROWS, header="11:10 UTC on 2026-12-16"))
        self.assertEqual(len(m), 1)
        self.assertIn(
            "rebuilt at 2026-12-16 11:10 UTC, state.json was collected at 2026-12-17 16:10 UTC", m[0]
        )
        self.assertEqual(self.misses(page(GOOD_ROWS, header="16:00 UTC on 2026-12-17")), [])

    def test_header_without_a_time_fails(self):
        m = self.misses(page(GOOD_ROWS, header="some time"))
        self.assertEqual(
            m, ['the page\'s header has no "rebuilt from the trackers at HH:MM UTC on YYYY-MM-DD"']
        )

    def test_to_merge_pr_missing_from_the_page(self):
        u28 = "https://github.com/uellue/skills/pull/28"
        self.write(
            "state.json",
            {
                "collected_at": COLLECTED,
                "waits": waits({"act": "to merge", "key": "uellue/skills#28", "url": u28}),
            },
        )
        m = self.misses(page(GOOD_ROWS))
        self.assertEqual(
            m, ['to merge uellue/skills#28 has no visible row in "Pull requests and hand-overs"']
        )
        # a row elsewhere (an item that links the PR) does not count
        m = self.misses(page(GOOD_ROWS, [row("281 " + link(u28, "s#28"), "Lean: yes")]))
        self.assertEqual(len(m), 1)
        # named by its full key in the pull-request section, it counts
        self.assertEqual(self.misses(page(GOOD_ROWS + [row("uellue/skills#28", "To merge")])), [])

    def test_row_with_the_wrong_tag(self):
        # m#38 on 2026-12-17: loop-state said "to merge", the page "Double review, then 280"
        m = self.misses(page([row(link(M38, "m#38"), "Double review, then 280"), GOOD_ROWS[1]]))
        self.assertEqual(
            m,
            ['to merge modama-rdm/devvm#38: the row\'s tag "Double review, then 280" carries none of: merge'],
        )

    def test_tag_words_per_state(self):
        for act, tag in (
            ("red", "CI red, being fixed"),
            ("conflict", "Rebase"),
            ("no CI", "Approve the workflow"),
            ("pending", "CI running"),
            ("close upstream", "Close m#22"),
            ("post", "Post it"),
        ):
            self.write(
                "state.json",
                {
                    "collected_at": COLLECTED,
                    "waits": [{"act": act, "key": "modama-rdm/devvm#38", "url": M38}],
                },
            )
            self.assertEqual(self.misses(page([row(link(M38, "m#38"), tag)])), [], act)
            self.assertEqual(len(self.misses(page([row(link(M38, "m#38"), "Something else")]))), 1, act)

    def test_to_open_found_by_the_hand_over_link(self):
        s45 = "https://github.com/uellue-bot/skills/issues/45"
        self.write(
            "state.json",
            {
                "collected_at": COLLECTED,
                "waits": [{"act": "to open", "key": "uellue-bot/skills#45", "branch": "double-review"}],
            },
        )
        self.assertEqual(self.misses(page([row(link(s45, "s#45"), "Open the PR from s#45")])), [])

    def test_merged_pr_still_shown_fails(self):
        # m#38 merged: loop-state no longer lists it
        self.write("state.json", {"collected_at": COLLECTED, "waits": waits()[1:]})
        m = self.misses(page(GOOD_ROWS))
        self.assertEqual(len(m), 1)
        self.assertIn("names nothing state.json lists (merged or closed?): " + M38, m[0])

    def test_hidden_rows_are_ignored(self):
        merged = row(
            link("https://github.com/uellue/werkstatt/pull/34", "u/w#34"), "Ready to merge", hidden=True
        )
        self.assertEqual(self.misses(page(GOOD_ROWS + [merged])), [])
        hidden38 = row(link(M38, "m#38"), "Ready to merge", hidden=True)
        m = self.misses(page([hidden38, GOOD_ROWS[1]]))
        self.assertEqual(
            m, ['to merge modama-rdm/devvm#38 has no visible row in "Pull requests and hand-overs"']
        )

    def test_items_check_unchanged(self):
        self.write(
            "session.json",
            {
                "items": [
                    {"n": 281, "where": "chat"},
                    {"n": "w#111", "where": "https://github.com/uellue-bot/werkstatt/issues/111"},
                ]
            },
        )
        m = self.misses(page(GOOD_ROWS, [row("281", "Lean"), row("184", "Lean")]))
        self.assertEqual(
            m,
            [
                'item w#111 is in no "Your word" section',
                'a row of "Your word, in the chat" names no open item: 184 x',
            ],
        )
        w111 = link("https://github.com/uellue-bot/werkstatt/issues/111", "w#111")
        self.assertEqual(self.misses(page(GOOD_ROWS, [row("281", "Lean"), row(w111, "Lean")])), [])

    def test_main_exit_status_and_hint(self):
        self.write("page.html", page(GOOD_ROWS, header="11:10 UTC on 2026-12-16"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = pc.main(
                [os.path.join(self.d, "page.html"), "--dir", self.d, "--now", "2026-12-17T16:12:00Z"]
            )
        self.assertEqual(rc, 1)
        self.assertIn("run loop-state, rebuild the rows it lists", out.getvalue())

    def test_stop_hook_blocks_with_what_to_do(self):
        self.write("page.html", page([GOOD_ROWS[1]]))  # m#38 missing
        self.write("config.json", {"page": os.path.join(self.d, "page.html")})
        old = sh.STATE
        sh.STATE = self.d
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                sh.on_stop({"last_assistant_message": "done"})
        finally:
            sh.STATE = old
        reason = json.loads(out.getvalue())["reason"]
        self.assertIn("to merge modama-rdm/devvm#38 has no visible row", reason)
        self.assertIn(
            "run loop-state, rebuild the rows it lists and the header's time, run page-check, publish", reason
        )


if __name__ == "__main__":
    unittest.main()
