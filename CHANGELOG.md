# 更新日志 / Changelog

## v0.1.1

- 仅按材料作答时，保留已明确的对象与物质；未明确时使用中性称呼，不凭常识补写细节。补充 SW-03、SW-16 和 SW-20 的回归评测要求。
- 更新中英文安装说明：优先使用 Release 核心 ZIP，补全克隆步骤，并区分文件到位、Codex 发现技能和实际读取资料。

- When the task is source-only, preserve stated identities and use neutral terms for unidentified entities or materials. Do not fill gaps with common assumptions. Strengthens the SW-03, SW-16, and SW-20 regression criteria.
- Clarifies ZIP and clone installation in both languages and separates file placement, Codex discovery, and actual file access.

## v0.1.0

- 发布中文本科课程写作 Skill，涵盖题型适配、资料依据、自然表达、草稿修改及学术诚信。
- 提供 7 组原创示例、34 条合成用例、[评测指南](evals/README.md)、可选 UTF-8 字数工具及跨平台结构检查。
- 初始版本适合本地试用。实测范围与局限见[评测记录](evals/results/README.md)。

- Initial Skill for Chinese undergraduate coursework, with task-specific writing, source grounding, revision, and academic integrity guidance.
- Includes seven authored examples, 34 synthetic cases, an [evaluation guide](evals/README.md), optional UTF-8 text counting, and cross-platform structural checks.
- Initial release for local use. See [evaluation results](evals/results/README.md) for observed coverage and limitations.
