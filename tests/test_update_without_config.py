from doclify.components import update as update_module


def test_single_file_update_without_config_still_regenerates_readme(tmp_path, monkeypatch):
    """A single-file update must not crash when doclify.yaml does not exist."""
    monkeypatch.chdir(tmp_path)
    (tmp_path / "main.py").write_text("x = 1\n", encoding="utf-8")

    monkeypatch.setattr(
        update_module,
        "extract_file_content",
        lambda path: [f"File: {path}\n```python\nx = 1\n```"],
    )
    monkeypatch.setattr(update_module, "generate_doc", lambda *args, **kwargs: "summary")
    monkeypatch.setattr(update_module.Confirm, "ask", lambda *args, **kwargs: True)
    monkeypatch.setattr(update_module, "load_cache", lambda: {"files": {}})
    monkeypatch.setattr(update_module, "save_cache", lambda cache: None)

    captured = {}

    def fake_generate_readme(cache, config, llm_config=None, metadata=None):
        captured["config"] = config
        return True

    monkeypatch.setattr(update_module, "generate_readme_file", fake_generate_readme)

    update_module.update_docs("main.py")

    assert isinstance(captured.get("config"), dict), (
        "README regeneration was not reached with the in-memory config"
    )
