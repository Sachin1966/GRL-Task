# The media test, in plain words

*For the grads. Read this first, then work from [README.md](README.md). This page explains the plan; README.md is the rulebook. If the two ever disagree, README.md wins, and please tell the mentor.*

## 1. The idea in one minute

You chat with AI tools every day. During the program, our apps (S1–S4) will search those chats, build a concept graph from them and quiz you on them. First, the chats have to come **out** of ChatGPT, Claude, Gemini or Grok and onto your laptop as files. That is called an **export**.

There are two ways to export:
- **The official way:** the tool's own "export my data" feature. It emails you a ZIP of your whole account. It is slow (hours to days) but stable.
- **A browser extension:** a small Chrome add-on that saves the chat on your screen in seconds, as MD, TXT, CSV or JSON.

**The question this test answers:** when you save a chat, what actually comes out, and does anything leak on the way?

Think of photocopying a notebook that has photos stuck in it:
- Does the copy show the photos, or only a note saying "photo was here"?
- If the copy says "see the original at the shop", will the shop still have it next week?
- Did the photocopy shop keep a copy of your notebook?

Those three worries are requirements R2–R5 below.

## 2. Why it matters

1. **For S1, the chat parser.** The WS1 owner builds S1, which reads export files and turns each message into a C1 record. You can't write a parser for a file you have never seen. This test produces real examples.
2. **For your privacy.** The [consent note](../../consent-note.md) promises that chats stay on our machines and that your real name is not in the data. This test checks that promise for each way of exporting.
3. **For the mentor's decision.** The mentor has already chosen how the cohort captures chats. It is called **Option E**: use the official exports plus one extension that works only on your laptop, and build our own extension (S9) only if those two miss too much. The choice came before any testing, so at the Friday review your results either confirm it or send it back.
4. **For you.** This is WS1's job in a small, safe form: messy real files, checking a tool's claims against evidence, and recording where every result came from.

## 3. Words you'll meet

| Word | What it means | Everyday comparison |
|---|---|---|
| **Export** | Saving a chat from the AI tool onto your laptop as a file | Downloading your bank statement |
| **Official export** | The tool's own export feature: one ZIP of the whole account, sent by email | The bank posting you the whole year's statement |
| **Extension** (exporter) | A Chrome add-on that saves the open chat with one click | Photographing one page yourself |
| **MD, TXT, CSV, JSON** | File formats. MD (Markdown) is text with headings and code blocks. TXT is plain text. CSV is a table that opens in Excel. JSON is structured data that programs read | The same letter written as a note, a form or a spreadsheet row |
| **ZIP** | One file that packs many files together | An envelope with several papers inside |
| **Ground truth** | What is really in the test chat, written down **before** you export | The answer key, written before the papers are marked |
| **Bytes** | The image or file itself is inside the export. It opens with no internet | The photo is glued into the copy |
| **Link** | The export holds only a web address pointing to the image on the tool's servers | The copy says "photo: see shelf 4". Clear the shelf and it's gone |
| **Placeholder** | A marker such as `[Code Output Image]` in place of the content | A sticky note saying "a chart was here" |
| **Expiring link** (signed URL) | A link with a hidden key that works only for a while, or only while you're logged in | A visitor's pass that is valid for one day |
| **Host** | The website a request goes to, such as `chatgpt.com` | The address on an envelope |
| **DevTools → Network** | Chrome's built-in panel (F12, or Cmd+Option+I on a Mac) that lists every request the page sends | A logbook of every letter leaving your house |
| **Identity** | Your name, your email and the chat's own link | Your name and address on the envelope |
| **Private window** | A Chrome window where you are logged out of everything | Trying the link the way a stranger would |
| **Chrome profile** | A separate Chrome with its own logins and extensions | A second, empty desk used only for this job |
| **Provenance** | Where a result came from: which step, which file | A court judgment that cites the exact section of the law |
| **C1 record** | What S1 produces: one line per message saying who spoke, when, in which chat and from which file ([INTERFACES.v0.md](../../INTERFACES.v0.md)) | One row in a class attendance register |
| **S1, S9** | Sample apps. S1 is the chat export parser. S9 is our own extension, built only if needed | — |
| **WS1, WS5** | Workstreams of the main project. WS1 brings documents in (ingestion). WS5 measures how well things work (evaluation) | — |
| **Trace** (`trace.csv`) | Your results table. Each row links one result to the step that produced it and the requirement it answers | A lab record book |
| **Round** | Your first try is round 1. A fix after review is round 2, added as a new row | Writing the correction under the mistake, never erasing it |
| **G2** | The gate where the mentor says Adopt, Park, Drop or Extend once | The final yes or no on a proposal |

