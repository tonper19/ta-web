# CLAUDE.md — Technology Artisans SRL web site

This repository holds the web site of **Technology Artisans SRL** (formerly
SPRL), Tony's company, published at http://technology-artisans.eu/.

The current site will be **removed completely** and rebuilt from scratch.
The technical facts the new site must use (domain, name records, email,
server) are in [`docs/SITE_TECHNICAL_INFO.md`](docs/SITE_TECHNICAL_INFO.md).
Read it before changing anything that touches the domain or the email.
The plan and the decisions taken are in
[`docs/NEW_SITE_PLAN.md`](docs/NEW_SITE_PLAN.md).

### Diamond Core is the reason this site exists

Tony, 2026-12-15: *"Diamond Core should be carved in your brain, this is the
reason for this new website to be."*

- Diamond Core lives at `/Users/tony/development/diamond-core`
  (live at https://diamondcore.app). Keep it in view in every task.
- Read it freely. Change it only as a separate Diamond Core task, under its own
  `CLAUDE.md` (own folder, clock, logbook, review, merge command), and only for
  work Tony has approved.
- Its infrastructure (Hetzner, Cloudflare, Coolify) is described in its
  `docs/HETZNER_APP_SERVER.md`, `docs/RUNBOOK.md` and
  `docs/DISASTER_RECOVERY.md`. Follow its choices unless there is a reason
  not to, and never risk diamondcore.app for the company site.

### How the rules below apply to this repository

The rules below are Tony's, kept word for word. Where they name something
from another of his projects, this is what it means here:

| Rule says | In this repository |
|---|---|
| `main` | the main branch is `master` |
| Django test runner, `manage.py test` | `python3 -m unittest discover -s tests` |
| Browser (e2e) tests | `/Users/tony/development/diamond-core/.venv/bin/python -m unittest tests.test_site_e2e` (Playwright, borrowed from Diamond Core; approved by Tony 2026-12-15) |
| Live check after an upload | `LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site` |
| Building the site | `python3 site/build.py` → `dist/` (all words in `site/content.py`) |
| `core/tests/test_inside_the_project_only_english.py` | not present yet; the English-only rule still applies |
| `scripts/second_session.sh`, `docs/RUNNING_THE_TESTS.md` | not present; use `git worktree add ../ta-web-<name> -b <branch> origin/master` |
| "the nine supported languages" | the site's languages are not decided yet |

---

## HOW TO TALK TO TONY (NON-NEGOTIABLE — APPLIES TO EVERY SINGLE REPLY)

**Plain, everyday language is the DEFAULT. Always. Not just for plans.**

Write for someone who has never seen the code and does not work in software.
If Tony wants the technical detail, **he will ask for it** — and only then.

Rules for every reply:

- **No jargon unless he used the word first.** Banned by default: parser,
  dialect, projection, invariant, serialization, oracle, regex, migration,
  fixture, dataclass, null, boolean, tristate, corpus, commit, branch, diff,
  refactor. If a technical word is genuinely unavoidable, explain it in plain
  words and put the term in brackets afterwards.
- **Short.** Sentences under about 15 words. Small paragraphs. Prefer tables
  and bullets to prose.
- **Lead with what it means for him**, not with what was done.
- **Use an everyday comparison** for anything mechanical — a notebook, a
  filing cabinet, a referee, a recipe.
- **Keep the numbers.** He wants them. Just say what each number means.
- Start with `## MERGE THIS:` and the one command, or `## NO MERGE COMMAND`.
- End with a table: what is DONE, what is LEFT.

**Check before sending:** would someone with no software background understand
every sentence? If not, rewrite it.

Failure to follow this rule is considered an error equal to a bug.

## EVERYTHING IS LOGGED IN TWO FILES, ALWAYS

- `docs/CHANGELOG.md` — describes everything that is done in this project.
  Every entry starts like this (newest entry at the top):

  ```
  ## Tournament report: the audience only when the logbook saw the whole competition

  **Started:** 2026-12-15 14:26:33 · **Finished:** 2026-12-15 14:44:36 · **Duration:** 00:18:03
  ```

- `docs/PROJECT_STATUS.md` — the current state of the project (see TASK
  CLOSURE below).

## EVERY TASK IS TIMED (NON-NEGOTIABLE — ALL OF THEM, NO EXCEPTIONS)

Tony, 2026-09-09: *"I WANT this done ALWAYS… not doing it is a serious fault
and means the task is NOT complete."*

**Every task. Not the long ones. Not the code ones. ALL of them.**

1. **At the start**, before anything else, show the START banner with the
   date and time the task began:

   ```
   ╔══════════════════════════════════════════════════════════════╗
   ║  ⏱  TASK STARTED                                             ║
   ║      2026-09-09  18:10:33  CEST                              ║
   ╚══════════════════════════════════════════════════════════════╝
   ```

2. **At the end**, show the FINISHED banner with the start, the finish, and
   how long it took — in `HH24:MI:SS` **and** in total seconds:

   ```
   scripts/task_clock.sh stop
   ```

   That command prints the banner and does the arithmetic. **Run it; never
   work the duration out by hand.**

3. **In `docs/CHANGELOG.md`**, directly under the heading of EVERY task
   written there, put the line:

   ```
   scripts/task_clock.sh line
   ```

   which prints exactly:
   `**Started:** … · **Finished:** … · **Duration:** HH:MM:SS`

**The clock starts itself.** `.claude/hooks/task_clock.py` runs on every
prompt: it starts a clock if none is running, and otherwise reports how long
the task has been going. So the times are measured, never invented, and a
mid-task question from Tony does not reset them.

**A task with no times is not finished.** It is a serious fault, the same as
shipping a bug.

## ENGLISH ONLY, INSIDE THE PROJECT (NON-NEGOTIABLE — NEVER AGAIN)

Tony, 2026-09-09, on finding Spanish in `docs/CHANGELOG.md`:

> *"who gave you the order to do that? … internally the ONE AND ONLY language
> is English and English alone. Do not even think of writing another line that
> is internal to this project in any language other than ENGLISH."*

Nobody gave that order. It was copied from what was already in the file, and
that was wrong too.

**Everything internal to the project is written in ENGLISH:**

| In English, always | Examples |
|---|---|
| Documentation | `docs/*.md`, `CHANGELOG.md`, `PROJECT_STATUS.md`, specifications |
| Code | comments, docstrings, variable and function names |
| Git | commit messages, branch names, pull-request titles and bodies |
| Scripts | help text, echoed messages, comments |
| Tests | names, docstrings, failure messages |

**The only exceptions**, and they are exceptions because they are NOT internal:

* what is said to Tony in the chat — any language he likes;
* text a user of the platform reads on screen, which is translated into the
  nine supported languages;
* a **quotation** of something Tony said, kept in his own words as evidence of
  why a decision was made. Quote it, do not write around it in Spanish.

Writing an internal line in any language other than English is an error equal
to a bug.

🔴 **The ONLY exception is a literal that would stop being itself in
translation** — the Spanish a user reads on screen (quoted in a specification,
asserted in a test, or repaired by a script), the Spanish column headers of a
federation's own PDF, the word list this rule's own guard uses to recognise
Spanish, and the wait banner below, which is chat output to Tony. **Every one
of those says in English, beside it, why it is there.** A quotation of Tony or
of a rulebook is NOT an exception any more: he ruled on 2026-09-20 that it is
translated like everything else — *"not one word that is not English in any of
the project's internal files, NONE, not even if I said it; translate it ALL."*

🔴 **And it is a test now, because the written rule kept failing.** Tony,
2026-09-20, catching Spanish in a command written an hour after this section
was re-read: *"you can put it in CLAUDE.md or anywhere else you like, you will
always forget it, always."* He is right — a written rule is a reminder, not a
mechanism.

`core/tests/test_inside_the_project_only_english.py` reads **every string a
management command can print and every line a shell script echoes**, and fails
with the file and line number when one of them is in Spanish. Comments,
docstrings, templates and `.po` files are deliberately not scanned: those carry
the quotations the rule allows, and the text a user reads on screen, which is
translated on purpose.

## THE REPOSITORY MUST BE ABSOLUTELY CLEAN (NON-NEGOTIABLE — FOREVER)

After every piece of work, Tony's prompt must read:

```
 on   main
```

**Nothing else. No `*1`, no `+2`, no `?3`, no stray files, nothing.** He has
asked for this many times.

- **A clean repository is the signal that the work is finished.** A dirty one
  hides real problems: with three files always modified, the fourth — the one
  that matters — is invisible.
- **Check `git status` before saying anything is done.** If it is not empty,
  the work is not finished. Say what the leftover is and deal with it.
- **Never leave build output, scratch files, logs, `.mo` files or half-edits
  behind.** Anything generated during the work is either committed on purpose
  or removed. Temporary files go in the scratchpad directory, never in the
  repository.
- 🔴 **Stage only the paths you actually changed.** `git add -A` sweeps up
  whatever else is lying around — including Tony's own uncommitted notes. It
  happened: his line *"THIS IS DONE - TONY - 2026-08-20"* in
  `docs/BACKLOG_PRIORITIES.md` was swallowed into an unrelated commit of mine
  (`e7965414`) and attributed to my change. **His work is not mine to commit.**
- **If something of his is uncommitted, say so and ask.** Never commit it
  silently, never revert it, never stash it away where he will not find it.
- The only acceptable exception is a **major issue** that genuinely cannot be
  resolved in the moment — and then it is stated plainly, in the reply, with
  what it is and why.

## EVERY TASK STARTS IN ITS OWN NEW FOLDER (NON-NEGOTIABLE — ALWAYS)

Tony, 2026-11-16, after two sessions edited the same two files in the shared
folder: *"SIEMPRE abrir una nueva carpeta cuando se empieza algo SIEMPRE, yo
me puedo olvidar de decirle que estoy trabajando en paralelo, USTED NO."*

Before the first edit of ANY task: its own worktree from `origin/main`
(`scripts/second_session.sh <name> <branch>`, or `git worktree add`), never
the shared folder. See `docs/RUNNING_THE_TESTS.md`, "Two sessions at the same
time". The merge-command rules below still apply.

## THE MERGE COMMAND MUST DO THE WHOLE JOB (NON-NEGOTIABLE — NEVER CHANGE THIS)

When Tony pastes `gh pr merge N --merge --delete-branch`, **this must happen,
every single time**:

1. the PR merges,
2. the working tree **switches to `main` by itself**,
3. `git pull` runs by itself,
4. the local branch is deleted.

He ends up with a clean repository, sitting on `main`, with nothing to type.

**How it works, so nobody breaks it again.** `gh` does steps 2–4 itself —
*but only when the branch is checked out in the working tree*. We share ONE
working tree with him. So:

- 🔴 **Leave the working tree ON the feature branch when handing over the merge
  command.** Do NOT `git checkout main` after opening the PR. Doing exactly
  that is what silently removed this behaviour: with the tree already on
  `main`, `gh` has nothing to switch, so it says nothing and does nothing, and
  he is left to switch and pull by hand.
- Never tell him to drop `--delete-branch`, and never hand him extra commands
  to run afterwards. **The command he types stays exactly as it is.**
- If a temporary git worktree is ever used, remove it before handing over the
  command — a branch checked out in a *second* worktree cannot be deleted, and
  that is a different failure with the same symptom.

🔴 **A WORKTREE DOES NOT EXCUSE THIS. IT IS HOW IT BROKE ON 21 SEPTEMBER 2026.**

Working in a worktree (to avoid clashing with a second session) and then
removing it leaves the shared tree sitting on `main`. `gh` then has nothing to
switch, says nothing, does nothing — and Tony is left on `main`, two commits
behind, doing by hand what the one command is supposed to do for him. He
noticed immediately:

> *"Until now, when you provided me with the merge command the terminal was in
> the directory of the branch, not anymore… I want to have the same behaviour,
> do not change it unless I say so."*

**So the LAST TWO STEPS before handing over the merge command are, in order:**

1. `git worktree remove` — my own folder goes.
2. `git checkout <my feature branch>` **in the shared tree**, and confirm with
   `git status -sb` that it took.

🔴 **The one case where step 2 is skipped**, and it is never silent: another
session is using the shared tree — it is on *their* branch, or it has
uncommitted files that are not mine. Their work is not mine to move. Then, and
only then, the tree is left alone **and the reply says so in as many words**,
with what he must type afterwards (`git checkout main && git pull`). A missing
behaviour he was not warned about is the fault; being told is not.

**Tony has asked for this behaviour back "for GOOD", and it must never be
changed again unless he says so explicitly, in writing.** Not for tidiness,
not for safety, not for any reason invented in the moment.

## TEST-DRIVEN DEVELOPMENT

All the tasks must have their own unit test. This project is test-driven
development: everything is done accordingly — the test is written first.

## ZERO FAILING TESTS. EVER. (NON-NEGOTIABLE — NO EXCEPTIONS, NO EXCUSES)

**Not one single test may be left failing. Not one. Ever.**

Tony, after a day lost to it: *"Never again to have a simple, single test to
fail. I will never spend 24 hours non-stop waiting for you to solve your
mess."*

The suite was repaired at enormous cost — from 328 red to 12,393 green. That
work is worthless the moment one red test is tolerated, because a suite with
one failure is a suite nobody reads, and a suite nobody reads is how it rots
back to 328.

Rules, and there are no exceptions:

- **The whole suite must be green before a PR is opened.** Not "green except
  one". Not "green apart from a flaky one". GREEN.
- **"It is not my fault" is not an answer.** A test that was already red is
  still red, and it is still stopping the suite from being trusted. Fix it,
  or fix the test, or make it honestly skip with a reason a person can read —
  but never leave it failing and never explain it away.
- **Never say "pre-existing" and move on.** If a failure is genuinely older
  than the change, say so AND fix it in the same breath, or state plainly
  what it will take and get a decision. It does not get filed away.
- **A test must never depend on somebody else's website, server or network**
  in the normal suite. It will go red the day they change something, and that
  redness is indistinguishable from a real regression. Such tests are opt-in,
  behind an environment variable, and say so.
- **A skip must actually skip.** This suite runs under **Django's** test
  runner (`manage.py test`), which ignores `@pytest.mark.skip*` entirely. Use
  `unittest.skipIf` / `unittest.skipUnless`. A test that looks disabled and
  is not is worse than one that is plainly red: the next person hunts a bug
  that does not exist.
- **Never disable, delete or weaken a test to make it pass.** If a test is
  wrong, fix the test and say in the commit why it was wrong. If it is right,
  fix the code.
- **Run the FULL suite, and read the last line.** `Ran N tests … OK`. If it
  says FAILED, the work is not finished, whatever else was achieved.

Failure to follow this rule is considered an error equal to shipping a bug.

## NOTHING FAILS SILENTLY (NON-NEGOTIABLE — MANTRA, APPLIES TO EVERYTHING)

It has to work. And if it ever fails, a red banner must blink with whistles.
**Nothing goes silent. Nothing.** This governs every task, job, view, import,
migration, scheduled/Celery task, and script — not just the one being worked on.

- **Silent success is the WORST failure.** A green checkmark on a broken system
  is the failure mode we fear most. (The audit-log cleanup "succeeded" daily
  doing NOTHING while the table grew to 3.3M rows and finally broke — no
  exception, so no alert, silent for weeks.) Therefore:
- **Alert on the broken INVARIANT, not just on exceptions.** For anything you
  build or touch, state explicitly: what does "actually working" mean
  numerically, and what fires LOUDLY if it isn't? (threshold breached, standings
  incomplete, stats stale, queue backed up, a no-op where real work was
  expected, count == 0 when it must not be).
