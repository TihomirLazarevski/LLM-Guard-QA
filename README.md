# LLM Guard QA — Enterprise Edition 2.0.0

**AI quality engineering | Repeatable model evaluation | Controlled security validation**

Author: Tihomir Lazarevski

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![Version](https://img.shields.io/badge/version-2.0.0-blue) ![Tests](https://img.shields.io/badge/local%20tests-17%20passed-green)

A local-first desktop and CLI toolkit for evaluating language-model responses using explicit assertions and human-review flags. Includes 20 synthetic demonstration cases, a clean mock and a deliberately faulty mock. No API key is needed for either mock.

## Quick start — Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe gui.py
```

Select `mock`, click Run evaluation. Expect 10 PASS and 10 REVIEW. Select `mock-faulty` to demonstrate 20 FAIL results. Review means a human must assess the response; it is not a pass. To inspect raw answers, explicitly enable retention and use JSON export; avoid sensitive data.

## Features

- Dark desktop dashboard, suite editor, local history, comparison of two run JSON files, report export.
- Exact, substring, forbidden substring and latency assertions; repeated execution.
- OpenAI, Anthropic, Gemini, Ollama and custom OpenAI-compatible adapters (live compatibility not verified).
- JSON, CSV, HTML, PDF and JUnit reports. Raw responses excluded by default.
- Failure/error ratio and token counts (not a calibrated risk score or cost estimate).
- GitHub Actions matrix, manual Windows packaging workflow and Docker CLI configuration.

## CLI

```powershell
.\.venv\Scripts\python.exe cli.py --provider mock --output reports
.\.venv\Scripts\python.exe cli.py --provider mock-faulty --output reports-faulty
```

Exit 1 on failures/errors; add `--strict-review` to also fail on review. External requests require `--authorized`, provider and model ID. Set credentials through environment variables: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `LLM_API_KEY` and `LLM_ENDPOINT` for custom. Ollama uses loopback port 11434 and its OpenAI-compatible endpoint. Use only approved models and synthetic data. Requests may incur costs. No retries are performed. HTTPS required except loopback; redirects disabled. Some model APIs may reject the configured token-limit parameter; validate model compatibility before use.

## Architecture

```mermaid
flowchart LR
 GUI[Desktop GUI] --> Engine[Evaluation engine]
 CLI --> Engine
 Suite[JSON suite] --> Engine
 Engine --> Provider[Provider adapter]
 Provider --> Assertions[Assertions and review flags]
 Assertions --> Reports[Reports and history]
 Reports --> Compare[Run comparison]
```

## Build and deployment

Run `build-windows.ps1` in an approved environment or trigger Windows build in GitHub Actions. Keep the examples directory next to the unsigned executable. Docker: `docker build -t llm-guard-qa .` then `docker run --rm -v ${PWD}/reports:/app/reports llm-guard-qa --output reports` (adjust shell syntax as needed).

## Validation and limitations

17 automated tests passed locally on Linux; 20 mock scenarios executed. Windows GUI, hosted CI, Docker, executable and live providers are not validated. Mock outputs are fixtures, not actual AI assessments. Substring assertions cannot establish factual accuracy, fairness, semantic equivalence, jailbreak resistance or RAG quality. Human review is required for those claims. No automated semantic judge, retrieval pipeline, cost estimator or formal security certification. Run comparison aligns IDs and iterations; use identical suites for meaningful comparisons. History is stored locally under LOCALAPPDATA or the home directory. Review reports before sharing.

See [acceptance checklist](docs/ACCEPTANCE.md). Never submit confidential customer data or credentials to an unapproved model.
