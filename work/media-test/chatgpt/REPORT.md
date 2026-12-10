# Media Test Report — ChatGPT (`chatgpt`)

## Executive Summary
All four **ChatGPT Exporter** formats (`ext-csv`, `ext-md`, `ext-txt`, `ext-json`) were collected and inspected locally inside `inbox/exporter-tests/chatgpt/`:
- **What worked:** `User Info` was successfully suppressed across all four formats (`Anonymous` user, `0` email matches). `ext-md` preserved Markdown code-block fences (` ```python `) and Markdown table pipe syntax (`|`).
- **What failed:**
  - **R5 (`fail` on `ext-md`, Round 2):** DevTools → Network (`dataset/chatgpt/network-md-devtools.jpg`) caught the extension (`content.js:2`) sending a `0.7 kB` `fetch` request to `/track` (`200 OK`, `258 ms`) during export, flagged for reviewer inspection.
  - **R6 (`fail` across all 4 formats):** `Conversation Link` remained ON in ChatGPT Exporter, leaking the chat URL (`https://chatgpt.com/c/<id>`) in CSV (`# Link:`), MD (`**Link:**`), TXT (`Link:`), and JSON (`metadata.link`).
  - **R7 (`fail` across all 4 formats):** Speaker (`role`/`Prompt`/`Response` + model) and Timestamp (`time`) are present in all 4 formats, but **Message ID is missing in every format** (even JSON messages only contain `role`, `model`, `say`, `time`).
  - **R2/R3 (`N` on M5):** In the `22:23` CSV, the `M5` image-generation prompt had an **empty response cell** (no image bytes, URL, or placeholder). After `M10` branched the chat, `M2` and `M5` were absent from the `22:46` MD/TXT/JSON exports.
  - **Formatting loss:** `ext-txt`, `ext-csv`, and even `ext-json` (`say` field) stripped Markdown code-block fences/language tags (`M1`) and flattened table pipes (`M10`). Only `ext-md` preserved both.
- **Safety note:** An accidental PDF export (`ChatGPT-Python Word Counter-20261129-2245.pdf`) was generated during testing; it was moved into `inbox/exporter-tests/chatgpt/` (git-ignored) and excluded from committed outputs.
- **What is pending:** `official` ZIP export (`E4`, requested `2026-12-01` and awaiting OpenAI email), `M3`/`M4`/`M6`–`M9`/`M11` test items, `E6` Day 0/1/7 link persistence (`R4`), and `R9` pair review.

---

## Export Comparison
| Method | M1 (Code) | M2 (Orig Table) | M5 (Gen Image) | M10 (Edited Table) | M3, M4, M6–M9, M11 |
|---|---|---|---|---|---|
| **ext-csv** | `Y` (no fence/lang) | `Y` (in 22:23 CSV, flattened) | `N` (empty response) | `Y` (flattened; history lost) | `n/a` (not sent) |
| **ext-md** | `Y` (`` ```python ``) | `N` (branched out) | `N` (branched out) | `Y` (MD table `\|` kept) | `n/a` (not sent) |
| **ext-txt** | `Y` (no fence/lang) | `N` (branched out) | `N` (branched out) | `Y` (flattened) | `n/a` (not sent) |
| **ext-json** | `Y` (no fence/lang) | `N` (branched out) | `N` (branched out) | `Y` (flattened in `say`) | `n/a` (not sent) |
| **official** | Requested `2026-12-01` (awaiting OpenAI email ZIP) | Pending | Pending | Pending | Pending |

---

## Media Preservation (`R3`)
- In `ext-csv` (`22:23`), `M5` preserved **neither bytes nor an image link** (response cell was empty).
- `M3`, `M4`, and `M6` were not sent; `official` export has not yet been collected.

---

## Privacy and Network Assessment (`R5`, `R6`)
- **Identity & Link Search (`E7` — `inbox/exporter-tests/chatgpt/e7-privacy-check.txt`):**
  - `Anonymous` user: `True` across all 6 exported files (`ext-csv` x3, `ext-md` x1, `ext-txt` x1, `ext-json` x1).
  - Email matches: `0` across all 6 files.
  - Chat URL matches (`https://chatgpt.com/c/...`): `1` in each CSV/TXT/JSON file and `2` in the MD file (Markdown `[url](url)`). **Result: `R6 = fail`.**
- **Network Hosts (`E3` / `R5` — `inbox/exporter-tests/chatgpt/network-md.jpg`):**
  - Captured during `ext-md` export (`3` requests, `965 B` transferred):
    1. `arial-yellow.png` (`200`, `png`, `content.js:2`, disk cache) — extension UI asset.
    2. `rgstr?k=client-...` (`202`, `fetch`, `0.3 kB`) — ChatGPT Statsig telemetry.
    3. **`track`** (`200`, `fetch`, **`content.js:2`**, `0.7 kB`, `258 ms`) — **outbound tracking/analytics request initiated by the ChatGPT Exporter extension** (exact destination hostname not shown in screenshot because the `Domain` column was hidden; flagged for human/reviewer review).
  - **Result:** `R5 = fail` (Round 2) pending reviewer inspection of the `/track` payload/host.

---

## Metadata Assessment (`R7`)
Verified in `inbox/exporter-tests/chatgpt/e8-metadata-check.txt`:

| Format | Speaker | Timestamp | Message ID |
|---|---|---|---|
| **ext-csv** | Yes (`Prompt` / `Response` + model) | Yes | **No** |
| **ext-md** | Yes (`## Prompt:` / `## Response:` + model) | Yes | **No** |
| **ext-txt** | Yes (`## Prompt:` / `## Response:` + model) | Yes | **No** |
| **ext-json** | Yes (`role` + `model`) | Yes (`time`) | **No** (keys: `role`, `model`, `say`, `time`) |

**Result:** `R7 = fail` across all 4 extension formats because S1 requires a `Message ID` per C1 record.

---

## Mobile Coverage (`R8`)
- `M11` (mobile voice) and `official` export (`E4`) have not yet been collected (`n/a` / pending).

---

## Limitations
1. `work/exporter-scout/inspect_export.py`, `INTERFACES.v0.md`, and `consent-note.md` were not included in the workspace; local `python -I` scripts were used for inspection.
2. ChatGPT usage limits prevented sending `M3`, `M4`, and `M6`–`M9`, and `M11` was not sent.
3. Official export (`E4`, requested `2026-12-01`, awaiting OpenAI email), Day 0/1/7 link persistence (`E6`), and pair review (`R9`) remain pending. Network capture (`E3`) was completed for `ext-md` only.

---

## Recommendations (Evidence for Mentor's G2 Decision)
1. **Extension JSON is not sufficient for S1:** Even `ext-json` strips Markdown code fences/tables in `say` and **omits `Message ID`** (`R7 fail`), while dropping prior branches on message edits (`M10`).
2. **Use `ext-md` only for human-readable preservation** (it was the only format preserving `` ```python `` fences and Markdown tables), and enforce unchecking `Conversation Link` before export (`R6 fail` across all 4 formats).
3. **Complete the Official Export (`E4`)** to verify whether ChatGPT's `conversations.json` provides `Message ID`s, full edit/branch trees, and media references required by S1.
