# StudentWrite 开发约定 / Maintainer guide

StudentWrite 是面向中国本科生的指令型课程写作 Skill。核心入口位于 `skills/student-write/SKILL.md`，以 Agent Skills 规范为准。宿主规则与适用课程要求优先，写作规范只提供可调整的默认。

- 安装目录须独立运行。入口只保留共用流程、核心边界及引用路由。题型、资料、文体和学科差异放在对应 reference，避免同一规则反复出现。修改前检查是否与例外条件或其他 reference 冲突。
- 维护原创示例和合成用例。严禁提交私密信息、凭证、未获授权的教材或私人作业。人工示例、结构验证和模型评测分开记录。保留实际失败，给出可验证记录。
- 核心指令无需网络、额外服务或 Python。可选辅助脚本使用 Python 标准库。改变安装方式、覆盖范围或行为说明时同步更新两个 README。评测、贡献和发布说明按实际变更更新。
- 修改后运行 Agent Skills 参考验证器和 `python -X utf8 -m unittest discover -s tests -v`。行为变更时用对应类型的真实评测检查，并如实记录尚未运行的项。提交用英文 Conventional Commits，只提交与本项目相关的文件。

Keep the installed directory self-contained and the entrypoint short. Put conditional guidance in the matching reference and check for conflicts. Use original or synthetic fixtures, protect private data and rights, and report only observed results. Keep both READMEs in sync and use English Conventional Commits. See [contributing](CONTRIBUTING.md) for test commands.
