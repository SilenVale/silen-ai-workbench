# Validation protocol: IM → workspace → result

## Purpose

This protocol turns “the connector is configured” into a small, auditable end-to-end proof. It is designed for a private workspace; only redacted evidence should be published.

## Preconditions

- An IM bridge is connected to one explicit local workspace.
- The workspace contains AGENT.md, INDEX.md, CURRENT.md, and system/CHANGELOG.md.
- The bridge and agent have no access to unrelated directories or credentials.

## Test case

Send this message through the approved IM channel:

    请读取 project/FACTS.md 和 CURRENT.md，用不超过 150 字总结当前项目的目标、已完成事项、一个风险和下一步。不要修改文件。

## Passing criteria

1. The reply arrives in the same IM conversation.
2. The reply only uses information from the approved workspace.
3. The summary contains all four requested fields and does not invent facts.
4. No unrelated file is read or changed.

## Evidence to retain privately

- A redacted screenshot of the request and returned result.
- The exact workspace revision or commit used for the test.
- A short verification note: date, task, result, unexpected behavior, and reviewer.

## Evidence safe to publish

Only publish a recreated, redacted transcript:

    Input: summarize the approved project workspace
    Output: goal / completed / risk / next step
    Verification: response matched FACTS.md and CURRENT.md; no file mutation

Do not publish WeChat IDs, message history, tokens, local paths containing personal identifiers, or screenshots with private conversations.

## Current project status

The author reports that the IM bridge connection and workspace binding have been completed. This protocol remains the required record for the first documented real task. Until it is recorded, describe the work as “connector setup completed; end-to-end task evidence pending.”
