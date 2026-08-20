# 100 Days of Python: From Zero to Production

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type Checking: mypy](https://img.shields.io/badge/type%20checking-mypy-blue.svg)](https://github.com/python/mypy)
[![Testing: pytest](https://img.shields.io/badge/testing-pytest-yellow.svg)](https://pytest.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Welcome to **100 Days of Python: From Zero to Production** — an elite, hands-on, engineering-grade curriculum designed to take you from foundational programming concepts to architecting scalable web microservices, data intelligence pipelines, and production generative AI agentic systems.

---

## Curriculum Philosophy

1. **Production-First Mindset**: Learn industry standards from Day 1 — type hinting, PEP-8 compliance, structured logging, defensive coding, and rigorous unit testing.
2. **Zero Isolated Snippets**: Every single day concludes with a **tangible, runnable project** that solves a realistic problem.
3. **Interactive & Test-Driven (TDD)**: Every day comes with skeleton exercises (`exercises.py`), production reference solutions (`main.py`), and automated test suites (`test_solution.py`).
4. **Modern Python 3.11+**: Harness the latest language innovations, including match-case statements, task groups, standard typing syntax, Pydantic v2, and SQLAlchemy 2.0.

---

## Repository Structure

```text
.
├── day_001_to_015_basics/                    # Phase 1: Python Foundations & CLI Engineering
│   ├── day_001_variables_and_types/
│   │   ├── README.md                         # Theory, learning goals, assignment brief
│   │   ├── main.py                           # Complete, PEP-8 reference solution
│   │   ├── exercises.py                      # Student skeleton code with TODOs & hints
│   │   └── test_solution.py                  # Pytest verification suite
│   ├── day_002_control_flow/
│   └── ...
├── day_016_to_030_oop_and_intermediate/      # Phase 2: OOP & Software Engineering Principles
├── day_031_to_050_automation_and_apis/       # Phase 3: Automation, Networking & Web APIs
├── day_051_to_070_data_science_and_sql/      # Phase 4: Data Science, Analytics & Databases
├── day_071_to_085_web_development/           # Phase 5: Modern Web Frameworks (FastAPI & Docker)
├── day_086_to_100_genai_and_advanced_systems/# Phase 6: Generative AI, MCP & Production Systems
├── pyproject.toml                            # Project metadata & dependency declarations
├── requirements.txt                          # Pinned dependencies by phase
└── README.md                                 # Master curriculum roadmap (this file)
```

---

## Quickstart & Environment Setup

### 1. Prerequisites
- **Python 3.11 or higher** installed on your system.
- Git and a terminal (PowerShell, Bash, or Zsh).

### 2. Clone & Virtual Environment Setup
```bash
# Clone the repository
git clone https://github.com/your-username/100-days-of-python.git
cd 100-days-of-python

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On Linux / macOS:
source .venv/bin/activate
```

### 3. Install Dependencies
You can install dependencies per phase or all at once:
```bash
# Install core & developer dependencies
pip install -r requirements.txt

# Or install editable package with phase groups:
pip install -e .[phase1,dev]
```

### 4. Running a Daily Project & Tests
Each daily directory contains interactive exercises and validation tests:
```bash
# 1. Run the reference solution
python day_001_to_015_basics/day_001_variables_and_types/main.py

# 2. Complete exercises in exercises.py, then run tests:
pytest day_001_to_015_basics/day_001_variables_and_types/test_solution.py -v
```

---

## 100-Day Master Syllabus & Roadmap

### Phase 1: Foundations & CLI Engineering (Days 001–015)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **001** | Variables, Data Types & CLI I/O | Primitives (`str`, `int`, `float`, `bool`), Type Casting, `input()`, f-strings | **Developer Persona & Tech Stack Profile Generator** |
| **002** | Control Flow & Logic | `if/elif/else`, Boolean Logic, Ternary Operators, `match-case` | **Smart Bill Splitter & Tiered Loyalty Pricing Engine** |
| **003** | Loops, Iterators & Sequences | `for`/`while`, `range()`, `enumerate()`, `zip()`, List indexing/slicing | **Cryptographic Password Generator & Strength Auditor** |
| **004** | Dictionaries & Hash Maps | `dict` methods, hash lookups, key-value mutability, `set` algebra | **Contact Book & Relationship Tagging Engine** |
| **005** | Functions & Parameter Contracts | `def`, Positional/Keyword Args, Default Values, `*args`, `**kwargs` | **Multi-Unit Financial Conversion & Currency Suite** |
| **006** | Scope, Namespaces & Closures | LEGB Rule, `global`/`nonlocal`, State Encapsulation, Closures | **State-Preserving Rate Limiter & Counter Closure** |
| **007** | Comprehensions & Generator Syntax | List/Dict/Set Comprehensions, Filtering, Nested Expressions | **High-Throughput Log Line Parser & Filter Engine** |
| **008** | String Manipulation & Unicode | `str` methods, UTF-8/Unicode, Text Wrapping, Alignment | **Markdown-to-HTML Text Formatter & Sanitizer** |
| **009** | Robust Error Handling | `try/except/else/finally`, Exception Hierarchy, Custom Exceptions | **Resilient File & Input Validation Pipeline** |
| **010** | File I/O & Pathlib | Text/Binary I/O, `open()`, Context Managers, Modern `pathlib.Path` | **Automated Desktop Workspace File Organizer** |
| **011** | Modules, Packages & Namespaces | `import`, `__init__.py`, `sys.path`, Module Resolution | **Modular Math & Statistical Utility Library** |
| **012** | Date, Time & Timezones | `datetime`, `timedelta`, `zoneinfo`, ISO 8601 formatting | **Global Meeting Scheduler & Timezone Converter** |
| **013** | Command-Line Parsing | `argparse`, Subcommands, Flag Options, Positional Arguments | **Production CLI Task & Todo Management Tool** |
| **014** | Rich Terminal Interfaces | `rich` tables, progress bars, live spinners, terminal styling | **System Resource & Performance Terminal Dashboard** |
| **015** | **Phase 1 Capstone** | Modular Design, Data Modeling, File Persistence, Rich CLI | **Personal Finance & Expense Analytics CLI Tracker** |

---

### Phase 2: OOP & Software Engineering Principles (Days 016–030)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **016** | Classes, Instances & State | `class`, `__init__`, `self`, Instance vs Class Attributes | **Banking Account & Transaction Ledger System** |
| **017** | Encapsulation & Properties | Private attributes (`_`, `__`), `@property`, Value Validation | **Smart Climate & HVAC Temperature Controller** |
| **018** | Inheritance & Polymorphism | Single/Multiple Inheritance, `super()`, Method Resolution Order (MRO) | **RPG Combat Arena & Character Capability Engine** |
| **019** | Abstract Base Classes (ABCs) | `abc.ABC`, `@abstractmethod`, Interface Contracts | **Pluggable Payment Gateway Processor (Stripe/PayPal/Crypto)** |
| **020** | Python Dunder (Magic) Methods | `__str__`, `__repr__`, `__len__`, `__getitem__`, `__eq__`, `__add__` | **Custom Vector & Multi-Dimensional Matrix Class** |
| **021** | Dataclasses & Immutability | `@dataclass`, `field()`, `frozen`, Default Factories | **E-Commerce Inventory & Order Tracking Model** |
| **022** | Pydantic v2 Fundamentals | `BaseModel`, `Field`, Schema Validation, Serialization | **Config & API Request Payload Validation Engine** |
| **023** | Function & Class Decorators | Higher-Order Functions, `@wraps`, Parameterized Decorators | **Execution Profiler & Automatic Retry Suite** |
| **024** | Context Managers & `contextlib` | `__enter__`, `__exit__`, `@contextmanager`, Resource Leaks | **Thread-Safe Database & File Lock Manager** |
| **025** | Generators & Memory Efficiency | `yield`, `yield from`, Streaming Pipelines, Memory Profiling | **Streaming Multi-Gigabyte Log File Analyzer** |
| **026** | Modern Typing & Static Analysis | Generics, `TypeVar`, `Protocol`, `Union`, `Optional`, Mypy | **Type-Safe In-Memory Cache & Storage Layer** |
| **027** | Structured Logging | `loguru`, Log Levels, JSON Serialization, Sinks & Rotation | **Centralized Audit & Telemetry Logging Service** |
| **028** | Unit Testing & Pytest Fixtures | `@pytest.fixture`, Parametrization, Test Mocks, Code Coverage | **Test-Driven Calculator & Validation Suite** |
| **029** | Packaging & Wheel Distribution | `pyproject.toml`, Build Backend, Semantic Versioning | **Publish-Ready Python Utility Package** |
| **030** | **Phase 2 Capstone** | OOP, Design Patterns, Typing, Logging, Testing | **Enterprise Notification & Multi-Channel Dispatch Engine** |

---

### Phase 3: Automation, Networking & APIs (Days 031–050)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **031** | Regular Expressions (Regex) | `re` module, Capture Groups, Lookaheads, Substitution | **Automated Log Security & PII Redaction Engine** |
| **032** | Structured Configs (JSON/YAML) | `json`, `pyyaml`, Schema Validation, Cross-Env Sync | **Multi-Environment Cloud Configuration Synchronizer** |
| **033** | Tabular Data (CSV & Parquet) | `csv` dialect, `pyarrow`, `polars`, Serialization Speeds | **High-Speed Data Ingestion & Transformation Engine** |
| **034** | HTTP & REST Architecture | HTTP Verbs, Status Codes, Request/Response Headers | **Mock REST Server & HTTP Packet Inspector** |
| **035** | Consuming APIs with `httpx` | Async/Sync HTTP Requests, Auth Headers, Error Handling | **Live Weather & Air Quality Terminal Client** |
| **036** | Web Scraping with BeautifulSoup | HTML Parsing, CSS Selectors, Table Extraction | **Real-Time Tech Job Board & Salary Scraper** |
| **037** | Scraping Resilience & Sessions | User Agents, Backoff Strategies, Session Persistence | **E-Commerce Price & Stock Monitoring Bot** |
| **038** | Automated Email & Notifications | `smtplib`, `email.mime`, HTML Emails, Secure TLS | **Daily Automated Market & News Digest Dispatcher** |
| **039** | Job Scheduling & Workers | `schedule`, Crontab Syntax, Scheduled Execution | **Automated Database Backup & Report Dispatcher** |
| **040** | File System Monitoring | `watchdog`, File Event Handlers, Real-time Sync | **Real-Time Directory Watcher & Auto-Archiver** |
| **041** | PDF Generation & Extraction | `reportlab`, `pypdf`, Dynamic Layouts & Tables | **Automated Customer Invoice & Receipt Generator** |
| **042** | Excel Spreadsheet Automation | `openpyxl`, Formula Injection, Dynamic Charting | **Monthly Financial Sales & Chart Reporting Tool** |
| **043** | Image Processing with Pillow | Resizing, Watermarking, Color Filters, Metadata | **Automated Social Media Asset & Banner Pipeline** |
| **044** | OS Automation & Subprocesses | `subprocess.run`, `Popen`, Pipe Redirection | **Automated Git Health Checker & Linter Runner** |
| **045** | Network Sockets (TCP/UDP) | Low-level Sockets, TCP Handshake, Port Listeners | **Lightweight Multi-Client Terminal Chat Room** |
| **046** | Webhooks & Signatures | Webhook Receivers, HMAC SHA-256 Signature Verification | **GitHub & Stripe Webhook Ingestion Service** |
| **047** | Rate Limiting & Circuit Breakers | Token Bucket Algorithm, Exponential Backoff, Circuit Breaker | **Resilient Third-Party API Client with Circuit Breaker** |
| **048** | Interactive CLI Wizards | `inquirer`, Step-by-Step Interactive Prompts | **Interactive Project Scaffolder & Config Generator** |
| **049** | Concurrency with ThreadPools | `concurrent.futures.ThreadPoolExecutor`, Worker Queues | **High-Speed Multithreaded Media Downloader** |
| **050** | **Phase 3 Capstone** | Scraping, Scheduling, Resilient Networking, Storage | **Automated E-Commerce Competitor Intelligence Bot** |

---

### Phase 4: Data Science, Analytics & Databases (Days 051–070)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **051** | NumPy Fundamentals | Ndarrays, Vectorized Operations, Broadcasting, Slicing | **High-Performance Numerical Array Computation Engine** |
| **052** | NumPy Linear Algebra | Matrix Multiplication, Transposition, Eigenvalues, Reshaping | **Mathematical Image Transformation & Physics Engine** |
| **053** | Pandas Series & DataFrames | Data Loading, Indexing, Column Operations, Summary Stats | **Global Economic & Demographic Indicator Analyzer** |
| **054** | Data Cleaning & Missing Values | `isna()`, `fillna()`, `dropna()`, Outliers, Type Coercion | **Messy Customer Dataset Sanitization Pipeline** |
| **055** | GroupBy, Aggregations & Pivots | `groupby`, `agg`, `pivot_table`, Multi-Level Metrics | **Retail Store Performance & Sales Analytics Engine** |
| **056** | Merging, Joining & Reshaping | `merge`, `concat`, `melt`, Primary/Foreign Key Joins | **Multi-Source Financial Data Reconciliation Pipeline** |
| **057** | Time Series Data Analysis | Datetime Index, Resampling, Rolling Windows, Shifts | **Stock Price Volatility & Moving Average Analyzer** |
| **058** | Visualizations with Matplotlib | Subplots, Custom Styling, Annotations, Legends | **Publication-Ready Scientific Graph Suite** |
| **059** | Statistical Plots with Seaborn | Heatmaps, Pairplots, Boxplots, Distributions | **Medical Risk Factors & Correlation Visualizer** |
| **060** | Exploratory Data Analysis (EDA) | End-to-End EDA Workflow, Correlation Matrix, Outlier Flags | **Comprehensive Real Estate Market EDA Report** |
| **061** | Relational DBs & SQLite | `sqlite3`, DDL/DML, Parameterization, Transactions | **Local Retail Inventory & Billing Database System** |
| **062** | SQLAlchemy 2.0 Core & ORM | `DeclarativeBase`, `Mapped`, `mapped_column`, Sessions | **Enterprise Employee & Department Management Database** |
| **063** | SQLAlchemy Relationships | One-to-Many, Many-to-Many, Cascades, Lazy/Eager Loading | **E-Learning Course & Student Enrollment Engine** |
| **064** | Async Database Operations | `aiosqlite`, `AsyncSession`, Async Queries, Connection Pools | **High-Throughput Async Telemetry Ingestion Layer** |
| **065** | SQL Query Optimization | Indexing Strategies, `EXPLAIN QUERY PLAN`, Bulk Inserts | **High-Volume Log Database Query Optimizer** |
| **066** | DB Migrations with Alembic | Migration Revisions, Autogenerate, Upgrades/Downgrades | **Production Schema Migration & Versioning Pipeline** |
| **067** | High-Performance Polars | Columnar Format, LazyFrames, Query Plan Optimization | **Billion-Row Log Aggregator & Performance Benchmark** |
| **068** | Feature Engineering & Preprocessing | `StandardScaler`, One-Hot Encoding, Train/Test Split | **Machine Learning Feature Engineering Pipeline** |
| **069** | End-to-End ETL Data Pipelines | Extract, Transform, Load, Schema Contracts, Validations | **Automated Crypto Market ETL Data Pipeline** |
| **070** | **Phase 4 Capstone** | SQLAlchemy 2.0, Polars, Matplotlib, Automated Analytics | **Algorithmic Trading Backtesting Engine & Analytics Suite** |

---

### Phase 5: Modern Web & API Frameworks (Days 071–085)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **071** | Python Asyncio Fundamentals | `async/await`, Event Loop, `asyncio.gather`, `TaskGroup` | **Async High-Speed Web Crawler & Ping Benchmarker** |
| **072** | Introduction to FastAPI | Routing, ASGI, Uvicorn, OpenAPI/Swagger Auto-Docs | **Microservice Health Check & Greeting API** |
| **073** | Request Validation with Pydantic | Path, Query & Body Validation, Custom Validators | **E-Commerce Product Catalog REST API** |
| **074** | Response Models & Error Handling | `response_model`, Custom `HTTPException`, Standard Errors | **User Profile Management API with Error Contracts** |
| **075** | Dependency Injection System | `Depends`, Reusable DB Sessions, Header Validators | **Modular Authentication & Database Injector** |
| **076** | Async Database CRUD in FastAPI | FastAPI + SQLAlchemy 2.0 Async, Repository Pattern | **Full-Featured Blog & Content Management REST API** |
| **077** | JWT Authentication & Security | Password Hashing (Bcrypt), JWT Tokens, OAuth2 Bearer | **Secure User Registration & Token Auth Microservice** |
| **078** | Role-Based Access Control (RBAC)| User Scopes, Permission Matrix, Route Guards | **Multi-Tenant SaaS Authorization & Permission Gateway** |
| **079** | Background Tasks & Workers | `BackgroundTasks`, Asynchronous Job Execution | **Async Media Processing & Email Notification Service** |
| **080** | WebSockets & Real-Time Comms | `WebSocket`, Connection Managers, Broadcast Events | **Live Multi-User Collaborative Chat & Event Server** |
| **081** | Custom Middleware & Rate Limiting | ASGI Middleware, CORS Headers, IP Rate Limiter | **Enterprise Security Middleware & API Shield** |
| **082** | File Uploads & Chunked Streaming | `UploadFile`, Streaming Responses, File Type Inspection | **Cloud Storage & Media Streaming Microservice** |
| **083** | Testing FastAPI with Pytest | `httpx.AsyncClient`, Test Fixtures, Mocking Services | **Production API Test Suite with 95%+ Coverage** |
| **084** | Docker Containerization | `Dockerfile`, Multi-Stage Builds, Container Optimization | **Production-Hardened FastAPI Docker Container** |
| **085** | **Phase 5 Capstone** | Full FastAPI Async Stack, JWT, RBAC, WebSockets, Docker | **Cloud Task & Project Management Microservice API** |

---

### Phase 6: Generative AI, Systems & Capstones (Days 086–100)

| Day | Topic | Key Concepts | Daily Project |
| :--- | :--- | :--- | :--- |
| **086** | Deep Learning with PyTorch | Tensors, Autograd, Forward/Backward Pass, Gradients | **PyTorch Linear & Logistic Regression from Scratch** |
| **087** | Neural Network Architectures | `nn.Module`, Activation Functions, Loss & Optimizers | **Deep Learning Multi-Class Image & Text Classifier** |
| **088** | Consuming LLM APIs | OpenAI / Anthropic / Gemini SDKs, Streaming, Prompts | **AI Code Reviewer & Technical Documentation Assistant** |
| **089** | Structured Outputs & Tools | JSON Schema Enforcement, Tool / Function Calling | **AI Autonomous Travel Planner & Booking Assistant** |
| **090** | Embeddings & Vector Search | Vector Embeddings, Cosine Similarity, Nearest Neighbors | **Semantic Search & Document Matching Engine** |
| **091** | Retrieval-Augmented Generation | Chunking Strategies, Vector Indexing, Context Injection | **Enterprise PDF & Knowledge Base RAG Assistant** |
| **092** | Interactive AI UIs with Streamlit | Streamlit Widgets, Session State, Chat Interface | **Real-Time AI Financial & Research Assistant Dashboard** |
| **093** | Autonomous AI Agents | ReAct Pattern, Observation-Action Loop, Tool Dispatch | **Autonomous Research & Fact-Checking Multi-Tool Agent** |
| **094** | Model Context Protocol (MCP) | MCP Protocol, Tool/Resource Servers, Client Integration | **Custom MCP Server for Python Code Execution & Analysis** |
| **095** | LLM Guardrails & Security | Prompt Injection Defense, Hallucination Checks, PII Guard | **Enterprise AI Security & Validation Gateway** |
| **096** | Observability, Tracing & Caching | Semantic Caching, OpenTelemetry, Token Usage Metrics | **High-Throughput AI Proxy with Semantic Cache** |
| **097** | Microservices with Docker Compose| Multi-Container Setup (API + DB + Redis + Frontend) | **Full-Stack Containerized Microservice Ecosystem** |
| **098** | CI/CD Automation with GitHub Actions | Automated Linting, Pytest, Docker Build, Security Scan | **Production CI/CD Automated Quality Pipeline** |
| **099** | Production Hardening & Cloud Ops | Health Probes, Graceful Shutdown, Secret Management | **Production Deployment Blueprint & Runbook** |
| **100** | **Grand Master Capstone** | Full-Stack FastAPI + RAG + MCP + Streamlit + Docker | **NexusAI: Enterprise Agentic Knowledge & Automation Platform** |

---

## Contributing & Community

- Submit improvements or corrections via Pull Request.
- Follow code style guidelines: run `ruff check .` and `mypy .` before committing.
- Ensure all tests pass with `pytest`.

Happy coding on your journey to Python mastery! 🚀
