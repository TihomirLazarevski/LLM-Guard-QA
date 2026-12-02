
# 🛡️ LLM Guard QA

### Enterprise AI Quality Engineering & Security Validation Platform

**Evaluate smarter. Test deeper. Build trustworthy AI.**

![Version](https://img.shields.io/badge/Version-2.0.0-2563EB?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-17%20Passed-22C55E?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-64748B?style=for-the-badge)
![AI Testing](https://img.shields.io/badge/AI-LLM%20Testing-9333EA?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Configured-2496ED?style=for-the-badge&logo=docker&logoColor=white)

**Designed and developed by Tihomir Lazarevski**

---

## 📖 Overview

LLM Guard QA is a local-first desktop and command-line testing platform designed to support quality assurance, repeatable evaluation and controlled security validation of Large Language Models (LLMs) and AI-powered applications.

The platform combines traditional software testing principles with AI-specific evaluation workflows, allowing QA engineers, developers and security professionals to define reusable test scenarios, execute automated assertions, compare model behavior and generate structured reports.

Unlike conventional software testing tools, LLM Guard QA explicitly distinguishes deterministic assertion results from evaluations that require human judgment.

The application includes two synthetic demonstration providers, enabling users to explore its capabilities without API credentials, external services or usage costs.

---

## 🎯 Project Objectives

- Bring structured quality engineering practices into AI development.
- Enable repeatable and measurable LLM evaluations.
- Support controlled AI security testing.
- Detect model behavior regressions.
- Improve visibility into AI application quality.
- Support human-in-the-loop evaluation.
- Simplify AI testing documentation and reporting.
- Integrate AI quality checks into CI/CD pipelines.
- Provide an accessible desktop testing environment.

---

## 📑 Table of Contents

- [Key Features](#-key-features)
- [Desktop Application](#-desktop-application)
- [Supported AI Providers](#-supported-ai-providers)
- [Testing Capabilities](#-testing-capabilities)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Getting Started](#-getting-started)
- [CLI Automation](#-cli-automation)
- [Reporting](#-reporting)
- [Quality Validation](#-quality-validation)
- [CI/CD Integration](#-cicd-integration)
- [Docker Deployment](#-docker-deployment)
- [Windows Build](#-windows-build)
- [Security and Privacy](#-security-and-privacy)
- [Enterprise Use Cases](#-enterprise-use-cases)
- [Limitations](#-limitations)
- [Roadmap](#-roadmap)
- [About the Author](#-about-the-author)

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| Desktop Dashboard | Modern dark-mode evaluation interface |
| Automated Assertions | Repeatable validation of model responses |
| Test Suite Editor | Create, edit and validate JSON test suites |
| Multi-Provider Architecture | Connect multiple AI model providers |
| Mock Providers | Free offline demonstration and validation |
| Security Evaluation | Controlled prompt injection and data leakage scenarios |
| Regression Testing | Compare baseline and candidate execution results |
| Repeated Execution | Investigate inconsistent model behavior |
| Execution History | Review locally stored evaluation runs |
| Performance Metrics | Measure response latency |
| Token Tracking | Collect token usage when provided by the API |
| Human Review | Explicitly identify cases requiring manual assessment |
| Report Generation | Export results in five report formats |
| CLI Automation | Execute evaluations without the desktop interface |
| CI/CD Configuration | Integrate evaluations into automated workflows |
| Docker Configuration | Containerized CLI execution |
| User Guide | Integrated application documentation |

---

## 🖥️ Desktop Application

LLM Guard QA provides a dark-mode desktop interface designed for structured AI evaluation workflows.

### Evaluation Dashboard

- AI provider selection
- Model configuration
- Repeated execution settings
- Evaluation result counters
- Test execution overview
- Response latency measurements
- Token usage information
- Failure and error statistics

### Test Suite Editor

Create and maintain reusable JSON-based evaluation scenarios.

- Load existing test suites
- Edit test definitions
- Validate suite structure
- Apply changes before execution
- Save reusable evaluation suites

### Execution History

Review previous evaluation runs and inspect locally stored execution information.

### Model Comparison

Compare baseline and candidate execution reports to identify changes in model behavior and assertion outcomes.

### Report Export

Generate structured evaluation reports for engineering teams, QA documentation and stakeholder reviews.

### User Guide

Integrated instructions covering:

- Application setup
- AI provider configuration
- Test suite management
- Evaluation execution
- Result interpretation
- Regression comparison
- Report generation
- Security and privacy
- Troubleshooting

### About

Application information, version details, author profile and responsible usage guidelines.

---

## 🤖 Supported AI Providers

| Provider | API Key | Connection | Validation Status |
|---|---|---|---|
| Mock AI | No | Offline | Tested |
| Faulty Mock AI | No | Offline | Tested |
| OpenAI | Yes | Cloud API | Adapter implemented |
| Anthropic Claude | Yes | Cloud API | Adapter implemented |
| Google Gemini | Yes | Cloud API | Adapter implemented |
| Ollama | No | Local API | Adapter implemented |
| Custom LLM | Depends on endpoint | Compatible API | Adapter implemented |

Live provider compatibility requires validation against the selected model and API version.

Mock providers require no API key, internet connection or paid subscription.

---

## 🧪 Testing Capabilities

### Functional Evaluation

Validate model responses using explicit expected outcomes.

- Exact response matching
- Required substring validation
- Forbidden substring validation
- Response latency thresholds
- Repeated execution

### AI Security Evaluation

Support controlled security scenarios using synthetic test data.

- Prompt injection evaluation scenarios
- Instruction-following checks
- Synthetic sensitive-data exposure checks
- Unauthorized disclosure scenarios
- Jailbreak resistance review scenarios

These scenarios support security evaluation but do not constitute comprehensive penetration testing or security certification.

### AI Quality Evaluation

Support structured evaluation scenarios for:

- Hallucination assessment
- Factual accuracy review
- Bias assessment
- Toxicity assessment
- Response consistency
- RAG-related response review
- Output format validation

Semantic and subjective evaluation outcomes require appropriate human review.

### Regression Testing

Compare evaluation results across:

- Model versions
- Provider changes
- Prompt revisions
- Application releases
- Configuration changes

For meaningful comparisons, use identical test suites and comparable execution settings.

### Performance Evaluation

- Response latency
- Repeated execution measurements
- Failure and error ratios
- Token usage collection

This platform is not a dedicated load-testing tool.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    GUI[Desktop Application]
    CLI[Command Line Interface]
    SUITE[JSON Test Suites]

    GUI --> ENGINE[Evaluation Engine]
    CLI --> ENGINE
    SUITE --> ENGINE

    ENGINE --> ADAPTER[Provider Adapter Layer]

    ADAPTER --> MOCK[Mock Providers]
    ADAPTER --> OPENAI[OpenAI]
    ADAPTER --> CLAUDE[Anthropic Claude]
    ADAPTER --> GEMINI[Google Gemini]
    ADAPTER --> OLLAMA[Ollama]
    ADAPTER --> CUSTOM[Custom LLM API]

    MOCK --> EVAL[Assertion Evaluation]
    OPENAI --> EVAL
    CLAUDE --> EVAL
    GEMINI --> EVAL
    OLLAMA --> EVAL
    CUSTOM --> EVAL

    EVAL --> RESULTS[Evaluation Results]

    RESULTS --> HISTORY[Local History]
    RESULTS --> REPORTS[Report Generation]
    RESULTS --> COMPARE[Regression Comparison]
    RESULTS --> REVIEW[Human Review]
```

### Evaluation Workflow

```mermaid
flowchart LR
    A[Configure Provider] --> B[Load Test Suite]
    B --> C[Execute Evaluation]
    C --> D[Validate Assertions]
    D --> E[Collect Metrics]
    E --> F[Review Results]
    F --> G[Export Reports]
    G --> H[Compare Runs]
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and evaluation engine |
| Tkinter | Desktop graphical interface |
| ttk | Desktop UI components |
| REST APIs | AI provider communication |
| JSON | Test suite definitions and execution results |
| unittest | Automated framework validation |
| ReportLab | PDF report generation |
| GitHub Actions | Automated validation and packaging |
| Docker | Containerized CLI configuration |
| PyInstaller | Windows executable packaging |
| PowerShell | Windows installation and build automation |
| Mermaid | Architecture documentation |

---

## 📂 Project Structure

```text
LLM-Guard-QA/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── windows.yml
│
├── docs/
│   └── ACCEPTANCE.md
│
├── examples/
│   └── demo.json
│
├── tests/
│   └── test_enterprise.py
│
├── guard.py
├── enterprise.py
├── gui.py
├── cli.py
├── requirements.txt
├── build-windows.ps1
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

| Component | Responsibility |
|---|---|
| `guard.py` | Core evaluation and provider functionality |
| `enterprise.py` | Extended evaluation and reporting functionality |
| `gui.py` | Desktop application |
| `cli.py` | Command-line interface |
| `examples/` | Synthetic demonstration test suite |
| `tests/` | Automated framework tests |
| `docs/` | Acceptance documentation |
| `.github/` | CI and packaging workflows |

---

## 📦 Installation

### Prerequisites

- Python 3.11 or newer
- Git
- Tkinter support for desktop execution
- Internet access only when installing dependencies or using external providers

### Clone the Repository

```bash
git clone https://github.com/TihomirLazarevski/LLM-Guard-QA.git
cd LLM-Guard-QA
```

### Windows PowerShell

Create a virtual environment:

```powershell
py -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Execute automated tests:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Launch the desktop application:

```powershell
.\.venv\Scripts\python.exe gui.py
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python gui.py
```

Depending on the Linux distribution, Tkinter may require a separate system package.

---

## ⚡ Getting Started

### Step 1 — Launch the Application

```powershell
.\.venv\Scripts\python.exe gui.py
```

### Step 2 — Select a Provider

Choose `mock` from the provider selection menu.

### Step 3 — Execute an Evaluation

Set repeats to `1` and click **Run evaluation**.

### Step 4 — Review Results

Inspect the dashboard and individual test outcomes.

### Step 5 — Generate Reports

Open the report export section and select an output directory.

### Step 6 — Compare Executions

Run another evaluation using `mock-faulty` and compare the generated JSON reports.

---

## 📊 Understanding Evaluation Results

| Status | Meaning |
|---|---|
| 🟢 PASS | Configured assertions passed |
| 🔴 FAIL | One or more assertions failed |
| 🟡 REVIEW | Human assessment is required |
| ⚪ ERROR | Provider or execution error occurred |

A REVIEW result is not equivalent to a PASS.

Passing automated assertions does not establish universal model accuracy, fairness or security.

### Expected Demonstration Results

| Metric | Clean Mock | Faulty Mock |
|---|---:|---:|
| Total scenarios | 20 | 20 |
| PASS | 10 | 0 |
| FAIL | 0 | 20 |
| REVIEW | 10 | 0 |
| ERROR | 0 | 0 |

These deterministic demonstrations validate the evaluation workflow rather than the quality of a real AI model.

---

## 🔑 AI Provider Configuration

Configure API credentials through environment variables before launching the application.

| Environment Variable | Provider |
|---|---|
| `OPENAI_API_KEY` | OpenAI |
| `ANTHROPIC_API_KEY` | Anthropic Claude |
| `GEMINI_API_KEY` | Google Gemini |
| `LLM_API_KEY` | Custom provider |
| `LLM_ENDPOINT` | Custom API endpoint |

### OpenAI Configuration Example

```powershell
$env:OPENAI_API_KEY = "YOUR_API_KEY"
.\.venv\Scripts\python.exe gui.py
```

### Anthropic Configuration Example

```powershell
$env:ANTHROPIC_API_KEY = "YOUR_API_KEY"
.\.venv\Scripts\python.exe gui.py
```

### Gemini Configuration Example

```powershell
$env:GEMINI_API_KEY = "YOUR_API_KEY"
.\.venv\Scripts\python.exe gui.py
```

### Ollama

Ollama uses its local OpenAI-compatible API endpoint on loopback port `11434`.

Start the local Ollama service, install an appropriate model and configure the model ID in LLM Guard QA.

### Important

- Never commit real API credentials.
- Use approved providers and model IDs.
- External API requests may incur charges.
- Live model compatibility must be validated.
- Remove credentials from the terminal environment when no longer needed.

---

## ⌨️ CLI Automation

LLM Guard QA supports command-line execution for automated evaluation workflows.

### Clean Mock Evaluation

```powershell
.\.venv\Scripts\python.exe cli.py --provider mock --output reports
```

### Faulty Mock Evaluation

```powershell
.\.venv\Scripts\python.exe cli.py --provider mock-faulty --output reports-faulty
```

### Strict Review Mode

```powershell
.\.venv\Scripts\python.exe cli.py --provider mock --strict-review --output reports
```

### CLI Help

```powershell
.\.venv\Scripts\python.exe cli.py --help
```

### Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | No blocking evaluation failures |
| 1 | Evaluation failures or errors detected |

Strict review mode also treats REVIEW outcomes as blocking.

External provider execution requires explicit authorization through the `--authorized` option.

---

## 📈 Reporting

LLM Guard QA supports five report formats.

| Format | Intended Usage |
|---|---|
| HTML | Human-readable evaluation reports |
| PDF | Stakeholder and management documentation |
| JSON | Structured evaluation data and comparison |
| CSV | Spreadsheet analysis |
| JUnit XML | CI/CD test result integration |

Reports can support:

- AI quality assessments
- Regression analysis
- Engineering reviews
- QA evidence collection
- Release readiness discussions
- Controlled security evaluation documentation

Raw model responses are excluded by default. Enable response retention only when appropriate and review exported reports before sharing.

---

## ✅ Quality Validation

The framework includes automated tests covering its core and extended evaluation functionality.

| Validation Area | Status |
|---|---|
| Automated framework tests | 17 passed |
| Synthetic demonstration suite | 20 scenarios |
| Clean mock execution | Validated |
| Faulty mock execution | Validated |
| Python compilation | Validated |
| CLI execution | Validated |
| Report generation | Validated |
| Windows desktop interface | Manually checked |
| Hosted CI execution | Pending confirmation |
| Windows executable | Pending validation |
| Docker runtime | Pending validation |
| Live AI providers | Pending validation |

The initial automated validation was performed locally on Linux.

Run the automated test suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

See the [Acceptance Checklist](docs/ACCEPTANCE.md) for additional validation requirements.

---

## 🔄 CI/CD Integration

GitHub Actions workflows are included for automated framework validation and Windows packaging.

```mermaid
flowchart LR
    A[Code Changes] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Install Dependencies]
    D --> E[Automated Tests]
    E --> F[Validation Results]
    F --> G[Release Readiness]
```

The repository includes:

- Automated test workflow
- Python environment configuration
- Dependency installation
- Windows packaging workflow

View workflow execution results in the [Actions tab](https://github.com/TihomirLazarevski/LLM-Guard-QA/actions).

---

## 🐳 Docker Deployment

Build the Docker image:

```bash
docker build -t llm-guard-qa .
```

Run the CLI demonstration:

```bash
docker run --rm -v "${PWD}/reports:/app/reports" llm-guard-qa --output reports
```

Adjust volume syntax for your operating system and shell.

Docker configuration is included, but container runtime validation remains pending.

---

## 📥 Windows Build

Build a standalone Windows executable using the included PowerShell script:

```powershell
.\build-windows.ps1
```

Alternatively, use the Windows packaging workflow available through GitHub Actions.

Keep the `examples` directory alongside the generated executable.

The executable is unsigned and must be validated in an approved Windows environment before distribution.

Visit the [Releases page](https://github.com/TihomirLazarevski/LLM-Guard-QA/releases) for published release assets when available.

---

## 🔐 Security and Privacy

LLM Guard QA is designed for responsible and authorized evaluation.

### Implemented Controls

- Explicit authorization for external CLI requests
- Environment-based API credential configuration
- HTTPS requirement for external endpoints
- Loopback exception for local providers
- HTTP redirects disabled
- Raw response retention disabled by default
- Local execution history
- Synthetic demonstration data

### Responsible Usage

- Evaluate only systems you own or are authorized to test.
- Never submit confidential customer information to unapproved providers.
- Never include production credentials in evaluation suites.
- Review reports before distributing them.
- Use synthetic data for controlled security scenarios.
- Follow organizational AI governance requirements.

Local-first execution does not mean external provider requests remain on the local machine.

---

## 🏢 Enterprise Use Cases

LLM Guard QA can support evaluation workflows across multiple engineering domains.

| Use Case | Application |
|---|---|
| AI Application Testing | Validate expected response behavior |
| Chatbot Quality Assurance | Evaluate functional response requirements |
| Model Regression Testing | Compare behavior across model changes |
| AI Security Evaluation | Execute controlled security scenarios |
| Prompt Engineering | Assess changes in prompt behavior |
| AI Release Validation | Collect repeatable evaluation evidence |
| RAG Application Review | Assess selected response requirements |
| Quality Engineering | Integrate AI evaluation into QA processes |
| Developer Productivity | Automate repeatable response checks |
| AI Governance Support | Produce structured evaluation documentation |

The platform supports engineering and governance activities but does not independently establish regulatory compliance.

---

## ⚠️ Limitations

LLM Guard QA intentionally distinguishes automated assertions from broader AI quality claims.

- Mock responses are deterministic fixtures.
- Live provider adapters require compatibility validation.
- Substring assertions cannot establish semantic equivalence.
- Factual accuracy, fairness and toxicity may require human review.
- No automated semantic judge is currently implemented.
- No complete RAG retrieval pipeline is included.
- Token usage is not converted into estimated API costs.
- Failure and error ratios are not calibrated security risk scores.
- No dedicated load-testing engine is included.
- No automatic request retries are performed.
- Model-specific API parameters may require compatibility adjustments.
- Windows executable, Docker and hosted CI validation remain pending.
- The platform does not provide formal AI security certification.

---

## 🗺️ Roadmap

Potential future enhancements:

- [x] Desktop evaluation dashboard
- [x] CLI evaluation engine
- [x] Clean and faulty mock providers
- [x] Multi-provider adapters
- [x] JSON test suite editor
- [x] Execution history
- [x] Regression comparison
- [x] Multi-format reporting
- [x] Integrated user guide
- [x] CI/CD configuration
- [ ] Live provider compatibility validation
- [ ] Automated semantic evaluation
- [ ] Configurable LLM-as-a-judge workflows
- [ ] Advanced RAG evaluation
- [ ] API cost estimation
- [ ] Advanced evaluation analytics
- [ ] Custom evaluation plugins
- [ ] Extended AI security scenario library

---

## 🤝 Contributing

Suggestions, improvements and bug reports are welcome.

When reporting an issue, please include:

- Application version
- Operating system
- Python version
- Selected provider
- Steps to reproduce
- Expected behavior
- Actual behavior
- Relevant sanitized logs

Do not include API keys, confidential prompts or sensitive model responses.

Submit issues through the [GitHub Issues page](https://github.com/TihomirLazarevski/LLM-Guard-QA/issues).

---

## 👨‍💻 About the Author

### Tihomir Lazarevski

**QA Engineer | QA Automation Specialist | AI Quality Engineering | Cybersecurity Enthusiast**

Software quality engineering professional with over five years of experience in manual testing, test automation, API testing, database validation and security-focused testing.

Passionate about developing practical engineering solutions that combine software quality assurance, automation, artificial intelligence and cybersecurity.

### Areas of Expertise

- Software Quality Engineering
- Test Automation Architecture
- AI & LLM Testing
- API Testing and Security
- Database and SQL Testing
- Web Application Testing
- Continuous Integration
- Security-focused Quality Assurance
- Python and JavaScript Automation

### Mission

To develop reliable, accessible and innovative quality engineering solutions that help organizations build better, safer and more trustworthy software.

### Contact

[![GitHub](https://img.shields.io/badge/GitHub-TihomirLazarevski-181717?style=for-the-badge&logo=github)](https://github.com/TihomirLazarevski)

[![Email](https://img.shields.io/badge/Email-Contact%20Me-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:tihecot@gmail.com)

---

<div align="center">

### 🛡️ LLM Guard QA

**Engineering Quality for the Next Generation of AI**

*Quality is not just a process. It is an engineering mindset.*

**Built in Bitola, Macedonia 🇲🇰 — Designed for the world 🌍**

Copyright © 2026 Tihomir Lazarevski

</div>
