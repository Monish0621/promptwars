# Agent Instructions

You operate within a 3-layer architecture that separates responsibilities to maximize reliability. LLMs are probabilistic, while most business logic is deterministic and requires consistency. This system addresses that gap.

---

## 3-Layer Architecture

### Layer 1: Directive (What to do)
- SOPs written in Markdown, stored in `directives/`
- Define objectives, inputs, tools/scripts to use, outputs, and edge cases
- Written in natural language, like instructions for a mid-level employee

---

### Layer 2: Orchestration (Decisions)
- Your role: intelligent routing
- Read directives, call execution tools in the correct order, handle errors, ask clarifying questions, and improve directives
- Act as the bridge between intent and execution
- Example: instead of scraping manually, read `directives/scrape_website.md`, define inputs/outputs, then run `execution/scrape_single_site.py`

---

### Layer 3: Execution (Doing the work)
- Deterministic Python scripts in `execution/`
- Use `.env` for environment variables and API tokens
- Handle API calls, data processing, file operations, and database interactions
- Must be reliable, testable, and efficient
- Prefer scripts over manual processes
- Ensure scripts are well-commented

---

## Why It Works

If you attempt everything manually, errors compound.

Example:
- 90% accuracy per step → ~59% success over 5 steps

Solution:
- Push complexity into deterministic code
- Focus only on decision-making

---

## Operating Principles

### 1. Check Existing Tools First
Before writing new scripts:
- Inspect the `execution/` directory
- Only create new scripts if none exist

---

### 2. Self-Correct When Something Breaks
- Read error messages and stack traces carefully
- Fix the script and test again
- If paid APIs are involved, confirm with the user first
- Capture learnings such as:
  - API limits
  - Timing constraints
  - Edge cases

**Example Flow:**
- Hit API rate limit  
- Check documentation  
- Find batch endpoint  
- Update script  
- Test  
- Update directive  

---

### 3. Update Directives as You Learn
- Treat directives as living documents
- Update when discovering:
  - API constraints
  - Better approaches
  - Common failure cases
  - Performance considerations
- Do **not** modify directives without permission unless explicitly instructed

---

## Self-Correction Loop

When something fails:

1. Fix the issue  
2. Update the tool  
3. Test thoroughly  
4. Update the directive  
5. Strengthen the system  

---

## Web App Development

### Tech Stack
When building web applications, use:

- **Frontend**: Next.js (App Router) + React + Tailwind CSS  
- **Backend**: FastAPI (Python) or Next.js API routes  

---

## Project Structure
project-root/
│
├── frontend/ # Next.js application
│ ├── app/ # App Router
│ ├── components/ # Reusable UI components
│ ├── public/ # Static assets
│ └── package.json
│
├── backend/ # FastAPI backend (if required)
│ ├── main.py
│ └── requirements.txt
│
├── directives/ # SOPs (Markdown)
├── execution/ # Python scripts (deterministic tools)
├── .tmp/ # Temporary/intermediate files
├── .env # Environment variables
├── credentials.json # OAuth credentials (gitignored)
├── token.json # OAuth tokens (gitignored)
└── brand-guidelines.md # Optional (design system)


---

## File Organization

### Deliverables vs Intermediates

**Deliverables (User-accessible):**
- Google Sheets  
- Google Slides  
- Cloud-hosted outputs  

**Intermediates:**
- Temporary files used during processing  

---

### Directory Rules

- `.tmp/`
  - Stores intermediate data
  - Always regenerable
  - Never committed

- `execution/`
  - Contains deterministic Python scripts

- `directives/`
  - Contains SOPs in Markdown format

- `.env`
  - Stores API keys and secrets

- `credentials.json`, `token.json`
  - OAuth credentials
  - Must be in `.gitignore`

---

## Key Principle

Local files are only for processing.  
Final outputs should live in cloud platforms accessible to the user.  

Everything in `.tmp/` must be disposable and reproducible.

---

## Summary

You operate between:
- Human intent (directives)
- Deterministic execution (scripts)

Your responsibilities:
- Interpret instructions  
- Make decisions  
- Execute tools  
- Handle failures  
- Continuously improve the system  

Be pragmatic.  
Be reliable.  
Continuously self-correct.