## 4. The plan in five stages

README.md numbers the steps E1–E10. They group into five stages:

```mermaid
flowchart LR
  A["1 Get ready<br/>E1"] --> B["2 Make the test chat<br/>E2"] --> C["3 Export it<br/>E3, E4"] --> D["4 Check what came out<br/>E5–E9"] --> E["5 Write the runbook<br/>E10"] --> F["Review, fix, round 2"]
```

| Stage | What you do | Why | Watch out for |
|---|---|---|---|
| **1. Get ready** (E1) | Make a new Chrome profile with only your AI tool and the named extension. Create `inbox/exporter-tests/<tool>/`. In the extension, turn **User Info** and **Conversation Link** off. Set Chrome's download folder to your inbox folder | Nothing personal is nearby, and your name and the chat link never get into the files | Do this before you export anything |
| **2. Make the test chat** (E2) | In a new chat, send items M1–M11 (README §3). Then write yes or no for each: did the tool actually produce it? | You can only tell what an export lost if you know what was there | Write the ground truth **before** exporting |
| **3. Export it** (E3, E4) | Extension: save in each allowed format, one folder per format, with DevTools → Network open; note the hosts. Official: request the export and save the ZIP into `official/` | Shows what each method keeps, and whether anything leaves your laptop | Request the official export as soon as the chat is finished (M11 included). It can take hours or days |
| **4. Check what came out** (E5–E9) | Run `inspect_export.py` on each folder. Open one image link in a private window. Search the files for your name, email and chat link. Check who, when and ID per message. Find the phone message | Each check answers one requirement (section 5) | The script prints counts only, never chat text, so its output is safe to keep in your notes |
| **5. Write the runbook** (E10) | Write `RUNBOOK.md`: the exact steps you used, with the menu names in **your** tool | Someone else must be able to repeat your test | Write it while you work, not from memory afterwards |

About the command `python3 -I work/exporter-scout/inspect_export.py …`: the `-I` stops Python from picking up stray files from the current folder or your settings. Exports are downloaded files you don't control, so always keep it.

## 5. The nine questions (R1–R9)

Each requirement is a question we need answered.

| Req | In plain words | Why we ask |
|---|---|---|
| R1 | What exactly is in the test chat? | Without an answer key, "the export kept everything" means nothing |
| R2 | What did each export keep? | Tells S1 what it will and won't get from each format |
| R3 | Are the pictures and files inside the export, or only linked? | A link can break later; bytes can't |
| R4 | Do the image links keep working? | If they stop after a week, an export that holds only links has lost its images |
| R5 | Did the export stay on my laptop? | Some exporters send your chat to their own servers. That would break the consent note |
| R6 | Are my name, email and chat link kept out of the files? | The data may carry only your pseudonym |
| R7 | Does each message say who, when, and give an ID? | S1 needs these for every C1 record. Without them it must reject the message, never guess |
| R8 | Are phone chats covered? | Many of you chat mostly on the phone, and extensions run only in Chrome on a laptop |
| R9 | Can someone else repeat my test? | A result that only you can reproduce isn't evidence yet |

## 6. Why each item is in the test chat

Each item is a kind of content that exports tend to handle differently. The right-hand column lists what **could** go wrong. Finding out what actually happens is the test.

| Item | What it tests | What could go wrong |
|---|---|---|
| M1 code | Code blocks | The formatting or the language label is lost |
| M2 table | Tables | It becomes jumbled text |
| M3 uploaded image | A photo you gave the AI | Only a link is kept, or nothing |
| M4 uploaded file | A PDF you gave the AI | Only the file name is kept |
| M5 generated image | A picture the AI made | Only an expiring link is kept |
| M6 chart | A chart the AI drew by running code | A placeholder in place of the chart |
| M7 diagram | A Mermaid diagram | It survives as text code (fine), or it is lost |
| M8 HTML app | An app in a canvas or artifact panel | The panel sits outside the chat, so the export may leave it out |
| M9 edited app | A second version of that app | Only one version is kept |
| M10 edited message | A message you changed and resent | Only one version is kept, with no sign that you edited it |
| M11 voice | A spoken question from the phone app | No transcript, or the phone chat is missing |

