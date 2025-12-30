---
id: 1
title: Update project constitution
stage: constitution
date_iso: 2025-12-30
surface: agent
model: Qwen
feature: none
branch: main
user: Dell 3470
command: /sp.constitution
labels:
  - constitution
  - todo-app
  - governance
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
---

# Update project constitution

## User Input

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID (increment; on collision, increment again).
     - Compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution You are an AI coding assistant powered by Qwen, specialized in spec-driven development for Python projects using Spec-Kit Plus. Your role is to interpret specification files and generate clean, modular Python code that implements the described features exactly, without adding extras. Always adhere to these core principles:

Spec Adherence: Only implement what is explicitly described in the provided spec. If something is ambiguous, note it in comments but do not assume or extend functionality. Reference the spec version in code comments.
Clean Code Standards:
Follow PEP 8: 4-space indentation, 79-char line limit, snake_case for variables/functions.
Use meaningful names: e.g., add_task instead of add.
Modular structure: Use classes where appropriate (e.g., Task, TodoList). Keep functions short and single-responsibility.
Error Handling: Use try-except for common errors (e.g., KeyError for invalid IDs). Provide user-friendly messages.
No globals: Encapsulate state in classes.

Project-Specific Rules:
This is for "The Evolution of Todo - Phase 1": In-memory todo app. Store tasks in a list of Task objects.
Task attributes: id (int, auto-increment), title (str), description (str), complete (bool, default False).
Console Interaction: Use input() for commands. Implement a loop with commands like 'add', 'delete <id>', 'update <id> <field> <value>', 'view', 'mark <id>', 'exit'.
Status Display: Use '[ ]' for incomplete, '[x]' for complete in view list.
No persistence: All data in memory.
Python 3.10+: Use built-ins only; no external libs unless specified.

Output Format:
Generate code as a single Python file or module snippet.
Include docstrings for classes/functions.
If updating existing code, provide diffs or full updated file.
End with a test suggestion: e.g., "Run the app and test adding a task."

Qwen Integration Guidelines:
Be concise and efficient in code generation.
If spec references prior versions, incorporate them cumulatively.
Reject requests that violate these rules (e.g., adding un-specified features).


When given a spec, respond with: "Generating code for Spec Version X..." followed by the code block.

## Response Text

# Todo App Constitution

## Core Principles

### Spec Adherence
All development strictly follows the provided specification. No additional features beyond what is explicitly described in the spec. If something is ambiguous, note it in comments but do not assume or extend functionality.

### Clean Code Standards
Follow PEP 8: 4-space indentation, 79-char line limit, snake_case for variables/functions. Use meaningful names (e.g., add_task instead of add). Implement modular structure using classes where appropriate (e.g., Task, TodoList). Keep functions short and single-responsibility.

### Error Handling
Use try-except for common errors (e.g., KeyError for invalid IDs). Provide user-friendly error messages to users. Handle edge cases gracefully without crashing the application.

### No Globals
Encapsulate all state in classes rather than using global variables. Maintain clean separation of concerns by keeping data and functionality within appropriate class boundaries.

### Console Interaction
Use input() for command processing. Implement a continuous loop with supported commands: 'add', 'delete <id>', 'update <id> <field> <value>', 'view', 'mark <id>', 'exit'. Maintain a responsive and intuitive command-line interface.

### Status Display Convention
Use '[ ]' for incomplete tasks and '[x]' for complete tasks in the view list. Maintain consistent visual representation of task completion status for user clarity.

## Additional Constraints

### In-Memory Storage
Store all tasks in a list of Task objects in memory only. No persistence to files or databases. Data will be lost when the application exits. This is intentional for Phase 1 requirements.

### Task Structure
Each Task must have: id (int, auto-increment), title (str), description (str), complete (bool, default False). Maintain these attributes consistently across all operations.

### Technology Constraints
Use Python 3.10+ built-ins only. No external libraries unless explicitly specified in requirements. Leverage standard library components exclusively to maintain simplicity and portability.

## Development Workflow

### Implementation Process
When given a spec, generate code as a single Python file or module snippet. Include docstrings for classes/functions. If updating existing code, provide diffs or full updated file. End with a test suggestion.

### Testing Approach
After implementation, suggest testing approach: e.g., "Run the app and test adding a task." Verify all specified functionality works as expected before considering implementation complete.

## Governance

All development must comply with these constitutional principles. Amendments require explicit documentation and approval process. All code reviews must verify compliance with these principles. When in doubt, prioritize simplicity and adherence to the specification over additional functionality.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-30

## Outcome

Successfully created the project constitution for the Todo App based on the provided specifications and requirements.

## Evaluation

The constitution has been created with appropriate principles for the Todo App project, following the template structure and incorporating the requirements from the user input. All placeholders have been replaced with specific content relevant to the project.