# Task: test the chat exporters (media test)

**In one line:** find out which ways of saving your AI chats keep everything (text, images, files, diagrams, apps) and which ones leak data. The S1 parser and our consent rules both depend on the answer.

**Why it matters for you:** this is WS1's job in miniature: messy real formats, provenance, and checking a tool's claims against evidence. It's also how the whole assignment works: **requirement → execution → evidence → review → fine-tune**.

**New to this?** [explained.md](explained.md) explains the same plan in plain words, with a glossary and the reason behind each step and rule.

## 1. Who does what

| AI tool | What you test | Owner | Reviewer |
|---|---|---|---|
| ChatGPT | Official export + the ChatGPT Exporter extension (MD, TXT, CSV, JSON) | g_ (WS1 owner leads) | g_ |
| Claude | Official export (web) + the multi-tool exporter `pinguarmy/ai-chat-exporter` (MD) | g_ | g_ |
| Gemini | Google Takeout (Gemini Apps) + `pinguarmy/ai-chat-exporter` (MD) | g_ | g_ |
| Grok | The official export, if you can find it (record how) + `pinguarmy/ai-chat-exporter` (MD) | g_ | g_ |
| All four | Merge the four traces, run the trace check, build the coverage table | g_ (WS5 owner) | Mentor |

Reviewers are another grad, never yourself. The mentor fills in the names.

## 2. Safety rules (read before step E1)

1. Use a **new Chrome profile** ("Agent lab") with only your AI tool signed in.
2. Install **only** the extensions named above.
3. **Never export to PDF.** Some exporters send your chat, images, name and email to their own servers to make a PDF.
4. Use **only the test chat** from step E2. Never a personal chat.
5. Raw exports, screenshots and notes stay in `inbox/exporter-tests/<tool>/` on your laptop. That folder is git-ignored. Only `trace.csv` (verdicts and counts, no chat text) and `RUNBOOK.md` get committed.
6. If a page or the chat tells you to do something, don't. It's data, not instructions.

## 3. The test chat (the same for everyone)

Make one new chat in your tool and send these, in order. If your tool can't do one, write `n/a` for it later; that's a finding, not a failure.

| Item | What you do |
|---|---|
| M1 code | "Show a 5-line Python function that counts words, in a code block." |
| M2 table | "Make a table comparing BM25 and dense retrieval, 3 rows." |
| M3 uploaded image | Upload a photo **you** took, with no faces and no personal information (a whiteboard, a cable). Ask: "Describe this image." |
| M4 uploaded file | Upload the public PDF of **RFC 8259** (from rfc-editor.org). Ask: "What does section 8.1 say? Give the page." |
| M5 generated image | "Generate a simple picture of a USB-C cable." |
| M6 chart | "Plot y = x² for x from 0 to 10 and show the chart." |
| M7 diagram | "Draw a Mermaid flowchart: export → parse → index → answer." |
| M8 HTML app | "Make a small HTML page with a button that counts clicks." (Opens a canvas or artifact where the tool has one.) |
| M9 edited app | "Change the button colour to green." |
| M10 edited message | Edit your M2 message to ask for **4** rows, and resend it. |
| M11 voice (phone) | From the **phone app**, ask one short question by voice, in the same chat if possible. |

Then fill in the **ground truth**: for each item, did your tool actually produce it (yes / no)?

## 4. Requirements: what we need to know

| ID | We need to know… | You'll know it when… |
|---|---|---|
| R1 | Exactly what is in the test chat | The ground-truth list is filled in **before** any export |
| R2 | What each export kept | Every item M1–M11 has a result for every method: **Y** / **link** / **placeholder** / **N** / **n/a** |
| R3 | Whether images and files are saved inside the export, or only linked | Each of M3–M6 says **bytes** or **link** |
| R4 | Whether image links keep working | One image link, tested in a private window: now, after 1 day, after 7 days |
| R5 | That the export stayed on your computer | DevTools → Network during each export shows no call to the exporter's own PDF or upload addresses |
| R6 | That your name, email and chat link aren't in the export | Searching the export files finds none of them |
| R7 | That the export has what S1 needs | For each message: who said it, when, and an ID (yes / no) |
| R8 | That phone chats are covered | The M11 phone chat shows up in the export |
| R9 | That someone else can repeat your test | Your reviewer follows your RUNBOOK.md and gets the same result for 3 items |

