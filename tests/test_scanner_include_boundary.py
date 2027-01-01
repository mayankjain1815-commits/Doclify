from doclify.utils.scanner import scan_repo


def test_scan_repo_include_respects_directory_boundary(tmp_path, monkeypatch):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("x = 1\n", encoding="utf-8")
    (tmp_path / "src2").mkdir()
    (tmp_path / "src2" / "b.py").write_text("y = 2\n", encoding="utf-8")

    monkeypatch.chdir(tmp_path)

    result = scan_repo(include=["src"])

    assert sorted(result["structure"]) == ["src/a.py"]
