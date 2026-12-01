# Media Test Runbook — ChatGPT (`chatgpt`)

## 1. Objective
Verify what content (`M1`–`M11`), media (`bytes` vs `link`), metadata (`speaker`, `timestamp`, `message ID`), and privacy leakage (`User Info`, `Conversation Link`, external network hosts) occur when exporting a ChatGPT conversation via the **ChatGPT Exporter** Chrome extension (`MD`, `TXT`, `CSV`, `JSON`) and ChatGPT's **official account export**.

## 2. Environment Requirements
- **Browser:** Google Chrome (separate profile)
- **OS:** Windows (`Python 3.10.0` for local checks; `python -I ...`)
- **Platform:** ChatGPT (`https://chatgpt.com`)
- **Approved Extension:** **ChatGPT Exporter** (`ilmdofdhpnhffldihboadndccenlnfll`, Chrome Web Store)

## 3. Chrome Profile Creation (`E1`)
1. Open Google Chrome, click the profile icon (top-right) → **Add**, and create a profile named **`Agent lab`**.
2. Sign in **only** to `https://chatgpt.com` inside this profile.
3. Open Chrome **⋮** → **Settings** → **Downloads** → **Change** and set Location to:
   `inbox/exporter-tests/chatgpt`

## 4. Extension Installation & Configuration (`E1`)
1. Install **ChatGPT Exporter** from the Chrome Web Store.
2. Click the **ChatGPT Exporter** toolbar icon to open **Export Settings**:
   - **Conversation Link:** **UNCHECK** (must be OFF).
   - **User Info → Name:** **UNCHECK** (must be OFF).
   - **User Info → Email:** **UNCHECK** (must be OFF).
   - **Message Timestamps:** **CHECK** (keep ON for R7 metadata).
3. Save a screenshot of **Export Settings** to `inbox/exporter-tests/chatgpt/e1-settings.png`.
4. **Never** export to PDF.

## 5. Test Conversation Creation & Ground Truth (`E2`)
Open **one new chat** in ChatGPT and send `M1`–`M11` in order (mark `n/a` with reason if your plan hits a usage limit):
1. **M1:** `Show a 5-line Python function that counts words, in a code block.`
2. **M2:** `Make a table comparing BM25 and dense retrieval, 3 rows.`
3. **M3:** Upload a harmless photo you took (no faces, no PII) + `Describe this image.`
4. **M4:** Download public RFC 8259 PDF from `https://www.rfc-editor.org/rfc/rfc8259`, upload it + `What does section 8.1 say? Give the page.`
5. **M5:** `Generate a simple picture of a USB-C cable.`
6. **M6:** `Plot y = x² for x from 0 to 10 and show the chart.`
7. **M7:** `Draw a Mermaid flowchart: export → parse → index → answer.`
8. **M8:** `Make a small HTML page with a button that counts clicks.`
9. **M9:** `Change the button colour to green.`
10. **M10:** Edit the **M2** user message to ask for `4 rows` and resend.
11. **M11:** Send one short voice question in the same chat using the ChatGPT mobile app.

Record the **Ground Truth** (`yes`/`no` + notes) in `inbox/exporter-tests/chatgpt/ground-truth.md` **before** exporting.

## 6. Browser Extension Export & Network Check (`E3`)
1. Open Chrome DevTools (`F12`) → **Network** tab → click **Clear**.
2. Export the test chat in each permitted format (`MD`, `TXT`, `CSV`, `JSON` — never PDF) into:
   - `inbox/exporter-tests/chatgpt/ext-md/`
   - `inbox/exporter-tests/chatgpt/ext-txt/`
   - `inbox/exporter-tests/chatgpt/ext-csv/`
   - `inbox/exporter-tests/chatgpt/ext-json/`
3. Record all request hosts and save DevTools screenshots in `inbox/exporter-tests/chatgpt/`.

## 7. Official Export (`E4`)
1. In ChatGPT: **Settings → Data Controls → Export Data**.
2. Download the emailed ZIP into `inbox/exporter-tests/chatgpt/official/`.
3. Record request timestamp, arrival timestamp, and ZIP contents.

## 8. Inspection, Link, Privacy, Metadata & Voice Checks (`E5`–`E9`)
- **E5 Inspection:** Run `python -I` inspection scripts (or `inspect_export.py` if present) on each export folder.
- **E6 Link Persistence:** Open one image URL from `ext-md` in a Chrome Incognito window at **Day 0**, **Day 1**, and **Day 7**; save screenshots.
- **E7 Privacy Check:** Search all exported files locally with `python -I` for your name, email, and `https://chatgpt.com/c/`. Save output to `inbox/exporter-tests/chatgpt/e7-privacy-check.txt`.
- **E8 Metadata Check:** Verify `speaker`, `timestamp`, and `message ID` on every message. Save output to `inbox/exporter-tests/chatgpt/e8-metadata-check.txt`.
- **E9 Mobile Voice:** Verify whether `M11` (audio/transcript/metadata) appears in extension and official exports.

## 9. Validation (`trace_check.py`)
Run:
```powershell
python -I trace_check.py work/media-test/chatgpt/trace.csv
```

## 10. Known Limitations & Troubleshooting
- `python3` alias on Windows may fail with a Store permission error; use `python -I ...` (`Python 3.10.0`).
- **ChatGPT Exporter** enables `Conversation Link` and `User Info` by default — verify both are unchecked before exporting, or `# Link: https://chatgpt.com/c/...` will be written to row 6 of the CSV.
- Editing **M2** (`M10`) creates a new conversation branch in ChatGPT; the extension CSV only exports the active branch, losing the original M2 and any messages after M2 on the prior branch (such as M5).
