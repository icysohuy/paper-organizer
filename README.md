# Paper Organizer

Paper Organizer is an open skill for organizing local academic PDF papers after structured full-text skimming and metadata verification. It is designed to be portable across AI assistants or automation environments that can read `SKILL.md`, inspect local PDFs, and run a small helper script. The workflow prioritizes the title page, abstract, introduction, and conclusion, then checks deeper body sections when needed before copying PDFs into English topic or research-direction folders with structured English filenames.

## What It Does

- Extracts searchable full text and skims the paper structure before deciding metadata.
- Verifies title page, abstract, introduction, conclusion, source/year metadata, and first author first.
- Checks method/model/algorithm/framework sections and experiments or task setup when the first-pass sections are not enough.
- Groups papers into English topic or research-direction folders with moderate granularity.
- Copies PDFs instead of modifying source files.
- Renames copied PDFs using year, source, complete English title, concise English contribution note, and first author.

Output filename format:

```text
year-source-complete_english_title-core_contribution_note-first_author.pdf
```

Whitespace is replaced with underscores in filename and folder segments. Colons `:` are replaced with underscores `_` because they are unsafe in Windows filenames.

## Installation

Use this repository as a standalone skill package. Place the folder wherever your assistant, agent runner, or automation environment loads reusable skills from.

Expected structure:

```text
paper-organizer/
  SKILL.md
  README.md
  LICENSE
  scripts/
    copy_organized_papers.py
  agents/
    openai.yaml
```

If your environment supports skill manifests, point it at `SKILL.md`. If it uses a skills directory, copy or symlink this folder there and reload that environment. The `agents/` directory is optional adapter configuration and is not required for the core skill workflow.

## Dependencies

The skill works best with a local Python PDF text extraction library. PyMuPDF is recommended:

```bash
pip install pymupdf
```

Alternatives:

```bash
pip install pdfplumber pypdf
```

Scanned PDFs may require OCR. This skill does not run OCR automatically.

## Usage

Invoke the skill by name or by referencing `SKILL.md` in any compatible assistant or agent environment:

```text
$paper-organizer Organize these PDF papers for me with English topic folders and English filenames.
```

With a folder path:

```text
$paper-organizer Organize the PDF papers in C:\Users\me\Desktop\papers.
```

With an output preference:

```text
$paper-organizer Organize these papers and write the output into the current working folder.
```

Example output layout:

```text
papers-organized-by-topic/
  Medical_Imaging/
  Supply_Chain_Management/
  Urban_Transportation/
  Educational_Technology/
  Energy_Optimization/
```

## Helper Script

The helper script copies and renames PDFs after metadata has already been reviewed. It does not infer metadata.

Manifest columns:

```text
file_path,year,source,english_topic_category,complete_english_title,english_content_note,first_author
```

Run:

```bash
python scripts/copy_organized_papers.py <manifest.csv> --out <organized-folder>
```

Use temporary manifests outside the user's working folder unless the user asks to keep them.

## Portability Notes

- `SKILL.md` contains the skill workflow and field rules.
- `scripts/copy_organized_papers.py` is a plain Python helper for copying reviewed PDFs into the final folder layout.
- The skill does not depend on a specific AI product. Any environment can use it if it can read local PDFs, decide metadata from the paper text, and run Python for the optional copy helper.

## Maintainer Notes

- Keep `SKILL.md` focused on the core workflow.
- Keep full-text review, evidence, and topic-classification rules in `SKILL.md` unless they become too long to maintain.
- Keep example domains general unless this repository intentionally becomes domain-specific.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