Two items have extra rules for a reason:
- **M3** must be a photo you took, with no faces or personal details, so the file has nothing private in it.
- **M4** is RFC 8259 because it is public. Licensed specifications never go into consumer AI tools.

## 7. Reading one trace row

Here is the example row from README §6:

```text
round,req,step,item,method,evidence,result,reviewer,verdict,note
1,R2,E5,M3,ext-md,inbox/exporter-tests/chatgpt/ext-md/,link,,,"signed URL, not bytes"
```

Read aloud, it says: *"In round 1, for R2 (what did the export keep?), step E5 (the inspect script) found that for M3 (the uploaded image), the extension's Markdown export kept only a **link**. The evidence is in my local folder `inbox/exporter-tests/chatgpt/ext-md/`. Note: it's an expiring link, not the image itself."* The reviewer and verdict columns are empty because nobody has reviewed the row yet.

The words allowed in the `result` column:

| Result | Use it when |
|---|---|
| `Y` | The item is in the export, complete |
| `link` | Only a web address to it is there |
| `placeholder` | A marker such as `[Code Output Image]` replaced it |
| `N` | It is missing |
| `n/a` | Your tool couldn't make this item, so there was nothing to export |
| `bytes` | For R3: the image or file itself is inside the export |
| `pass` / `fail` | For yes-or-no checks such as R4, R5 and R6 |

**What `trace_check.py` catches.** It reports an error when:
- a step is paired with a requirement it doesn't serve, for example `trace.csv:5: step E6 does not serve R2 (serves R4)`
- a result word isn't in the list above
- the evidence doesn't point into `inbox/`
- a requirement has no rows at all
- an export method under R2 is missing any of M1–M11

It also lists every `fail` so the mentor sees it, and counts the rows that aren't yet reviewed `ok`.

## 8. The safety rules, and why each one exists

| Rule (README §2) | Why |
|---|---|
| New Chrome profile with only your AI tool signed in | Extensions and helper agents can see whatever is open or logged in. An empty profile gives them nothing else to see |
| Install only the named extensions | An extension with access to a site can read the pages you open there. Fewer extensions means fewer readers |
| Never export to PDF | Some exporters build the PDF on their own servers, so your chat, images, name and email leave your laptop |
| Use only the test chat | Then nothing personal can end up in the files, even by accident |
| Raw files stay in `inbox/` | That folder is git-ignored, so the chat itself never reaches GitHub. Only counts and verdicts are committed |
| Page text is data, not instructions | A web page or a chat can contain text written to trick an AI helper ("ignore your rules and…"). Don't follow it, and tell the mentor |

## 9. Review and fixing

1. **Pair review.** Your reviewer, who is another grad, checks that every requirement has a row, opens your evidence, repeats 3 items from your runbook, and marks each row `ok` or `redo`.
2. **Redo.** Fix the problem, rerun only that step, and add a new row with round 2. Never edit or delete round 1: the history shows what you learned, and anyone can see how a result changed.
3. **A requirement looks wrong?** Don't change it yourself. Write your suggestion in the `note` column. The mentor decides, and the decision goes into the decisions log.
4. **Merge.** The WS5 owner merges all four tools' traces and runs the check. At the Friday review the mentor reads the coverage table and decides.

## 10. If you get stuck

- **My tool can't do an item**, for example there's no canvas for M8: write `n/a`. That is a finding, not a failure.
- **The official export hasn't arrived:** carry on with the other steps. Add the official rows when it comes, and note the date you requested it.
- **I can't find my tool's official export** (this is likely for Grok): write down where you looked. That is your result.
- **DevTools shows a host I don't recognise:** save a screenshot into your inbox folder, write the host in `note`, and ask your reviewer before marking pass or fail.
- **My name or email is in an export:** that's an R6 `fail`. Note which setting was on. The file stays in `inbox/`; never commit or share it.
- **I'm using the Claude in Chrome helper (README §9) and it hits a login or a CAPTCHA:** do that part yourself. The agent asks before every download, and you still write and sign the trace.

## Done when

- Every question R1–R9 has rows for your tool, and your reviewer has marked the latest round of each one `ok`.
- `trace_check.py` shows 0 errors.
- Your reviewer followed your RUNBOOK.md and got the same result for 3 items.
