# StudentWrite

面向中国大学生的开源课程学习与写作技能

[English](README_EN.md) · [写作示例](examples/) · [评测](evals/)

StudentWrite 是一个 Agent Skill。它帮助本科生理解课程要求、整理教材、组织论证和修改草稿。简答直接覆盖知识点，论述靠具体情境说明原因和限制。写作默认采用清楚的现代汉语书面表达，也支持指定术语、正式语体、模板、字数和英文交付物。

| 任务 | 处理方式 |
| --- | --- |
| 名词解释、简答、比较、论述、案例 | 保留教材重点，按评分点组织，用理论解释情境 |
| 短评、小论文、心得、学习总结、课程演讲 | 聚焦核心问题，结合材料和真实学习记录 |
| 调查方案、实践及实验报告 | 区分计划、真实过程、数据、分析及局限 |
| 教材或课件整理、修改与缩写 | 核对给定资料，保留草稿的观点、事实和结构 |

以社区报修为例，空泛表述是“数字技术对提升社区治理效率具有重要意义”。更具体的写法是“居民上传照片和故障位置后，工作人员可以识别重复报修，居民也能看到处理进度。社区仍可保留电话受理，方便不熟悉智能手机的居民”。对照文字为原创示例，运行记录见[评测结果](evals/results/README.md)。

## 安装

