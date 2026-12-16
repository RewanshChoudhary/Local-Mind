# LocalMind

Local-first AI knowledge assistant.

## Project structure

```
localmind/
├── engine/            # Python backend and its tests
│   ├── app/           # Application source
│   ├── tests/         # Test suite
│   └── pyproject.toml # Backend dependencies and tooling
├── desktop/           # Desktop application
├── benchmarks/        # Performance benchmarks
├── scripts/           # Utility scripts
├── docs/              # Documentation
└── README.md
```

## Getting started

### Engine

```bash
cd engine
pip install -e .
uvicorn app.main:app --reload
```

### Desktop

```bash
cd desktop
npm install
npm run dev
```

## License

MIT
