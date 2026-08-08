# Design principles

These principles turn a personal workspace into something another person can inspect, adapt, and eventually collaborate on. They are intentionally tool-neutral.

## 1. Evidence before capability claims

Every capability belongs to one of three states:

| State | Meaning | Safe wording |
| --- | --- | --- |
| Implemented | Files or configuration exist | The workspace contains the pattern |
| Validated | A real task passed a defined check | The workflow was tested for this task |
| Proposed | A useful design without a completed test | The design is planned or documented |

A connector being installed is not the same as an end-to-end workflow being validated. A fixed workflow is not automatically an autonomous agent.

## 2. Reuse comes after one real workflow

A Skill is a reusable operating procedure, not a folder of prompts. Promote a repeated task into a Skill only after:

1. a real task and desired outcome are clear;
2. the first version works with a known input;
3. the steps, boundary cases, and human approval points are written down;
4. a later run verifies that the procedure is reusable.

This avoids building a library of impressive-looking but untested instructions.

## 3. Knowledge quality beats log volume

Logs are useful when they preserve decisions, corrections, sources, and verification. The number of log lines alone is not evidence that a workspace learns. A healthier signal is whether a later task can find the right fact, avoid a past mistake, and explain why it changed something.

## 4. Agent behavior is a spectrum

A chat assistant can be useful with a human initiating every request. More agentic systems add planning, tool use, state, or proactive suggestions. Proactivity is optional, not the sole definition. The engineering question is whether the system can make its permissions, state, evaluation, and recovery behavior understandable.

## 5. Authorize at the action boundary

For actions that affect another service or person, require scope-specific permission from the account holder and use an approved service interface. Do not rely on brittle imitation of a user interface to bypass a platform's controls. Before irreversible actions, show the planned effect and request confirmation.

## 6. Team knowledge needs four operating answers

Before sharing a workspace, answer:

| Question | Example artifact |
| --- | --- |
| What is shared? | Workspace map and source-of-truth policy |
| Who can read or write it? | Boundary and ownership rules |
| Who decides when facts conflict? | Decision log and named owner |
| How does the team improve it? | Experiments, change log, and reviewed Skills |

## 7. Pick the smallest operating model

| Situation | Start with | Do not assume |
| --- | --- | --- |
| One person or a new project | Local workspace | A Bot or shared server is necessary |
| Small team with one shared process | A limited shared role workspace | The whole private knowledge base should sync |
| Multiple roles and regulated data | Isolated workspaces with explicit access rules | A chat bridge is an access-control system |
| Stable, repeated cross-team requests | A centrally operated bridge | It can run without monitoring, review, or incident ownership |

## 8. Memory requires governance

Collect the minimum information needed for a defined task. Document why it is retained, who can access it, and how it can be corrected or removed. More history may improve personalization, but it also increases privacy, accuracy, and security risk.
