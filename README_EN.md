# StudentWrite

An Open-Source Agent Skill for Chinese Undergraduate Writing

[简体中文](README.md) · [Examples](examples/) · [Evaluations](evals/)

StudentWrite helps undergraduates interpret assignment requirements, organize course materials, build arguments, and revise drafts. Short answers address the marking points directly. Longer answers use concrete situations to explain causes and limits. The default is clear, modern written Chinese, with support for requested terminology, formal style, templates, length limits, and English deliverables.

| Task | Approach |
| --- | --- |
| Definitions, short answers, comparisons, discussions, case analyses | Preserve textbook concepts, address the marking points, and apply theory to the situation |
| Commentaries, course essays, reflections, summaries, talks | Focus the question and use supplied sources or actual learning records |
| Research plans, fieldwork reports, lab reports | Distinguish plans, actual procedures, data, analysis, and limitations |
| Textbook and slide notes, editing, shortening | Check the supplied materials and preserve the draft's claims, facts, and structure |

A generic answer says that digital technology improves community services. A concrete answer shows how receiving a location and a photo helps staff identify duplicate maintenance requests and lets residents follow repairs. It also explains why keeping a phone option helps residents who find smartphones difficult to use. This is an authored example. For actual runs, see the [evaluation results](evals/results/README.md).

## Installation

**Recommended: Release ZIP.** Under Assets on the [v0.2.0 release](https://github.com/Morris233/student-write/releases/tag/v0.2.0), download `student-write-v0.2.0.zip` (not GitHub’s automatically generated “Source code” archive). Extract it and copy the entire `student-write` folder, including `references/`, into one of the directories below.

To install from a clone instead:

```sh
git clone --branch v0.2.0 https://github.com/Morris233/student-write.git
cd student-write
```

Copy the entire `student-write` folder into a location below. Project paths belong to the project where you will use the Skill. The resulting path should end in `student-write/SKILL.md`.

| Client | Personal directory | Project directory | Explicit invocation |
| --- | --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` | Type `$student-write` or select it in `/skills` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | Type `/student-write` |

Run one of these from the cloned repository root. For Claude Code, use `.claude` in place of `.agents`. For project-scoped installation, set the destination variable to the appropriate absolute directory in your target project.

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

**Built-in installer.** In a Codex session with `$skill-installer`, ask it to install from `https://github.com/Morris233/student-write/tree/v0.2.0/skills/student-write`. Clients also discover folders installed in their native skill directories. To update, download the desired version, check for local customizations, and replace the installed folder. To uninstall, remove that folder from the scope you used. Restart the client if the list needs a refresh. [Codex Skills documentation](https://learn.chatgpt.com/docs/build-skills) · [Claude Code installation paths](https://code.claude.com/docs/en/skills#choose-where-skills-load)

**Manual prompting.** In a host without native skill support, paste [SKILL.md](skills/student-write/SKILL.md) and supply the references relevant to your task.

**GitHub CLI quick install (optional).** With an up-to-date GitHub CLI, run this from the Git root of the target coursework project. This installation method was checked with GitHub CLI 2.106.0; use the ZIP if your CLI is older:

```sh
gh skill install Morris233/student-write student-write@v0.2.0 --agent codex --scope project
```

**Verify in Codex.** Open the same target project for a project-scoped install. The presence of `student-write/SKILL.md` checks file placement only. Then select or explicitly invoke `$student-write` to check that Codex discovers it. Seeing the skill does not establish that Codex opened `SKILL.md` or any files in `references/`; confirm actual access separately when the task needs those references.

## Usage

- **Explicit.** Ask Codex “`$student-write` 用一个自然段回答这道社会学简答题，只按我上传的课件作答” to answer a sociology question using only the uploaded slides.
- **Automatic.** Ask for a course case analysis with two clearly separate questions. The client decides whether to activate the Skill based on its description. Software development, pure calculations, business correspondence, and unrelated translation are generally outside its scope.
- **Attachments.** Supply a question screenshot, textbook pages, slides, a PDF, a Word document, or notes. File access depends on the host. For multiple batches, you can ask the host to wait until the upload is complete.
- **Editing.** Ask for sentence-level edits that preserve your position, data, and single-paragraph structure, with a maximum of 220 Han characters.

### Multi-part work and revisions

Keep using `$student-write`. Simple questions get direct answers. For longer assignments, [staged writing](skills/student-write/references/staged-writing.md) maps each requirement to evidence, drafts the requested sections and checks limits. Ask for an outline, a specific edit or a progress note to resume later. Progress stays in the conversation by default. A saved note requires a host that can write files.

Try “Answer the three questions separately, each in 120–160 Chinese characters. Use the printed page numbers. If a page is missing, finish the other questions first.” See the [worked example](examples/multi-part.md).

For an optional local check, put one `---` line between answers in UTF-8 text. Run this from the installed Skill directory.

```sh
python scripts/count_chinese_text.py answers.txt --sections --expect 3 --min 120 --max 160 --json
```

Limits apply to each answer. Use `--metric non_whitespace` to include punctuation. The exit codes are 0 for success, 1 for count or length mismatches or blank answers, and 2 for invalid input. This tool does not grade content or predict page fit.

## Compatibility, testing, and scope

| Environment | Verified coverage and limitations |
| --- | --- |
| Agent Skills format | Passed the reference validator and skill-creator structural check |
| Codex CLI | See [evaluation results](evals/results/README.md) for the Windows sample and activation evidence |
| Claude Code | Installation documented using official paths, pending client testing |
| ChatGPT Skills and other hosts | Native installation and behavior unconfirmed |

Structural CI checks formatting, links, case data, and the script. See the [evaluation results](evals/results/README.md) for A/B trials and untested cases. The core needs no additional services or Python. The [optional counter](skills/student-write/scripts/count_chinese_text.py) accepts UTF-8 plain text. See [counting rules](skills/student-write/references/length-control.md).

The Skill collects no data itself. File handling, model access, and data practices depend on the host. Follow applicable coursework rules. Keep citations, data, and personal experiences factual. When evidence is missing, use a template, an analysis method, or a clearly labeled demonstration.

## Repository

- [skills/student-write](skills/student-write/) · installed package with [SKILL.md](skills/student-write/SKILL.md), eight references, and the optional counter
- [examples](examples/) · eight original writing examples
- [evals](evals/) · 42 synthetic cases, a scoring rubric, and model evaluation results
- [tests](tests/) and [.github](.github/) · structural checks, CI, and contribution templates

## Contributing and roadmap

We welcome original examples, new cases, disciplinary guidance, tests, and installation feedback. See the [contribution guide](CONTRIBUTING.md).

v0.2.0 adds staged writing and per-answer checks. Next steps include native cross-client trials, paired evaluations and optional course settings. See the [changelog](CHANGELOG.md).

Licensed under the [MIT License](LICENSE).

## Official references

[Agent Skills](https://agentskills.io/) · [Specification](https://agentskills.io/specification) · [Codex and ChatGPT skills](https://learn.chatgpt.com/docs/build-skills) · [OpenAI skill catalog](https://github.com/openai/skills) · [OpenAI skill evals](https://developers.openai.com/blog/eval-skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [GitHub CLI](https://cli.github.com/manual/)
