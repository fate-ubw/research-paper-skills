# Research Paper Skills

A bilingual research writing skill for comparing methods, auditing evidence and drafting related work. The first release focuses on benchmark papers.

## Quick start

Clone this repository and copy the skill into Codex.

```sh
git clone https://github.com/fate-ubw/research-paper-skills.git
cd research-paper-skills
mkdir -p ~/.codex/skills
cp -R skills/research-paper-writing ~/.codex/skills/
```

Start a new session and try either prompt.

- Use $research-paper-writing to compare these papers. Keep unsupported cells explicit and give the source section for each claim.
- 用 $research-paper-writing 对比我提供的论文。先核对任务输入、评估对象、缺失样本处理和人工验证，再生成中文表格和英文 Related Work，标出尚无证据的结论。

## Reproduce the example

```sh
cd skills/research-paper-writing
python3 scripts/matrix.py references/example.csv
```

The example uses fictional methods. The script checks structure and provenance fields. A reader still needs to check what each source actually supports. Python 3.9+ with the standard library is sufficient.

[Writing workflow](skills/research-paper-writing/SKILL.md) · [Evidence checklist](skills/research-paper-writing/references/audit.md) · [Apache 2.0](LICENSE)
