# CourseLens: Local Notes Search

![Python](https://img.shields.io/badge/Python-3.9+-0b1120?style=flat-square&logo=python&logoColor=22d3ee)
![JSON](https://img.shields.io/badge/Index-JSON-0b1120?style=flat-square&logoColor=22d3ee)
![CLI](https://img.shields.io/badge/Interface-CLI-0b1120?style=flat-square&logoColor=22d3ee)

A small local command-line tool that searches my `.txt` coursework notes. It splits each note into chunks, saves them in `index.json`, and returns the passages that match your question, along with the exact source filename.

## Overview

CourseLens runs entirely on your computer and uses only Python's standard library. It is a clear, readable first step into text processing, indexing and retrieval.

## Technologies used

- Python 3.9 or newer (standard library only: `json`, `os`, `re`)

## Main features

- Reads local `.txt` files
- Text chunking (about 180 characters per chunk)
- Generates an `index.json` file with source, chunk number and text
- Keyword-based search: ranks chunks by how many words they share with your question
- Shows the top 3 matches with the source filename, chunk number and score
- Command-line interface with `exit` / `quit` to stop

## How it works

1. If the `sample_notes/` folder does not exist, it is created with two sample notes (OOP and COAL).
2. Each `.txt` file is cleaned and split into chunks.
3. All chunks are saved to `index.json`.
4. Your question is lowercased and split into keywords. Each chunk is scored by keyword overlap, and the best matches are printed.

This is simple **keyword overlap**, not semantic or AI-based search.

## Requirements

Python 3.9 or newer. No extra packages.

## Run it

```bash
python courselens.py
```

To search your own notes, add `.txt` files to `sample_notes/` and run the program again. The index is rebuilt every time it starts.

## Example usage

```
CourseLens ready! Indexed 4 chunks from 'sample_notes/'.

Search> stack pointer

Top Matches:
- Source: coal_notes.txt (chunk 1, score=2)
  Text: In MIPS assembly, jal jumps to a subroutine and stores the return address in $ra. The stack pointer $sp is used to save registers before calling nested functions. Bitwise
```

## Project structure

```
courselens-notes-search/
├── courselens.py
├── sample_notes/        (created automatically on first run)
├── index.json           (generated on every run)
└── README.md
```

## Limitations

- Matching uses exact words only (no stemming or synonyms).
- Only `.txt` files are read.

## Author

**Umar Shabbir**, BS Artificial Intelligence, UMT Lahore
[Portfolio](https://itsumarshabbir.github.io) · [LinkedIn](https://www.linkedin.com/in/umar-shabbir-ai)
