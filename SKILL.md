---
name: paper-organizer
description: "Organize local research-paper PDF files into one new folder after full-text skimming and metadata verification. Use when an assistant or agent needs to inspect each paper's full structure, verify title page, abstract, introduction, conclusion, source/year metadata, and first author, then inspect method/model/algorithm/framework and experiments or task setup when needed, and finally create English topic/research-direction folders with English filenames using year + source + complete English title + concise English contribution note + first author."
---

# Paper Organizer

## Goal

Skim the full structure of each PDF paper before organizing it. The filename must let the user understand the paper identity, source, main contribution, and first author. Create exactly one new folder containing English topic/research-direction subfolders. Copy each source PDF into the right folder with this filename:

```text
year-source-complete_english_title-core_contribution_note-first_author.pdf
```

Do not generate CSV, Markdown, JSON, or other index files unless the user explicitly asks. Preserve original PDFs.

## Required Workflow

1. Locate all uploaded/local `.pdf` files.
2. Extract the full text when possible and skim the paper structure before deciding metadata, category, or filename fields. Do not infer final metadata from only the filename.
3. First inspect the title page, abstract, introduction, conclusion, source/year metadata, and author block. If these sections are enough to identify the topic, complete title, core contribution, and first author, use them.
4. If the first-pass sections are not enough, continue into the method/model/algorithm/framework section, experiments, benchmark, dataset, simulation, task setup, discussion, and other relevant remaining body sections until the needed metadata is supported.
5. While reviewing each PDF, explicitly verify:
   - title page
   - abstract
   - author block and first author
   - source/venue header, citation block, DOI, or publication metadata
   - introduction
   - conclusion, discussion, or future-work section
   - method/model/algorithm/framework/approach section when needed for the contribution note
   - experiments, benchmark, dataset, simulation, or task setup when needed for the contribution note
6. If a paper lacks one of these sections or text extraction cannot find it, use the nearest equivalent evidence and mark unsupported metadata as `to_confirm`. Do not guess.
7. For each paper, decide these fields from the paper content, not just the filename:

```text
year | source | english_topic_category | complete_english_title | english_content_note | first_author
```

8. Create a new output folder in the current working folder unless the user gave an output path.
9. Create one English subfolder per `english_topic_category`.
10. Copy each PDF into its English topic/research-direction folder with the normalized filename.
11. Report only the output folder path, number of PDFs organized, and any papers with unresolved metadata.

## Reading PDFs

Use available PDF text extraction tools in the current environment. Prefer extracting text programmatically with PyMuPDF (`fitz`) or pdfplumber when available; fall back to pypdf, another local extractor, or a bundled runtime provided by the host environment when needed.

Extract the whole PDF text when technically possible so the paper can be searched and skimmed reliably. For long papers, inspect the document structure and prioritize `Abstract`, `Introduction`, `Conclusion`, title page metadata, and author information first. Use section headings such as `Method`, `Model`, `Framework`, `Approach`, `Algorithm`, `Experiments`, `Case study`, `Discussion`, and `Conclusion` to check deeper evidence only when the first-pass sections do not support the category, title, contribution note, or author confidently.

If a PDF is scanned and text extraction returns little or no text, mark its uncertain fields as `to_confirm` and tell the user OCR is needed for accurate naming.

## Field Rules

Use the strongest available evidence for each field:

- `year`: title page, venue header, citation block, copyright line, DOI metadata, or embedded metadata.
- `source`: journal/conference/preprint server header, citation block, or embedded metadata.
- `english_topic_category`: research object, problem type, method context, contribution statements, and conclusion.
- `complete_english_title`: complete original English title, or an accurate English translation if the original title is not English.
- `english_content_note`: method/model/framework/algorithm/contribution sections and conclusion.
- `first_author`: first listed author on the title page, author block, or official citation metadata.

Do not guess. Use `to_confirm`, `year_to_confirm`, `source_to_confirm`, `title_to_confirm`, or `first_author_to_confirm` only for unsupported segments.

### Year

Use the publication year from the paper, citation metadata, conference/journal header, arXiv record, or title page. If unavailable, use `year_to_confirm`.

### Source

Use the venue/source from the paper content when available, for example:

```text
Nature, Science, IEEE TMI, IJPR, Computers & Education, Transportation Research Part C, arXiv
```

If unavailable, use `source_to_confirm`.

### English Topic Category

The folder name is the paper's topic or research direction. Use concise English topic-level names, usually 1-5 words.

Use moderate granularity. Prefer grouping papers into established topic categories when they clearly belong to the same field. Do not split one broad topic into many tiny folders just because papers use different evaluation metrics, model variants, algorithms, case settings, datasets, or survey angles.

