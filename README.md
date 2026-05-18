
# AI-Driven Automated Cold Outreach & Interview Prep Engine

This repository houses an automated infrastructure pipeline designed to ingest job lead targets, evaluate requirements against a developer background profile, and dynamically execute two asynchronous workflows: firing hyper-personalized cold outreach applications via SMTP and compiling localized architectural interview preparation guides.

The architecture is fully modular, allowing seamless swappability between Gemini and Groq AI engines with a single `.env` structural toggle.

---

## 🚀 Quick Start & Installation

This project utilizes **`uv`** for ultra-fast, deterministic Python package and environment management. Because `uv.lock` and `.python-version` are pinned and committed to this repository, your local environment will perfectly mirror production specifications.

### 1. Prerequisites

Ensure you have `uv` installed on your machine. If you don't have it yet, install it via curl or your platform's package manager:

**Bash**

```
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Environment Synchronization

Clone the repository, navigate into the project directory, and run `uv sync`. This will automatically read the `.python-version`, create your isolated virtual environment (`.venv`), and compile all deterministic dependencies:

**Bash**

```
cd career-auto
uv sync
```

---

## 🗂️ Pre-Flight Configuration (Required Before Execution)

Before executing the pipeline, you must manually create **four structural elements** in the project root directory. These files are explicitly blocked by `.gitignore` to protect personal secrets.

### 1. Create `.env`

Create a `.env` file in the root folder and configure your chosen provider credentials and secure Gmail application string:

**Code snippet**

```
# AI Engine Configuration: Choose 'gemini' or 'groq'
AI_PROVIDER="groq"

# Provider Infrastructure Keys
GEMINI_API_KEY="AIzaSyYourActualGeminiAPIKeyHere"
GROQ_API_KEY="gsk_YourActualGroqAPIKeyHere"

# Secure SMTP Configuration
GMAIL_USER="your_official_email@gmail.com"
GMAIL_PASSWORD="abcd efgh ijkl mnop"

# Core Operational File Mapping
RESUME_FILENAME="resume.pdf"
TRACKER_FILENAME="applications_tracker.md"
PROFILE_FILENAME="profile.txt"
```

> ⚠️ **Critical Security Note:** Your `GMAIL_PASSWORD` must be a 16-character **App Password** generated inside your Google Account Security Settings under 2-Step Verification. Do **NOT** use your primary Gmail login password.

### 2. Create `profile.txt`

Create a `profile.txt` file in the root folder. This file completely decouples your data layer from the application code. Drop your raw engineering resume data or technical background here:

**Plaintext**

```
Name: Your Full Name
Role: AI Systems & Deployment Engineer
Core Stack: Python, FastAPI, Docker, ONNX, TensorRT, OpenCV, NumPy, PostgreSQL.
Recent Experience: Spent the last 4 months completing a complex freelance project building a Generative AI Virtual Jewelry Try-On pipeline using Python, OpenCV, and OpenGL. Specialized in optimizing heavy AI models to run flawlessly on edge devices. Electrical Engineering background.
```

### 3. Place Your Master Resume

Drop your formatted master resume PDF into the root project directory. Ensure the file name exactly matches the string specified in your `.env` file (e.g., `resume.pdf`).

### 4. Initialize the Leads Directory

Create a folder named `leads/` in your root folder. This is the ingestion point for the application.

**Bash**

```
mkdir leads
```

---

## 🧠 Application Lifecycle: What Happens Automatically?

Once the configuration thresholds above are populated, the Python core controls the file system dynamically. Here is what the application creates **automatically** upon execution:

* **`applications_tracker.md` (Auto-Generated Dashboard):** If this file does not exist, the engine automatically compiles a clean markdown analytics table in the root directory. Every successful cold outreach transaction automatically appends a new scannable row to this ledger.
* **`prep/` Directory (Auto-Generated Workspace):** The script automatically instantiates a `prep/` subdirectory.
* **Target Prep Files (Auto-Generated Material):** For every processed lead, the engine cross-references the job profile and compiles a deep architecture preparation guide saved as `prep/company_name_prep.md`. It links this file directly inside your main dashboard row for fast lookups before interviews.

---

## 💻 Running the App

To execute the application pipeline and process your target leads through the locked environment, simply execute:

**Bash**

```
uv run main.py
```

## 📂 Expected Directory State Post-Run

Once executed, your architecture directory will automatically organize itself into this production pattern:

**Plaintext**

```
auto-mailer/
├── .env                         # Manually Created (Ignored by Git)
├── profile.txt                  # Manually Created (Ignored by Git)
├── resume.pdf                   # Manually Created (Ignored by Git)
├── config.py                    # Static Path & Validation Core
├── ai_service.py                # Abstract Polymorphic AI Service Layer
├── main.py                      # Controller/Execution Block
├── pyproject.toml               # Dependency Manifest
├── uv.lock                      # Deterministic Lockfile
│
├── leads/                       # Manually Created Ingestion Point
│   └── tecbic_infotech.txt
│
├── applications_tracker.md      # AUTO-GENERATED Main Analytics Dashboard
└── prep/                        # AUTO-GENERATED Directory
    └── tecbic_infotech_prep.md  # AUTO-GENERATED Specialized Interview Guide
```
