# Small-team pilot playbook

This playbook turns the workbench into a small, evidence-based pilot. It is intentionally narrow: prove one useful workflow before proposing a wider rollout.

## What a successful pilot proves

It proves that a named person can use an approved workspace to finish one repeated task with acceptable quality and less coordination effort. It does not prove that an agent is ready to access an entire company, automate decisions, or replace review.

## Choose one workflow

Pick a workflow that is repeated at least weekly, has a clear output, and can be tested with non-sensitive or redacted material.

| Candidate workflow | Why it is a good first pilot | Avoid it when |
| --- | --- | --- |
| Weekly project update and next-step brief | Clear source files, straightforward review, low risk | The team has no written facts or owner |
| Content research to publishable outline | Shows retrieval, synthesis, and human editorial review | Source licensing or client confidentiality is unclear |
| Internal project handoff | Tests routing, facts, decisions, and open questions | The handoff includes customer, HR, or financial data |
| Customer support or sales response draft | Can be valuable, but needs stricter review | It could send external messages or expose personal data |

For an unknown small team, start with a weekly project update. It creates an observable result without granting broad access or asking the team to change its whole process.

## Pilot structure

### 1. Scope the task with the owner

Use [the intake template](../templates/pilot/INTAKE.md). Agree on:

- one workflow and one accountable owner;
- the approved source folder or documents;
- what information must not enter the workspace;
- which actions remain draft-only and require human approval;
- the definition of a good output.

### 2. Establish a baseline

Before using the workbench, ask the owner to complete one task in their current way. Record elapsed time, handoffs, rework, and the reviewer’s quality judgment in [BASELINE.md](../templates/pilot/BASELINE.md). Do not invent a time-saving number.

### 3. Build a private pilot workspace

Copy the generic `templates/` folder into a separate private location. Add only the source material needed for the chosen workflow. Fill in FACTS, CURRENT, BOUNDARIES, and DECISIONS. Do not put partner material in this public repository.

### 4. Run three to five real tasks

For each run, use [TEST_CASES.md](../templates/pilot/TEST_CASES.md) to record the input, result, reviewer feedback, exceptions, and elapsed time. The agent may draft or organize; a human approves any external-facing, financial, contractual, or personal-data-sensitive action.

### 5. Review the evidence

At the end, compare the baseline and pilot runs on four questions:

1. Was the result factually grounded in the approved source?
2. Did the owner need fewer clarification loops or less manual assembly?
3. Did human review catch any critical error or unsafe behavior?
4. Would the owner voluntarily use it again for the same workflow?

The honest outcome may be “do not scale yet.” That is useful evidence: improve the workspace, narrow the task, or stop.

## Deliverables for the partner

- A private, bounded workspace for one workflow.
- A one-page operating guide: input, output, owner, source of truth, and review point.
- A redacted pilot review with evidence, limitations, and a recommended next step.

## What can be published afterward

Only publish an anonymized case study after the partner agrees. It should explain the workflow, constraints, test count, qualitative result, failure cases, and what remained human-reviewed. Never publish partner names, private documents, chat screenshots, identifiers, credentials, or unverified percentage claims.

## Suggested message to a potential pilot partner

> 我在做一个本地优先的 AI 协作工作台试点，不是给团队接一个万能机器人。想先选一个你们每周都会做、但需要反复整理和对齐的流程，用限定资料和人工确认跑 3–5 次真实任务。你会得到一个可追溯的工作区、试点记录和是否值得继续投入的建议；不需要提供账号密码、客户隐私或整库资料。若你愿意，我们先用 30 分钟选一个低风险流程，再决定是否开始。

