# 评测 / Evaluations

[用例](cases.json)有 42 条，包含正向、显式调用和负向任务。题目与材料为原创或合成数据。执行时仅发送 `prompt` 和 `context` 所载任务材料，保留其他字段用于评审。

The 42 [cases](cases.json) cover implicit and explicit activation, as well as unrelated tasks. Send the task and its material to the model. Hold back the expected behaviors and rubric until grading.

SW-35 至 SW-42 专门检查多问篇幅、页码定位、数据更正、局部修改、缺页、手写版面、续写和限制冲突。请把逐题计数与语义评审分开。题数吻合也可能漏答其中一项要求。

SW-35 through SW-42 cover per-answer limits, source locations, corrections, scoped edits, missing pages, handwriting constraints, handoffs and conflicting limits. Grade content separately from length.

## A/B 对照 / Paired comparison

1. 使用同一版本客户端、同一模型、权限、课程材料和提示词。每次开新会话。A 组不安装 StudentWrite，B 组把核心目录安装在客户端项目级路径。两组都检查是否存在其他同名 Skill。
2. 隐式题不用 Skill 名称。显式题在 B 组用宿主可验证的命令、选择器或标记。若采用同一文本标记，A 组保留该标记以便重放，并在比较中说明 A 组没有安装该 Skill。真实附件能力须另用合成附件实测，转录件只能验证文本推理。
3. 逐次保存输入、最终输出、模型标识、客户端版本、日期、环境、加载证据、量表评分和严重错误。程序读取 Skill 文件或客户端激活事件可作为证据。模型自称用了某 Skill、答案风格相似以及安装目录存在均不证明加载。看不到证据时记为“未观察到”。负向题也评估正常任务是否完成。
4. 按[评分标准](rubric.md)独立核对答案，优先用字数、单位、分问及给定来源做可重复检查。人工审阅依据、信息密度、自然度和限制。保留失败与不确定性，报告所测样本和局限。

Start fresh paired sessions with identical instructions, sources, client, permissions, and model. Use the documented explicit invocation mechanism for the explicit fixture. Inspect host activation or file access evidence if available. Log missing visibility as unknown. Keep the raw trace locally, grade the answer separately, and record failed cases and limits in [results](results/README.md).

## Codex CLI

在已登录的客户端使用可用模型标识。默认执行全部用例，可用 `--ids` 缩小范围。运行器为每条试验创建隔离的项目目录，B 组按项目级路径安装副本。它保存输入、JSONL 和退出状态，触发判定与评分仍由评审处理。

With an authenticated Codex CLI, replace the model identifier with a model available to that account. Omit `--ids` to run the full suite. The runner captures raw data and leaves activation and scoring for manual review.

```sh
python -X utf8 evals/run_codex.py --model AVAILABLE_MODEL --ids SW-07 SW-22 SW-24 SW-29 --output evals/artifacts/pilot
```

该脚本用于开发评测，调用宿主模型，受账号权限和使用额度影响。普通安装与静态 CI 不运行此脚本。不要提交完整原始日志。

The development runner uses the host model and account allowance. Installation and static CI do not run it. Review output for personal data and publish only sanitized evidence.
