# 评测记录 / Evaluation results

[公开用例](../cases.json)与[评审量表](../rubric.md)用于模型评测。结构测试与模型评测独立报告。人工演示位于 [examples](../../examples/)。

Behavioral results describe the tested client, model, prompts, observed activation, and failure cases. Structural validation is tracked separately. The authored examples live in [examples](../../examples/).

## v0.2.0 · 2026-12-20

在 Windows 的 Codex CLI 0.179.0-alpha.5.1 使用仓库运行器请求 gpt-6.2-sol 测试 SW-35、SW-37、SW-39。六次原生 A/B 调用均在应用服务初始化时遇到权限错误。另用独立的可写配置目录重试 SW-35 两组，因未登录停止。没有模型答文或加载证据，不能报告自动触发率或质量提升。其余用例本版未做原生试跑。

另在编写环境中读取新版入口和参考，依下列文本进行非盲走查。编写者已知评审条件，示范答文仅用于检查规则能否落实。SW-35 按正文逐题运行字数工具。SW-37 和 SW-39 分别核对数字与材料缺口。

- SW-35 ① 阅览室每周到访量增加了二十人次，增幅为百分之二十五。② 考试周也可能增加自习需求，不能将增量全归于延时开放。③ 可比较延时开放前后两个非考试周的到访量。
- SW-37 摘要：合格率为90%。结果：50件中45件合格。结论：合格率为90%，尚未达标。附注：复核采用双人登记。
- SW-39 ① 错峰借用是把器材借用需求分散到不同时间段。② 目前缺少附表，无法确认两个预约时段，请补充附表。

Six native CLI trials failed during initialization. Both isolated retries stopped before inference because the new profile was signed out. The three non-blind walkthroughs above are worked examples, with counting and manual checks only. No claim of native activation, comparative performance or coverage of all 42 cases is made.

## v0.1.1 · 2026-12-03

使用自编用例进行了小规模提示词级复核。模型通过对话收到新版规则摘要，未通过原生 Skill 加载。SW-03 保留测量、比较、调节三个环节，未补写下一轮；SW-16 正确计算温差并说明单次试验限制，未把未知介质写成水；SW-29 按普通 Python 编程任务作答，四条函数断言通过。单次试跑不能证明稳定提升或原生自动触发。

另尝试用仓库运行器在隔离项目中原生运行上述三例的 A/B 两组。六次运行均在 Codex app-server 初始化时因只读文件系统中止，无模型输出和加载轨迹。

A small prompt-level smoke test used a manually supplied summary of the revised guidance, not native loading. SW-03 did not add another feedback cycle; SW-16 did not identify the unspecified substance as water; SW-29 returned ordinary Python code and passed four assertions. All six native A/B attempts stopped during app-server initialization on a read-only filesystem, before any model output. These results do not establish repeatable improvement or native triggering.

## v0.1.0 · 2026-12-01

在 Windows 上使用 Codex CLI `0.171.0-alpha.13.2`、`gpt-6.2-sol` 和只读权限。对 10 条用例做原生 A/B 试跑。A 组无 Skill，B 组将副本安装到隔离项目的 `.agents/skills/student-write/`。另有 7 条在原 A 项目中预载说明的 C 组和 1 次 App Server 显式调用复核。[可公开的答文、量表分数和触发观察](v0.1.0-pilot.json)

- **发现与读入。** App Server `skills/list` 在隔离项目中发现 A 组 0 份、B 组 1 份 StudentWrite。B 组有 7 条尝试读取 Skill 时被本机策略拦截，其余 3 条无打开文件的可确认轨迹。原生显式复核中，宿主接受了明确的 Skill 输入并返回三条英文提纲，`SKILL.md` 和相应参考文件的读取均因应用运行时服务不可用而失败。原生完整加载及隐式触发仍待验证。
- **答文。** 在三个组的 SW-22 中，正文分别为 136、128、134 个汉字，均在 120–160 的要求内。SW-07 保留了摘录的三个过程。SW-24 没有把虚构数据写成事实。SW-29 直接给出代码，未观察到 Skill 读取。SW-16 的 B、C 组都把题干未指定的杯中物质写成了水。公开记录保留这些偏差。
- **范围。** 单一模型每个组合只跑一次，量表由项目作者评审，24 条用例尚未运行。此次使用自编文本与转录件，未测试照片、PPT、PDF、Word 的原生读取，也未测试 Claude Code 或其他宿主。样本不足以估计触发准确率或通用质量提升。

以[用例](../cases.json)中的 `prompt`、空行、`任务材料：` 和 `context` 重建 A、B 的输入。显式案例首行加 `$student-write`。C 组复用相应 A 组的项目和任务输入，先传入“以下是预先载入的 StudentWrite 技能说明。仅在与任务相关时应用。”，然后贴入完整 `SKILL.md` 和 JSON 所列参考。各部分用空行隔开，任务前加单独一行 `---`。其余模型与运行设置相同。评审使用最终答文，保留加载异常和行为偏差。原始日志含环境路径，未公开。

The pilot ran 10 native A/B pairs and seven supplemental trials with Skill instructions supplied in context. The App Server discovered the package and accepted a typed explicit invocation. Native reads failed in the tested environment, so full native loading and automatic activation remain unverified. No critical integrity failures were observed in the sampled answers. In SW-16, both B and C inferred that the glasses contained water, although the fixture did not specify the substance. This single-model, single-run sample leaves 24 cases, native attachment handling, and other clients untested.
