## Development Update — 24 December 2026

### Implemented Features

#### PDF Merging
- Merge two PDF documents.
- Insert a PDF at a specified position.
- Merge multiple PDFs (2–30 files).
- Customise merging order.
- Preview and confirm merging order.
- Handle password-protected input documents.
- Prevent accidental output file overwriting.

#### PDF Security
- AES-256 PDF encryption.
- Password removal using the existing password.
- Password modification.
- Hidden password input in supported terminals.
- Password confirmation and validation.
- Temporary file replacement.
- Password and page-count verification before replacement.

#### Reusable Utilities
- PDF validation and unlocking.
- Integer input validation.
- Single-page selection.
- Continuous page-range selection.
- Custom page selection (e.g. 1,3,5-8).
- Output directory validation.
- User confirmation.
- Temporary file cleanup.

### Current Status

The project is currently under active development.

The command-line entry point currently runs the PDF merger.
Password management is available through Python functions.

Password operations replace the original document after
confirmation. Merged output is currently unencrypted.

### Upcoming Features

- [ ] Interactive command-line menu
- [ ] PDF splitting
- [ ] Page extraction
- [ ] Page rotation
- [ ] Page deletion
- [ ] Page rearrangement
- [ ] Automated testing
- [ ] PDF compression
- [ ] Document conversion

### Technology Stack

- Python
- pypdf
- cryptography
- os
- tempfile
- getpass