**推荐：使用 Release 安装包。** 在 [v0.2.0 Release](https://github.com/Morris233/student-write/releases/tag/v0.2.0) 的 Assets（资源）中下载 `student-write-v0.2.0.zip`，不要选 GitHub 自动生成的 “Source code” 压缩包。解压后，把包括 `references/` 在内的完整 `student-write` 文件夹复制到下表所列的一个目录中。

也可克隆固定版本后安装：

```sh
git clone --branch v0.2.0 https://github.com/Morris233/student-write.git
cd student-write
```

将完整的 `student-write` 文件夹放入下表目录。项目级路径相对**要做课程任务的项目**，个人路径覆盖该用户的多个项目。目标路径下应直接看到 `student-write/SKILL.md`。

| 客户端 | 个人全局目录 | 项目级目录 | 显式调用 |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` | 输入 `$student-write` 或从 `/skills` 选择 |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | 输入 `/student-write` |

在克隆仓库的根目录执行一组命令。示例安装到 Codex 个人目录，使用 Claude Code 时将 `.agents` 改为 `.claude`。要安装到当前目标项目，可把目标变量改为该项目相应的绝对路径。

**Windows PowerShell**

```powershell
$skillRoot = Join-Path $env:USERPROFILE '.agents/skills'
New-Item -ItemType Directory -Force -Path $skillRoot | Out-Null
if (Test-Path (Join-Path $skillRoot 'student-write')) { throw 'student-write already exists' }
Copy-Item -LiteralPath 'skills/student-write' -Destination $skillRoot -Recurse
```

**macOS / Linux**

```sh
skill_root="$HOME/.agents/skills"
mkdir -p "$skill_root"
if [ ! -e "$skill_root/student-write" ]; then
  cp -R skills/student-write "$skill_root/"
else
  printf '%s\n' 'student-write already exists'
fi
```

**客户端安装。** 有内置 `$skill-installer` 的 Codex，可在会话中请求从 `https://github.com/Morris233/student-write/tree/v0.2.0/skills/student-write` 安装。文件夹安装同样由客户端原生发现。更新时先下载相应版本，将确认无自定义改动的已安装目录整体换成新版。卸载时移除所选作用域里的 `student-write` 目录。必要时重启客户端刷新列表。 [Codex Skills 文档](https://learn.chatgpt.com/docs/build-skills) · [Claude Code 安装位置](https://code.claude.com/docs/en/skills#choose-where-skills-load)

**作为普通提示词。** 没有原生 Skill 功能时，可以把 [SKILL.md](skills/student-write/SKILL.md) 和当前任务所需的参考文件提供给模型。此方式依靠手动传入资料。

**GitHub CLI 快速安装（可选）。** 如果已装新版 GitHub CLI，在目标课程项目的 Git 仓库根目录运行（此前在 GitHub CLI 2.106.0 上验证了同样的安装方式；旧版请用 ZIP）：

```sh
gh skill install Morris233/student-write student-write@v0.2.0 --agent codex --scope project
```

**在 Codex 中检查。** 如果是项目级安装，请打开安装时选定的课程项目。看到 `student-write/SKILL.md` 只说明文件已放到目标目录；接着选择或显式调用 `$student-write`，检查 Codex 能否发现该技能。能看到技能不代表 Codex 已实际打开 `SKILL.md` 或读到 `references/` 中的资料；需要依照资料作答时，请另行确认实际读取情况。

## 使用

- **显式调用。** 在 Codex 中输入“`$student-write` 用一个自然段回答这道社会学简答题，只按我上传的课件作答”。
- **自动匹配。** 直接说“这是一道管理学案例分析题，按老师的两问回答，重点解释项目组为什么重复分工”。客户端会按描述判断是否加载。软件开发、纯数学计算、商务文书和非课程翻译通常属于其他任务。
- **使用附件。** 可以提供题目截图、教材页、课件、PDF、Word 或笔记。读入能力取决于客户端。上传多批时可先说“等我传完再整理”。
- **修改草稿。** 可以说“只润色语句，保留我的观点、数据和单段结构，正文不超过 220 个汉字”。

### 多问作业和长报告

仍然只需调用一次 `$student-write`。简单题直接回答。多问或跨资料任务按[分阶段写作](skills/student-write/references/staged-writing.md)逐问找依据、写作、核对，默认只给需要的内容。可以指定从哪一步开始或停在哪里。

- **分题作答**　“三道题分别编号，每题 120 到 160 个汉字。只按教材回答，标印刷页码。缺页的题标出来，其他题先完成。” [查看限字案例](examples/multi-part.md)
- **局部修改**　“以更正表为准，只改结果段。摘要或结论如果还有旧数字，指出位置，先别改。”
- **跨轮续写**　“先给提纲，列清各节依据和待补材料，留一份下次可用的进度记录。” 默认在对话中交接。需要保存文件时请指定位置，实际读写取决于客户端。

可选的字数工具支持逐题检查。把各题正文写入 UTF-8 纯文本，题与题之间用一行 `---` 分隔。在安装目录运行以下命令。

```sh
python scripts/count_chinese_text.py answers.txt --sections --expect 3 --min 120 --max 160 --json
```

每题单独判断是否在范围内，空题或题数不符也会提示。若要计入标点，可加 `--metric non_whitespace`。工具只检查文本长度和分段，评分点和纸面容量还要单独核对。

## 兼容性、测试与边界

| 环境 | 已验证范围与局限 |
| --- | --- |
| Agent Skills 格式 | 通过参考验证器和 skill-creator 结构验证 |
| Codex CLI | Windows 测试范围及实际触发证据见[评测结果](evals/results/README.md) |
| Claude Code | 已按官方路径编写安装说明，待客户端实测 |
| ChatGPT Skills、其他宿主 | 原生安装和行为尚未确认 |

结构 CI 检查格式、链接、用例和脚本。真实 A/B 样本及剩余用例状态另见[评测结果](evals/results/README.md)。核心目录无需额外服务或 Python。可选[字数脚本](skills/student-write/scripts/count_chinese_text.py)处理 UTF-8 纯文本，统计方式见[篇幅说明](skills/student-write/references/length-control.md)。

Skill 本身不采集数据。宿主处理文件、模型调用及数据管理的方式以该客户端为准。遵循课程对辅助工具的规定。文献、调查、实验与个人经历需要真实依据。遇到资料缺失时可获得模板、分析方法或标明是演示的内容。

## 目录

- [skills/student-write](skills/student-write/) · 安装目录，含 [SKILL.md](skills/student-write/SKILL.md)、八份参考及可选脚本
- [examples](examples/) · 八组原创写作示例
- [evals](evals/) · 42 条合成用例、评分标准及模型评测记录
- [tests](tests/) 与 [.github](.github/) · 结构检查、CI 及贡献模板

## 贡献与路线图

欢迎补充原创示例、题型、学科经验、测试与安装反馈。提交前参阅[贡献指南](CONTRIBUTING.md)。

v0.2.0 增加分阶段写作与分题检查。后续计划继续验证客户端实际加载、扩大对照评测，并探索可选课程配置。详见[更新日志](CHANGELOG.md)。

采用 [MIT License](LICENSE)。

## 官方资料

[Agent Skills](https://agentskills.io/) · [Specification](https://agentskills.io/specification) · [Codex and ChatGPT skills](https://learn.chatgpt.com/docs/build-skills) · [OpenAI skill catalog](https://github.com/openai/skills) · [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [GitHub CLI](https://cli.github.com/manual/)
