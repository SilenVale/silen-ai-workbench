# Silen AI Workbench

> A local-first, auditable workspace that helps an AI agent use the right context, follow explicit boundaries, and return useful results through an IM bridge.

[中文](#中文说明) · [Architecture](docs/architecture.md) · [Design principles](docs/design-principles.md) · [Pilot playbook](docs/small-team-pilot.md) · [Validation](docs/validation.md) · [Publishing checklist](docs/publishing-checklist.md)

## Why this exists

An empty chat has no durable understanding of a person, project, or decision history. This project is a small, inspectable pattern for turning scattered notes into a working environment:

- **Context is deliberate.** The agent starts from a concise operating brief, then reads only files relevant to the task.
- **Actions are bounded.** Each workspace documents what the agent may read, write, or escalate to a human.
- **Work is reviewable.** Meaningful changes are recorded with their reason and impact.
- **Chat is an entry point, not the database.** An IM bridge can route a request to one approved workspace while files remain the source of truth.

This is a documentation-first project. It is not a hosted SaaS product, does not ship a general-purpose chatbot, and does not include any private knowledge base or chat history.

## Small-team pilot

The repository can also serve as the public, generic base for a small-team pilot. A pilot is not “give an AI access to everything.” It is a short, bounded test of one repeated workflow with a named owner, approved source files, and a measurable before/after.

Start with [the pilot playbook](docs/small-team-pilot.md). Keep the partner’s real materials, credentials, and evidence in a separate private workspace; publish only generic templates and fully anonymized lessons learned here.

## What is included

    templates/                 # Minimal generic workspace template
      AGENT.md                 # Startup contract for an AI coding agent
      INDEX.md                 # Routing map instead of loading everything
      CURRENT.md               # Short-lived priority context
      SOURCE_OF_TRUTH.md       # Conflict-resolution rules
      system/                  # Boundaries and a change log
      project/                 # Facts, decisions, and open questions
    examples/experience-card/  # Sanitized fictional project
    docs/                      # Architecture, validation, publishing notes
    scripts/                   # Local pre-publication safety check

## The core loop

    Task from a user or IM bridge
              ↓
    Read AGENT.md → INDEX.md → task-relevant facts
              ↓
    Plan within the workspace boundary
              ↓
    Execute or prepare a draft for human confirmation
              ↓
    Write a concise change record
              ↓
    Return result and the files changed

The design separates a repeatable **workflow** from an autonomous **agent**. A workflow may be fixed and deterministic; an agent claim is only justified when the system can explain its context, tool permissions, state, approval points, and failure handling.

## Quick start

1. Copy the templates directory to a new folder outside this repository.
2. Replace every placeholder with facts about one real task or project.
3. Write clear read and write boundaries in system/BOUNDARIES.md.
4. Add one real task to CURRENT.md, then have your preferred local AI agent complete it.
5. Record what happened in system/CHANGELOG.md.

Do not place API keys, tokens, customer data, personal conversations, or your entire private knowledge base in this repository.

## IM bridge validation

The author has connected a local agent workspace to WeChat through an external IM bridge. The bridge configuration and credentials are deliberately excluded. Before claiming the integration as a completed end-to-end use case, run and document the redacted validation in [docs/validation.md](docs/validation.md).

## Scope and non-goals

- No bundled proprietary course material, third-party Skill packs, prompts, templates, or commercial connector code.
- No promise that a connector can read all chat history or safely automate arbitrary computer actions.
- No enterprise deployment claim: team rollout requires real users, access controls, operational ownership, and security review.

## License

Original files in this repository are available under the [MIT License](LICENSE). External tools remain subject to their own terms and licenses.

---

## 中文说明

这是一个本地优先的 AI 协作工作台模板：让 Agent 在明确上下文、权限边界和操作日志下完成任务，并可选地通过微信、飞书等 IM 入口接收请求、返回结果。

重点不是做一个万能聊天机器人，而是解决三个实际问题：

1. Agent 每次开始工作时，如何快速知道该读什么、不能碰什么；
2. 项目事实、当前任务、协作规则和历史决策如何不互相混淆；
3. 当任务来自聊天软件时，如何让聊天只是入口，而不是私密资料和项目事实的唯一存放地。

本仓库只提供原创的通用模板、示例和验证方法。它不包含作者的私人知识库、微信记录、任何密钥、课程原文、第三方 Skill 包或外部连接器配置。

### 小团队试点

这个仓库也可以作为给真实小团队做试点的公开底座。试点不是“把 AI 接进所有资料”，而是选定一个高频、低风险、可验收的流程，在明确负责人、资料范围和人工确认点的前提下跑 3–5 个真实任务，并比较前后耗时、质量和风险。

真实合作方的资料、凭证、聊天记录与测试证据必须放在独立私有工作区；公开仓库只保留通用模板和彻底匿名化的复盘。具体步骤见 [小团队试点手册](docs/small-team-pilot.md)。

### 面试介绍

我把个人项目管理和 AI 协作拆成一个本地工作台：通过启动契约、索引、事实优先级、任务上下文和日志，让 Agent 能在受限目录里完成具体任务；同时设计了 IM 到指定工作区、Agent 再到结果回传的链路。重点不是让 AI 什么都能做，而是让它在可追溯、可确认、不过度授权的条件下完成真实工作。

只有在完成并留存真实测试证据后，再补充“已通过微信完成端到端任务验证”。