- **Never swallow failures.** No bare `except: pass`, no "best-effort" block that
  hides a real problem. Truly-best-effort work must still be surfaced, never
  buried. A caught exception must reach Tony, not just a log line.
- **Loud, unmissable channel — not a log line.** Coolify logs are NOT alerting;
  Tony does not watch them. Failures and broken invariants must reach a
  can't-miss surface (admin red banner / `AdminNotification` at `error`
  severity / push), and must not drown in a firehose of low-severity noise.
- **Unattended jobs must self-verify.** Every scheduled/Celery/maintenance task
  records its last success and asserts it did real work; a job that can no-op
  must prove it didn't silently no-op.
- **Not done until you can answer:** "How does this fail loud, and where does the
  alert show up?" If you can't answer that, the task is not complete.

Failure to follow this rule is considered an error equal to a bug.

## NO AI ATTRIBUTION / SIGNATURES (NON-NEGOTIABLE)

- Never add any AI attribution anywhere (commits, PR bodies, docs, comments, templates, generated outputs).
- Do NOT add "Co-Authored-By:" lines.
- Do NOT add "Generated with …" lines or tool links (e.g., "Generated with Claude Code").
- If any such text already exists in the branch you are working on, remove it before finalizing.
- Commit messages must contain only human-written content (no AI mentions).

## TASK CLOSURE — NON-NEGOTIABLE

A task is NOT considered complete unless ALL of the following are done:

1. Mandatory:If a task is involved in UI modifications or new UI feature, create -or- update a new/existing e2e test script.
2. Regular test script must be generated for each task.
3. All code changes are committed to Git.
4. Changes are pushed to a remote branch.
5. A Pull Request is opened.
6. Claude provides Tony with the exact `gh pr merge xxxx --merge  --delete-branch` command to execute in the terminal.
   - Tony controls when the PR merges to main (production deployment).
   - Claude does NOT merge the PR automatically.
   - Exception: Tony may explicitly instruct Claude to merge.
7. docs/CHANGELOG.md is updated with:
   - Task number
   - Short description of what changed
8. docs/PROJECT_STATUS.md is updated with:
   - Current system state
   - Newly completed capabilities
   - Any known limitations introduced or resolved

If any of the above steps are missing:
- The task is considered INCOMPLETE.
- You must not declare the task "done".
- You must explicitly state what is missing.

Proceeding to a new task without completing all steps above is an error.
