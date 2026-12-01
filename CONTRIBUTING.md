# 贡献 / Contributing

欢迎补充课程写作规则、题型、学科例子、合成评测、真实运行结果、安装文档和错误修复。新增规则请给一个明确场景、它改善的结果和必要例外。个人习惯可以写成可选偏好。示例与用例必须为原创、合成或明确获授权的可公开材料。提交前移除凭证、私人信息和未授权的教材、课件与作业。保持真实的数据、个人经历和评测记录，排除检测对抗内容。

Contributions can cover guidance, question types, disciplinary examples, evaluation cases, observed results, installation docs, and fixes. Explain the scenario and outcome, and preserve appropriate exceptions. Use original, synthetic, or explicitly permitted material. Omit credentials and private or unauthorized coursework. Report observed results accurately and keep instructions focused on writing quality.

## 验证 / Checks

开发验证建议使用 Python 3.12 或更新版本。核心 Skill 不需要安装 Python。

Python 3.12 or later is recommended for repository checks. The Skill itself needs no Python installation.

```sh
python -m pip install skills-ref==0.1.1
python -X utf8 -m skills_ref.cli validate skills/student-write
python -X utf8 -m unittest discover -s tests -v
```

提交 PR 时附上实际运行的检查，更新受影响的中英文 README。行为结果应包含客户端、模型、案例、触发证据和输出。公开前检查轨迹，原始日志默认留在本地。

In your PR, list the checks you ran and sync affected Chinese and English docs. Report model, client, cases, activation evidence, and outputs for behavioral claims. Review traces before sharing and keep raw logs local by default. See the [evaluation guide](evals/README.md).
