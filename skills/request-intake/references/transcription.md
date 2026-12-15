# Transcription by format

The transcription of an original is `originals/FILE.md`, with the header that `request_map.py transcription` writes. Prefer mechanical conversion, which any environment repeats with the same tool; leave interpretation for what a tool cannot convert.

| Format | Transcription | Method | Usual fidelity |
|---|---|---|---|
| PDF with text, Word, ODT, RTF | Markdown with the headings and tables of the original, and the page numbers as `<!-- page N -->` | pandoc, pdftotext | exact |
| Scanned PDF, photo of a document | Markdown | OCR (tesseract or the scanner's) and a reading against the original | interpreted |
| Spreadsheet (Excel, ODS) | One CSV per sheet, `FILE.SHEET.csv`; in the Markdown, each sheet with what its columns mean and the formulas or rules it applies | Export of each sheet; the formulas are explained by whoever reads them | exact for the data, interpreted for the formulas |
| Mail (.eml, .msg) | Markdown with sender, recipients, date, subject and body; each attachment is added as another original | Conversion of the message | exact |
| Mockup, screenshot, whiteboard photo | Markdown: each screen with its purpose, fields, actions, visible texts and navigation | Description by a model that reads images, or by a person | interpreted |
| Audio or video of a meeting | Transcription with timestamps, and a summary of what was asked with the timestamp of each point | Speech recognition (Whisper or similar) and a summary | exact for the transcription, interpreted for the summary |
| Diagram of a tool (Visio, draw.io, Enterprise Architect) | Text export (XML, PlantUML, Mermaid), or a description of elements and relations | Export of the tool; when it does not exist, a description | exact or interpreted |
| Page of a system (issue tracker, wiki, drive) | Copy of what was read, with the address and the date | Export of the system or a copy of the page | exact |
| Archive (zip) | No transcription: it is extracted in `FILE.zip.contents/` and each file follows its own row | Extraction by the script | — |
| Original registered by reference | `originals/NAME.md`: the copy of what was read, with the location and the date | Export, copy or transcription, as its format | as its format |
| Format nobody can read | The header only, with what the file seems to be | None | unread |

When a transcription mixes exact and interpreted parts, its fidelity is `interpreted`, and the Markdown marks which parts are a summary.
