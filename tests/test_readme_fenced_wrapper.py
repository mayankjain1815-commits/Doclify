from pathlib import Path

from doclify.utils import readme as readme_module


WRAPPED_README = """```markdown
# Demo Project

A small demo tool.

## Quick Start

```bash
pip install doclify
doclify run
```

## License

MIT
```"""


def test_fenced_markdown_wrapper_does_not_truncate_readme(tmp_path, monkeypatch):
    """Only the outer ```markdown fence may be stripped, not inner code blocks."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(readme_module, "generate_doc", lambda *a, **k: WRAPPED_README)

    ok = readme_module.generate_readme_file(
        {"files": {"main.py": "summary"}}, {"structure": ["main.py"]}
    )

    assert ok
    output = Path("README.md").read_text(encoding="utf-8")
    assert "```markdown" not in output
    assert "pip install doclify" in output, "Quick Start commands were dropped"
    assert "```bash" in output, "inner code block was dropped"
    assert "## License" in output, "License section was dropped"