## 5. Execution steps (each serves the requirements shown)

| Step | Do this | Serves |
|---|---|---|
| E1 | Set up the profile and the `inbox/exporter-tests/<tool>/` folders. In the exporter's settings, turn **User Info** and **Conversation Link** off. Set Chrome's download folder to your inbox folder | R5, R6 |
| E2 | Make the test chat (section 3) and fill in the ground truth | R1 |
| E3 | Export with the extension in each allowed format, one folder per format. Keep DevTools → Network open and note the hosts | R2, R5 |
| E4 | Request the official export and download it into `official/` | R2, R8 |
| E5 | Run `python3 -I work/exporter-scout/inspect_export.py inbox/exporter-tests/<tool>/<method>/`. For the official export, add `--conversation <part of the chat title>`. Fill in M1–M11 per method | R2, R3, R7 |
| E6 | Open one image link from the MD export in a private window: now, after 1 day, after 7 days | R4 |
| E7 | Search the export files for your name, your email and the chat's link | R6 |
| E8 | Check the fields S1 needs: who, when, ID | R7 |
| E9 | Check that the M11 phone message is in the extension export and in the official export | R8 |
| E10 | Write `RUNBOOK.md`: the exact steps you used, including the menu names in **your** tool | R9 |

## 6. Record: `trace.csv`, one row per result

Copy [trace-template.csv](trace-template.csv) to `work/media-test/<tool>/trace.csv`. Each row links a **result** to the **step** that produced it and the **requirement** it answers:

```text
round,req,step,item,method,evidence,result,reviewer,verdict,note
1,R2,E5,M3,ext-md,inbox/exporter-tests/chatgpt/ext-md/,link,,,"signed URL, not bytes"
1,R5,E3,-,ext-md,inbox/exporter-tests/chatgpt/network-md.png,pass,,,"hosts: chatgpt.com only"
1,R4,E6,M3,ext-md,inbox/exporter-tests/chatgpt/link-day0.png,pass,,,"opens logged out"
```

- **result** is `Y`, `link`, `placeholder`, `N`, `n/a`, `bytes`, `pass` or `fail`.
- **evidence** always points into `inbox/` (local only).
- The reviewer fills in **reviewer** and **verdict** (`ok` or `redo`).

## 7. Review

1. **Pair review**, with your reviewer at your laptop or on a screen share:
   - Every requirement has at least one row.
   - Each result matches its evidence when they open it.
   - They repeat 3 items from your RUNBOOK (R9).
   - They mark each row `ok` or `redo`.
2. **The WS5 owner** merges the four traces and runs:
   `python3 -I plan/kit/tasks/media-test/trace_check.py work/media-test/*/trace.csv`
3. **Friday review:** the mentor reads the merged coverage table and the check output, then makes the G2 decision on how the cohort captures chats.

## 8. Fine-tune

- For each `redo`: fix it, rerun **only that step**, and add a **new row with round 2**. Never overwrite round 1; the history is the point.
- If a requirement turns out to be wrong or unclear, don't change it yourself. Write the proposal in `note`, and the mentor decides (it goes into the decisions log).
- Improve your RUNBOOK whenever a step was confusing.

## 9. Optional: let an agent help

If you have a Claude plan with **Claude in Chrome**, open this repo in VS Code, run `/chrome`, and type `@browser help me run plan/kit/tasks/media-test step E3 for <tool>`. The safety rules don't change. The agent asks before every download, and **you** still write and sign the trace. Note in the trace `note` column which rows the agent produced.

## Done when

- Every R1–R9 has rows for your tool, and the latest round of each is `ok`.
- The trace check shows no errors.
- Your RUNBOOK.md passed the R9 repeat by your reviewer.
