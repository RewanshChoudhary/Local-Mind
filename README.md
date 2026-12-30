# LocalMind

**A local-first file discovery and knowledge retrieval project, built step by step with Python.**

> **Project status:** Early development. Phase 0 (initial setup) is complete; Phase 1 (folder registration and foundational backend workflows) is in progress. Search, indexing, and AI-assisted retrieval described below are proposed capabilities—not currently verified as implemented.
>
> **Documentation note:** This README is based on the project name, development context, and the FastAPI/SQLite folder-registration code shared so far. The original detailed phase-plan attachments were not available for verification in this conversation. Treat the later-phase breakdown and illustrative paths as a working roadmap to reconcile with the original plan.

## Table of Contents

1. [Overview](#overview)
2. [Problem Statement](#problem-statement)
3. [Project Objectives](#project-objectives)
4. [Key Features](#key-features)
5. [Current Development Status](#current-development-status)
6. [Technology Stack](#technology-stack)
7. [System Architecture](#system-architecture)
8. [Project Structure](#project-structure)
9. [Prerequisites](#prerequisites)
10. [Installation and Setup](#installation-and-setup)
11. [Running the Application](#running-the-application)
12. [API Reference](#api-reference)
13. [Folder Registration Workflow](#folder-registration-workflow)
14. [Data Storage and Database Design](#data-storage-and-database-design)
15. [Planned File Indexing and Retrieval](#planned-file-indexing-and-retrieval)
16. [Logging and Error Handling](#logging-and-error-handling)
17. [Privacy and Security](#privacy-and-security)
18. [Development Roadmap](#development-roadmap)
19. [Testing Strategy](#testing-strategy)
20. [Troubleshooting](#troubleshooting)
21. [Limitations](#limitations)
22. [Future Enhancements](#future-enhancements)
23. [Contributing](#contributing)
24. [License](#license)

## Overview

**LocalMind** is an evolving, local-first application intended to help users register locations on their computers and eventually discover, organize, search, and retrieve information from local files through a single interface. The project starts with reliable filesystem operations and a small backend, then progresses toward indexing, retrieval, and potentially AI-assisted search.

The implementation is also a **learning project**: each development phase introduces a limited set of concepts, with emphasis on understanding design choices, validation, persistence, error handling, and testing before expanding the feature set.

### Guiding principles

- **Local-first:** Prefer local storage and processing; avoid uploading file contents to third-party services by default.
- **Incremental:** Build a dependable folder registry before indexing or retrieval.
- **Traceable:** Record meaningful operational events and errors through structured application logging.
- **Safe by default:** Treat filesystem paths and local documents as untrusted inputs.
- **Maintainable:** Separate HTTP endpoints, business logic, data access, and processing tasks as the codebase grows.

## Problem Statement

Personal documents, notes, code, and reference files are frequently scattered across directories. Basic filename search does not always answer questions such as “Where did I save the design notes?” or “Which files discuss this topic?” A reliable solution first needs a consistent catalog of user-approved folders, followed by accurate metadata extraction and effective retrieval.

LocalMind explores this problem without making cloud storage a prerequisite.

## Project Objectives

1. Register and manage user-selected directories.
2. Validate paths, permissions, and supported input types before storing them.
3. Persist registered folder information in SQLite.
4. Discover files within approved directories and track relevant metadata (discovery implemented, metadata tracking planned).
5. Support useful text or metadata-based search (**planned**).
6. Evaluate semantic search and AI-assisted answers with clear source attribution (**possible later phase**).
7. Keep the application observable, testable, and secure throughout development.

## Key Features

| Capability | Description | Status |
| --- | --- | --- |
| Backend API | FastAPI-based API with `/api` route prefix | In progress |
| Request validation | Pydantic models for API payloads | In progress |
| Register folders | Accept a folder name and path; validate before persistence | In progress |
| Local database | SQLite for application metadata | In progress |
| Application logging | Python `logging` for diagnostics | In progress |
| List and manage folders | Inspect, update, or remove registered locations | Planned |
| File discovery | Recursively enumerate supported files under registered folders | Implemented |
| Metadata catalog | Track names, paths, types, sizes, and change indicators | Planned |
| Keyword search | Search indexed file metadata or extracted text | Planned |
| Incremental updates | Reprocess changed files without re-indexing everything | Planned |
| Semantic retrieval | Find files or passages based on meaning | Exploratory |
| AI-assisted Q&A | Generate grounded answers from retrieved local material | Exploratory |
| User interface | Convenient search and folder-management experience | Exploratory |

*“In progress” identifies work visible in the shared code or ongoing discussions; it does not mean the feature has passed testing.*

## Current Development Status

- **Phase 0 — Initial project setup:** Completed, according to the development plan.
- **Phase 1 — Foundation / folder registration:** In progress.
- **Current focus:** Define reliable directory validation, prevent invalid or duplicate records, persist folder metadata, return appropriate HTTP responses, and log failures.
- **File discovery:** A recursive scanner and scan endpoint are implemented.
- **Not yet confirmed:** A completed indexer, search endpoint, embedding pipeline, local language model, or graphical interface.

## Technology Stack

| Layer | Technology | Role |
| --- | --- | --- |
| Language | Python | Backend and filesystem processing |
| Web framework | FastAPI | HTTP API and route organization |
| Validation | Pydantic | Request schemas and type validation |
| Database | SQLite | Lightweight, local persistence |
| Filesystem | `pathlib` and standard-library modules | Path normalization and directory access |
| Observability | Python `logging` | Diagnostics and error reporting |
| ASGI server | Uvicorn | Suggested way to run FastAPI during development; verify dependency |
| Tests | pytest | Recommended testing framework; add when configured |

Later retrieval or AI components should be selected **only when those phases begin**. No vector database, embedding model, language model, or UI framework is assumed at this stage.

## System Architecture

### Present foundation

```text
Client (curl / API docs / future UI)
                |
                v
        FastAPI application
                |
                v
     /api/folders API router
                |
                v
  Pydantic input + path validation
                |
                v
      Folder persistence layer
                |
                v
             SQLite

     Python logging across layers
```

The diagram represents the intended separation of responsibilities; the actual module boundaries may change during implementation.

### Potential extended architecture

```text
User-selected folders
         |
         v
  Path registry (SQLite)
         |
         v
    File scanner
         |
         v
 Metadata + content extractors
         |
         v
    Searchable index
         |
         +----> Keyword / metadata search
         |
         +----> Optional semantic retrieval
                          |
                          v
                  Source-backed answers
```

The file scanner is implemented. Metadata extraction, indexing, and retrieval are planned or exploratory.

## Project Structure

The following is an **illustrative organization**, not a verified listing of the repository:

```text
LocalMind/
├── engine/
│   └── app/
│       ├── main.py             # FastAPI app entry point (check actual name)
│       ├── api/
│       │   └── folders.py      # Folder-related routes (illustrative)
│       ├── database/
│       │   └── sqlite.py       # SQLite integration (module seen in imports)
│       ├── services/           # Planned business logic layer
│       └── core/               # Planned config and logging setup
├── tests/                      # To be added or expanded
├── requirements.txt            # Dependency manifest, if used
├── .gitignore
└── README.md
```

**Confirmed code context:** a folder API uses `APIRouter(prefix="/api", tags=["folders"])`, a Pydantic `Folder` schema, `pathlib.Path`, Python logging, and an import from `engine.app.database.sqlite`.

## Prerequisites

- Python installed and available in the terminal (use a version compatible with the actual dependency manifest).
- Git for source control.
- A virtual environment to isolate Python dependencies.
- Read access to directories you intend to register.
- Sufficient local disk space for metadata and, later, indexes.

## Installation and Setup

### 1. Obtain the source

```bash
git clone <YOUR_REPOSITORY_URL>
cd LocalMind
```

If the repository is not hosted yet, open the existing project directory instead.

### 2. Create and activate a virtual environment

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

If the repository contains `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

Otherwise, install the dependencies specified by the project's actual package manager or manifest. The visible backend code requires FastAPI and Pydantic; a development server such as Uvicorn is typically used to serve the app.

### 4. Configure local settings

Before starting, confirm in the source code:

- The SQLite database location and whether its parent directory must be created.
- Whether environment variables or a `.env` file are supported.
- The application import path and startup behavior.
- The allowed folder roots, file-size limits, and logging configuration, if implemented.

Do not commit local databases, secrets, `.env` files, or generated indexes unless deliberately intended.

## Running the Application

If the application is defined as `app` in `engine/app/main.py`, a typical development command is:

```bash
python -m uvicorn engine.app.main:app --reload
```

**Adjust the import path** if the actual entry point differs; this command is an example, not a verified repository command.

By default, a locally running FastAPI/Uvicorn app commonly exposes:

- API: `http://127.0.0.1:8000`
- Interactive API documentation: `http://127.0.0.1:8000/docs`
- Alternative API documentation: `http://127.0.0.1:8000/redoc`

These URLs are available only once the application starts successfully with the corresponding defaults.

## API Reference

### Register a folder

**Endpoint:** `POST /api/folders`  
**Request content type:** `application/json`  
**Intended success status:** `201 Created` (as specified by the shared route decorator)

**Example request**

```json
{
  "name": "Study Notes",
  "path": "/home/your-user/Documents/Study-Notes"
}
```

**Example using curl**

```bash
curl -X POST "http://127.0.0.1:8000/api/folders" \
  -H "Content-Type: application/json" \
  -d '{"name":"Study Notes","path":"/home/your-user/Documents/Study-Notes"}'
```

**Request fields**

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `name` | string | Yes | Human-readable label for the registered location |
| `path` | string | Yes | Local filesystem directory to register |

**Validation to support**

- Expand `~` and normalize the supplied path.
- Check whether the path exists and points to a directory.
- Verify that the application can access the directory.
- Reject duplicates according to a documented canonical-path policy.
- Handle missing paths, inaccessible directories, and database errors consistently.

The shared implementation uses `Path(...).expanduser().resolve(strict=True)`; because `strict=True` can raise when a path does not exist, errors should be handled and translated into appropriate API responses.

**Response contract:** Final JSON response fields and the error/status-code mapping are **not yet confirmed**. Define and document them after the endpoint is finalized. Avoid treating the request example as proof that the endpoint currently works end to end.

### Scan registered folders

Send `POST /api/scan` to discover supported files across active registered folders.

```bash
curl -X POST http://127.0.0.1:8000/api/scan
```

The response includes the number of unique discovered paths and the paths themselves.

```json
{
  "count": 2,
  "files": [
    "/home/your-user/Documents/notes.md",
    "/home/your-user/Documents/report.pdf"
  ]
}
```

### Other API endpoints

Folder deletion, search, and indexing endpoints may be introduced later.

## Folder Registration Workflow

1. Receive the name and directory path through the API.
2. Validate the request fields using Pydantic.
3. Expand and normalize the filesystem path.
4. Confirm that the directory exists and can be read.
5. Check whether its canonical path is already registered.
6. Persist the record using the database layer.
7. Return a structured success response; on failure, return a meaningful error and log diagnostic context.

**Recommended invariant:** Registration should be *non-destructive*. It should record an approved path, not modify, move, or delete user files.

## Data Storage and Database Design

SQLite is intended for application-owned metadata, not necessarily the contents of every original file.

An **illustrative** folder record might contain:

| Column | Purpose |
| --- | --- |
| `id` | Unique internal identifier |
| `name` | User-provided label |
| `path` | Normalized absolute directory path |
| `created_at` | Registration timestamp |
| `updated_at` | Latest record-update timestamp |

The actual database schema is not confirmed. Consider a unique constraint on the normalized directory path, parameterized SQL, explicit transaction boundaries, and a migration strategy as the schema evolves.

Later phases may add separate records for discovered files, index state, content fragments, or scan errors.

## Planned File Indexing and Retrieval

### File discovery

The scanner in `engine/app/indexing/scanner.py` yields readable regular files incrementally. It matches `.pdf`, `.txt`, `.md`, `.markdown`, and `.docx` extensions case-insensitively. It skips symbolic links and common repository, cache, and virtual-environment subdirectories listed in `EXCLUDED_DIRECTORIES`. Inaccessible paths are logged and skipped.

The scan operation reads active folder paths from SQLite and returns each discovered path once, including when registered folders overlap. A new scan reflects the current filesystem.

### Metadata extraction

Capture enough metadata to detect additions, changes, moves, and deletions. Common candidates are path, extension, file size, and modification time. Add checksums only when justified by reliability or performance requirements.

### Search

Start with predictable filename or metadata-based search before expanding to full-text extraction or ranking. Measure relevance and latency on representative local datasets.

### Semantic retrieval (optional)

If the roadmap includes local AI, a future pipeline could split extracted text into passages, create local embeddings, retrieve relevant passages, and return file paths or quotations with source references. Any answer-generation step should distinguish retrieved facts from model-generated interpretation.

## Logging and Error Handling

The backend uses the standard Python `logging` library. Each module should obtain its logger with `logging.getLogger(__name__)` and share centralized logging configuration.

Recommended practices:

- Use `DEBUG` for detailed development diagnostics; `INFO` for ordinary lifecycle events; `WARNING` for recoverable issues; and `ERROR`/`exception()` for failures.
- Use `logger.exception(...)` **inside an exception handler** when a traceback is valuable.
- Include useful context, such as operation type and an internal record identifier, without logging unnecessary private file content.
- Catch expected filesystem exceptions (`FileNotFoundError`, `PermissionError`, `OSError`) at an appropriate boundary.
- Translate domain errors into consistent HTTP status codes; do not leak raw stack traces to clients.
- Avoid broad exception handling that hides programming errors.

### Example error categories

| Condition | Suggested behavior |
| --- | --- |
| Malformed JSON / invalid field type | Request validation error |
| Path does not exist | Clear client-facing path error |
| Path points to a file rather than directory | Reject as unsupported for folder registration |
| Folder cannot be read | Permission/access error |
| Folder already registered | Conflict or idempotent response; choose one policy |
| SQLite failure | Log server-side and return a generic server error |

These are design recommendations, not confirmed responses from the current implementation.

## Privacy and Security

- Bind the development service to localhost unless remote access is explicitly needed and secured.
- Do not assume that a local-only API is safe to expose publicly.
- Normalize and validate paths; enforce an allowlist of roots if untrusted users can call the API.
- Establish a clear symbolic-link policy to avoid unexpected traversal outside registered roots.
- Treat file contents as potentially hostile input, particularly before adding parsers or AI tools.
- Use parameterized database operations rather than string-built SQL.
- Exclude `.env`, private databases, temporary indexes, and secrets from Git.
- Consider authentication, request limits, and permissions before adding network-accessible deployment.
- Keep file processing read-only unless the user explicitly authorizes changes.

## Development Roadmap

This is a **suggested phase structure** aligned with the current implementation. Reconcile it with the project's original detailed plan before treating it as an authoritative schedule.

| Phase | Focus | Deliverable | Status |
| --- | --- | --- | --- |
| 0 | Environment and repository foundation | Working project setup | Completed |
| 1 | Folder registry and backend reliability | Validated folder API and SQLite persistence | In progress |
| 2 | Filesystem scanning | Reliable discovery and file metadata tracking | In progress (discovery implemented) |
| 3 | Searchable catalog | Basic metadata / keyword retrieval | Planned |
| 4 | Incremental indexing | Efficient refresh and change detection | Planned |
| 5 | Advanced retrieval | Evaluate text extraction and semantic search | Exploratory |
| 6 | Application experience | UI, integration tests, packaging, documentation | Exploratory |

### Phase 1 acceptance checklist

- [ ] The folder registration route is connected to the FastAPI app.
- [ ] Valid directory paths are normalized consistently.
- [ ] Missing, unreadable, or invalid paths produce controlled responses.
- [ ] Duplicate registration behavior is defined and tested.
- [ ] A successful registration persists across application restarts.
- [ ] Database resources and transactions are handled safely.
- [ ] Logs capture meaningful success and failure events.
- [ ] Automated tests cover successful and unsuccessful requests.
- [ ] The README reflects the actual startup command and response schema.

The checklist is **not** a claim that these items remain undone; it is a verification list for completing the phase.

## Verification Strategy

This solo project currently uses manual verification instead of a formal automated test suite.

For folder registration, manually verify valid folders, duplicate registration, nonexistent paths, file paths, persistence after restart, and useful error logs. Avoid reading or modifying arbitrary personal folders.

## Troubleshooting

### `ModuleNotFoundError`

Verify that the virtual environment is active, the project's Python package structure is correct, and dependencies are installed. Run commands from the repository root unless the project specifies otherwise.

### The server cannot import the FastAPI app

Check the actual module path and variable name. The example `engine.app.main:app` must match the real source tree.

### Folder registration fails with a missing path

Check spelling, absolute versus relative paths, the `~` expansion behavior, and whether the path exists on the **machine running the backend** (which may not be the same as the machine sending the request).

### Permission denied

Confirm that the running process has appropriate directory permissions. Do not work around permissions by unnecessarily running the server as administrator or root.

### SQLite errors

Check that the configured database directory exists, the process can write to it, and the schema has been initialized. Review logs for the underlying exception without exposing sensitive database details to API clients.

## Limitations

- LocalMind is in active development and is **not yet a production-ready search engine**.
- The visible code establishes a starting point, not a verified end-to-end feature set.
- Repository layout, dependency configuration, database schema, and response JSON may differ from the illustrative examples here.
- Indexing performance, search quality, OS compatibility, and AI functionality have not been validated.

## Future Enhancements

Possible later improvements include scheduled rescanning, file-change monitoring, configurable indexing exclusions, duplicate-file detection, filters by file type or location, richer content parsers, semantic ranking, source-grounded answers, and a small desktop or web interface. Prioritize these according to actual user needs and results from earlier phases.

## Contributing

LocalMind is currently being developed as an incremental learning project. Before submitting changes:

1. Keep pull requests focused on one concern.
2. Describe how the change is tested and whether it modifies stored data or API behavior.
3. Add tests for new validation and error paths.
4. Avoid committing user data, generated indexes, local databases, or secrets.
5. Update this README when endpoints, configuration, or functionality change.

## License

**Not specified yet.** Add a `LICENSE` file and replace this section when a license has been selected. Until then, do not assume that public availability grants redistribution or reuse rights.

---

**Development approach:** Build one phase at a time, understand the design and error cases, test each milestone, and update the documentation to reflect what the implementation actually supports.
