## Project Structure
```
claimparse/
├── claimparse/
│   ├── __init__.py
│   ├── cli.py          # argparse entry point
│   ├── tokenizer.py    # raw text → list of segments
│   ├── parser.py       # segments → claim objects
│   ├── models.py       # dataclasses: Claim, ServiceLine, Party
│   └── validator.py    # structural checks
├── tests/
│   ├── fixtures/       # small synthetic .837 files
│   ├── test_tokenizer.py
│   ├── test_parser.py
│   └── test_validator.py
├── pyproject.toml
├── README.md
└── .github/workflows/ci.yml
```
Each layer has its own job, so each can be tested on its own. The tokenizer doesn't know what a claim is, the parser doesn't care which characters are delimiters, etc. A failed test points to the layer it failed in.