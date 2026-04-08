---
name: commit-message-writer
description: Use this skill when the user wants a commit message drafted from code changes, file diffs, or repository modifications, especially when they want the message to follow Conventional Commit / Angular-style rules. Trigger for requests such as "编写 commit message", "按规范写提交说明", "summarize my code changes into a commit message", or "根据改动生成提交信息".
---

# Commit Message Writer

## Overview

这个 skill 用来根据当前仓库的代码改动生成符合规范的 commit message。
默认遵循Angular 风格约定：`<type>(<scope>): <subject>`。

在这个 skill 中，优先执行 skill 自带脚本从真实的 Git 暂存区读取信息，而不是只根据用户口述猜测。

## Workflow

1. 读取暂存区上下文，优先使用 `python scripts/collect_staged_diff.py`。
2. 根据改动内容判断：
   `type`、可选的 `scope`、以及简短 `subject`。
3. 只有在下面情况出现时才补充 Body 或 Footer：
   `Body`：单行 header 不足以解释动机、影响或行为变化。
   `Footer`：存在 breaking change、关闭 issue、或是 revert 提交。
4. 输出最终 commit message，并简短说明为什么选择这个 `type`。

## Required Rules

生成时必须遵守这些规则：

- Header 格式为 `<type>(<scope>): <subject>`。
- `type` 只使用这 7 个值：`feat` `fix` `docs` `style` `refactor` `test` `chore`。
- `scope` 当影响范围明确时填写，比如模块名、目录名、包名、页面名。
- `subject` 不超过 50 个字符。
- `subject` 以动词开头，使用现在时。
- `subject` 结尾不加句号。
- 当需要 Body 时，说明“为什么改”和“与之前相比行为怎么变了”。
- 正文每行尽量控制在 72 个字符左右。
- 如有不兼容变更，Footer 使用 `BREAKING CHANGE:`。
- 如需关闭 issue，Footer 使用 `Closes #123` 这种格式。
- 如果是撤销提交，Header 以 `revert:` 开头，Body 固定写成 `This reverts commit <hash>.`

更详细的规范摘要见 [references/commit-message-spec.md](./references/commit-message-spec.md)。

## Type Selection

按下面的优先级判断 `type`：

- `feat`：新增用户可见能力、接口、命令、配置项或业务流程。
- `fix`：修复错误、异常、边界条件、兼容性问题或错误结果。
- `docs`：只改文档、注释、说明、示例文本。
- `style`：只改格式，不影响运行逻辑，比如空格、缩进、lint 自动整理。
- `refactor`：重构现有实现，不引入新功能，也不是修 bug。
- `test`：新增或调整测试，不改生产逻辑。
- `chore`：构建脚本、依赖、工具链、CI、辅助脚本或杂项维护。

如果一次暂存同时包含多类改动，选择“对发布说明最重要”的主类型；必要时在 Body 解释次要改动。

## Scope Heuristics

`scope` 不是必填。只有在范围足够清晰时才写：

- 单一包或模块：用包名、模块名、目录名。
- 单一页面或组件：用页面名、组件名、特性名。
- 多个不相关目录同时变更：省略 `scope`。
- 只改仓库级配置：可用 `repo`、`build`、`ci`，但仅在确实有助于理解时使用。

## Output Format

默认输出一个“推荐版本”，必要时附 1 到 2 个备选 header。

推荐输出格式：

```text
feat(parser): add staged diff summarizer

Explain why the staged diff now needs a stable summarizer.
Compare the new behavior with the previous manual workflow.
```

如果没有足够信息判断，不要硬编。应先说明缺少哪些上下文，然后继续读取：

- `git status --short`
- `git diff --staged --stat`
- `git diff --staged --name-only`
- `git diff --staged`

## Commands

在仓库根目录优先执行：

```powershell
python scripts/collect_staged_diff.py
```

如果脚本不可用，再手动执行：

```powershell
git status --short
git diff --staged --stat
git diff --staged --name-only
git diff --staged
```

## Response Style

给用户返回时：

- 先给出最终推荐的 commit message。
- 再用一句话解释 `type` 和 `scope` 的判断依据。
- 如果改动可被不同角度概括，可以额外给出最多 2 个备选 header。
- 不要输出空泛评价，比如“这个提交很好”。
- 不要把原始 diff 大段重复给用户。
