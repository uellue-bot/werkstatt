# Frame

Derived by an agent (the session, Claude Opus 5.5) on 2026-12-23 from commit 8fb97b9 of branch `readme-why` (upstream/main f63fbce plus the owner's notes); valid for that commit; not a source. A proposal: the person has not confirmed it (they are away; see the hand-over).

- **The text:** `README.md` at the root of `uellue/werkstatt`, shown on the repository's GitHub page. Public (the repository is public). 5,098 words today.
- **Who arrives there:** a colleague the owner sends the link to (with devvm's link), and anyone who finds the repository.
- **What a README there does as a text, and the current one does too:**
  - what Werkstatt is and whether it concerns the reader (today: two paragraphs, then a block of terms);
  - what is not done yet and what it does not protect (today: "Not done yet", "Security", "Limits");
  - what one needs (prerequisites);
  - installing (devvm and Werkstatt, from the branch `stable`);
  - first steps: `werkstatt init`, `werkstatt create`, logging in, `werkstatt-claude` (today: "Enrolling an agent machine", "In the machine");
  - updating (today: "Updating the workstation", candidates, `werkstatt-upgrade`);
  - further commands (`add`, `tokens`, the board, the Disponent);
  - where the rest is (`docs/`, `GLOSSARY.md`);
  - for developers: the check, the hooks, CI;
  - licence: not in the README today (`LICENSE` at the root); contact and help: not in the README today.
- **Length:** none taken from the old text. The first screen is short (about 300 words at most). The README holds what a reader needs to decide and to get started. Reference moves to documents of their own:
  - the full description of every question of `init` and `create`, and `werkstatt tokens` in detail: `docs/setup.md` already holds most of it;
  - updating, candidates and `werkstatt-upgrade` in detail: a new `docs/updating.md`, moved from the README's "Updating the workstation";
  - the developers' check in detail: a new `docs/developing.md`, moved from "For developers";
  - "Limits": kept in the README in short (a reader decides on it), each line linked to `docs/security.md`, which already holds the full list.
  Which of these moves is settled in the outline (step 9).
- **Carried over:** the current text's facts go to the inventory to be verified; its opening, order and account of the product are not carried over.
