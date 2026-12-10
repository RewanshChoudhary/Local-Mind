# LocalMind

Local-first AI knowledge assistant.

## Project structure

```
localmind/
├── engine/            # Python backend engine
│   ├── app/           # Application source
│   │   ├── api/       # API routes
│   │   ├── core/      # Core logic
│   │   ├── database/  # Database models & connection
│   │   ├── extractors/# Document extractors
│   │   ├── indexing/  # Indexing pipeline
│   │   ├── embeddings/# Embedding models
│   │   ├── retrieval/ # Retrieval layer
│   │   ├── workers/   # Background workers
│   │   └── main.py    # Entry point
│   ├── tests/         # Test suite
│   ├── requirements.txt
│   └── pyproject.toml
├── desktop/           # React desktop application
├── benchmarks/        # Performance benchmarks
├── scripts/           # Utility scripts
├── docs/              # Documentation
├── .gitignore
└── README.md
```

## Getting started

### Engine

```bash
cd engine
pip install -r requirements.txt
python app/main.py
```

### Desktop

```bash
cd desktop
npm install
npm run dev
```

## License

MIT