Do not use a paper-specific method, dataset, model name, or innovation point as the folder name unless it is also a recognized research direction. Put paper-specific contributions in `english_content_note` instead. If a paper applies a method from one field to a problem in another field, classify by the main research problem unless the method itself is the central contribution.

Examples:

```text
Medical Imaging
Supply Chain Management
Energy Optimization
Financial Risk
Educational Technology
Urban Transportation
Smart Manufacturing
Ecological Restoration
Survey
```

Bad folder names because they are too paper-specific:

```text
Proposed Algorithm
Dataset A
Accuracy Evaluation
Case Study A
```

### Complete English Title

Use the complete paper title in English. If the original title is not English, translate it accurately into English. Preserve important qualifiers such as `based on`, `toward`, `with`, `for`, `using`, `under`, and `considering`. Do not shorten the title into only a topic label. Keep the title complete enough that the original paper identity is clear from the filename.

Examples:

```text
Survey of Medical Image Segmentation Methods
Supply Chain Inventory Optimization Under Uncertain Demand
Traffic Congestion Prediction Model for Urban Road Networks
Learning Behavior Analysis in Online Learning Environments
```

### English Content Note

Write an extremely concise English noun phrase for the paper's core contribution. This field is not a sentence-style abstract. Prefer labels ending with words such as `model`, `method`, `framework`, `algorithm`, `mechanism`, `task`, `benchmark`, `dataset`, `simulator`, or `theory`.

Use the main contribution proposed by the paper, not a broad field tag. The user should be able to see this field later and immediately know what the paper did. Keep it usually within 2-6 English words, or a short canonical method name when appropriate.

Derive this field after reading enough of the full paper to understand the contribution. Do not rely only on the title. If the abstract is too generic, inspect the introduction, method, model architecture, algorithm description, contribution list, and conclusion until the innovation is clear.

Examples:

```text
Segmentation Survey Framework
Robust Inventory Optimization Method
Spatiotemporal Prediction Model
Behavior Analysis Framework
Risk Assessment Model
Optimization Scheduling Algorithm
Mechanism Analysis Framework
```

Avoid vague notes such as `Research Method`, `Related Paper`, `Important Work`, `Model Analysis`, or long descriptions such as `A comprehensive method for a specific problem`.

Prefer notes that answer one of these questions in a compact phrase:

```text
What model was proposed?
What method was designed?
What framework was built?
What algorithm was improved?
What task was defined?
What dataset, benchmark, or simulator was released?
What theory or mechanism was proposed?
```

### First Author

Extract the first listed author from the title page, author block, or official citation metadata. Preserve Latin names in readable underscore form, for example `Jane_Smith`.

If the first author is not extractable, use `first_author_to_confirm`. Do not use the corresponding author unless the user explicitly asks.

## Filename Rules

Use this exact segment order:

```text
year-source-complete_english_title-core_contribution_note-first_author.pdf
```

Sanitize path-unsafe characters: `\ / : * ? " < > |`. Replace colons `:` with underscores `_`. Replace whitespace with underscores in all filename and folder segments.

Examples:

```text
Medical_Imaging/2023-IEEE_TMI-Survey_of_Medical_Image_Segmentation_Methods-Segmentation_Survey_Framework-First_Author.pdf
Supply_Chain_Management/2022-IJPR-Supply_Chain_Inventory_Optimization_Under_Uncertain_Demand-Robust_Inventory_Optimization_Method-First_Author.pdf
Urban_Transportation/2024-TRC-Traffic_Congestion_Prediction_Model_for_Urban_Road_Networks-Spatiotemporal_Prediction_Model-First_Author.pdf
```

When duplicate target filenames occur, append `-2`, `-3`, etc. before `.pdf`.

## Output Folder

Default layout:

```text
<current-working-folder>/papers-organized-by-topic/
  Medical_Imaging/
    2023-IEEE_TMI-Survey_of_Medical_Image_Segmentation_Methods-Segmentation_Survey_Framework-First_Author.pdf
  Supply_Chain_Management/
    2022-IJPR-Supply_Chain_Inventory_Optimization_Under_Uncertain_Demand-Robust_Inventory_Optimization_Method-First_Author.pdf
```

Do not add index files by default. The organized folder itself is the deliverable.

## Copy Helper

After reading the PDFs and deciding final metadata, use `scripts/copy_organized_papers.py` to copy files reliably. Create a temporary UTF-8 CSV manifest with these columns:

```text
file_path,year,source,english_topic_category,complete_english_title,english_content_note,first_author
```

Then run:

```bash
python scripts/copy_organized_papers.py <manifest.csv> --out <organized-folder>
```

Use `--dry-run` first when many files are involved or when metadata quality is uncertain. The helper does not infer metadata and does not create index files; it only copies PDFs into English topic folders using the reviewed metadata.
