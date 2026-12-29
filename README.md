# PDForge

PDForge is a modular PDF processing application built with Python,
designed to provide document manipulation, security and conversion
tools through a reusable processing engine and a web interface.

## Project Status

Under active development.

Last updated: 29 December 2026

## Implemented Features

### PDF Merging
- Merge multiple PDF documents.
- Insert a PDF at a specified position.
- Preserve user-defined document ordering.

### PDF Splitting
- Split into individual pages.
- Split at a specified position.
- Split every N pages.
- Split according to custom page groups.

### Page Extraction
- Extract individual pages.
- Extract continuous page ranges.
- Extract arbitrary page selections.
- Extract odd and even pages.
- Preserve custom extraction order.

### PDF Rotation
- Rotate selected pages.
- Rotate entire documents.
- Support rotation in multiples of 90 degrees.

### PDF Security
- AES-256 encryption.
- Password removal using an unlocked document.
- Password modification.
- Password validation.

### Engine Utilities
- Page counting.
- Page index validation.
- Encrypted document handling.
- In-memory PDF serialization using BytesIO.

### CLI Utilities
- Interactive input validation.
- Custom page selection and range parsing.
- Hidden password input.
- Temporary file management.
- Output file overwrite prevention.
- Document verification before replacement.

## Architecture

PDForge separates PDF processing logic from user interaction
to support both command-line and web-based interfaces.

```text
PDForge/
├── backend/
│   └── main.py
├── engine/
│   ├── __init__.py
│   ├── merge.py
│   ├── split.py
│   ├── extract.py
│   ├── rotate.py
│   ├── security.py
│   └── utils.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── tests/
├── workflow.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python |
| PDF Processing | pypdf |
| Encryption | cryptography |
| Backend | FastAPI |
| ASGI Server | Uvicorn |
| File Handling | BytesIO, tempfile |
| Frontend (planned) | HTML, CSS, JavaScript |
| Testing (planned) | pytest |

## Installation

Clone the repository:

```bash
git clone https://github.com/vectis-sec/PDForge.git
cd PDForge
```

Create a virtual environment:

```bash
python -m venv myenv
```

Activate the virtual environment on Windows:

```cmd
myenv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the CLI prototype:

```bash
python workflow.py
```

Run the development API server:

```bash
python -m uvicorn backend.main:app --reload
```

Access the interactive API documentation:

http://127.0.0.1:8000/docs

## Development Roadmap

### Phase 1 — CLI Prototype

- [x] PDF merging
- [x] PDF splitting logic
- [x] Page extraction logic
- [x] PDF rotation logic
- [x] Password management
- [x] Reusable input utilities

### Phase 2 — Modular PDF Engine

- [x] Separate processing logic from user interaction
- [x] Merge module
- [x] Split module
- [x] Extraction module
- [x] Rotation module
- [x] Security module
- [x] Utility module
- [x] In-memory PDF serialization
- [ ] Automated unit testing
- [ ] Integration testing
- [ ] Performance benchmarking

### Phase 3 — Backend Development

- [x] FastAPI initialization
- [ ] File upload handling
- [ ] PDF download responses
- [ ] PDF processing endpoints
- [ ] Centralized exception handling
- [ ] File size and resource limits
- [ ] API testing

### Phase 4 — Frontend Development

- [ ] Responsive user interface
- [ ] Drag-and-drop file uploads
- [ ] PDF previews
- [ ] Interactive page selection
- [ ] Document reordering
- [ ] Backend integration
- [ ] File downloads

### Phase 5 — Additional Features

- [ ] Page deletion
- [ ] Page rearrangement
- [ ] PDF compression
- [ ] PDF watermarking
- [ ] PDF metadata editing
- [ ] Image to PDF conversion
- [ ] PDF to image conversion
- [ ] Document to PDF conversion

### Phase 6 — Production

- [ ] User authentication
- [ ] Database integration
- [ ] Rate limiting
- [ ] Security and privacy review
- [ ] Deployment
- [ ] Subscription management

## Current Limitations

- PDF processing API endpoints are under development.
- The frontend is not yet functional.
- Comprehensive automated testing is pending.
- Large-document performance has not been benchmarked.
- CLI password operations may replace original documents.
- Generated PDFs are unencrypted unless explicitly encrypted.

## Author

Bedabrata Taraphdar

GitHub: https://github.com/vectis-sec