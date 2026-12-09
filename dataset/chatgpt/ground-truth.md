# Ground Truth — ChatGPT Test Conversation (`E2`)

- **Platform:** ChatGPT (`chatgpt.com`)
- **Test Chat Title:** `Python Word Counter`
- **Created:** `2026-11-29 22:19:34`
- **Recorded:** `2026-11-29` (from two partial `ext-csv` exports before full M1–M11 completion)

| Item | Requested | Platform Produced? | What Was Actually Produced & Limitations |
|---|---|---|---|
| **M1** code | 5-line Python word counter in a code block | `yes` | Python `count_words(text)` function produced (`gpt-6`). |
| **M2** table | Table comparing BM25 and dense retrieval, 3 rows | `yes` | 3-row comparison table produced (`gpt-6`). |
| **M3** uploaded image | Upload user photo + "Describe this image." | `no` | Not sent (user hit/avoided ChatGPT usage limit). |
| **M4** uploaded file | Upload RFC 8259 PDF + section 8.1 question | `no` | Not sent (user hit/avoided ChatGPT usage limit). |
| **M5** generated image | "Generate a simple picture of a USB-C cable." | `yes` (prompt sent) | Prompt sent at `22:21:31` (`gpt-6-mini`); exported CSV response cell was empty (no image, link, or placeholder). |
| **M6** chart | Plot y = x^2 for x from 0 to 10 | `no` | Not sent (user hit/avoided ChatGPT usage limit). |
| **M7** diagram | Mermaid flowchart: export -> parse -> index -> answer | `no` | Not sent. |
| **M8** HTML app | Small HTML page with click-counter button | `no` | Not sent. |
| **M9** edited app | Change button colour to green | `no` | Not sent. |
| **M10** edited message | Edit M2 prompt and resend | `yes` | M2 prompt edited at `22:35:45` (`gpt-6-mini`); created a new branch replacing M2 and M5 in the second export. |
| **M11** voice (phone) | Spoken question from phone app | `no` | Not sent. |
