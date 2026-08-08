# Architecture

## Design question

How can a local AI agent be useful for ongoing work without receiving an unbounded view of a person's files or turning chat messages into the only record of truth?

## Layers

    Request layer
    Local terminal or approved IM bridge
                     ↓
    Workspace contract
    AGENT.md · BOUNDARIES.md · SOURCE_OF_TRUTH.md
                     ↓
    Context routing
    INDEX.md → CURRENT.md → relevant project facts
                     ↓
    Execution and human control
    Draft · allowed tools · confirmation for high-impact actions
                     ↓
    Durable record
    CHANGELOG.md · decisions · output files

## Key decisions

### Files are the source of truth

The chat channel carries a request and a result. Project facts, decisions, and changes live in the workspace, where they can be reviewed and versioned.

### Context is routed, not dumped

The agent should not load every document at startup. AGENT.md identifies the contract, INDEX.md maps the workspace, and task-specific files provide detail only when needed.

### One bridge maps to one approved workspace

An IM bridge should be attached to a clearly defined directory. It must not receive implicit access to a home directory, a repository root containing unrelated work, or secrets.

### Write operations leave a reason

The minimum useful audit record answers: what changed, why, who or what changed it, which files were affected, and whether a human verified it.

### High-impact actions stop for confirmation

Deletion, external publishing, credential changes, and permission changes require an explicit human decision. The agent may prepare a draft, not silently perform the action.

## What this is not

This template does not itself prove autonomous planning, long-term memory, multi-agent orchestration, or enterprise readiness. Those capabilities require separate implementation and evaluation evidence.
