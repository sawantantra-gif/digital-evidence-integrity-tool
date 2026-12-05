# Digital Evidence Integrity Tool

A Python command-line tool that registers digital evidence and checks
whether a file has been changed, using SHA-256 hashing.

## Why this matters
In digital forensics, investigators must prove that evidence was not
modified after collection. A hash works like a fingerprint: if the file
changes, the hash changes.

## Features
- Add a file as evidence with a unique ID (EV-001, EV-002...)
- Save file name, path, date, investigator and SHA-256 hash in a CSV register
- Verify whether a file is intact or modified
- View the evidence register

## How to run
1. Install Python 3
2. Download `main.py`
3. Run: `python main.py`

## What I learned
Python functions, file handling, CSV, hashing with hashlib,
error handling with try/except.

## Future improvements
- Scan a whole folder
- Add file size and timestamps
- Generate a report
