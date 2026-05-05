from analyzer.scanner import scan_files, read_file_content


def test_scan_finds_python_ignores_cache(tmp_path):
    (tmp_path / "app.py").write_text("def hello(): pass")
    (tmp_path / "README.md").write_text("# Readme")
    pycache = tmp_path / "__pycache__"
    pycache.mkdir()
    (pycache / "app.pyc").write_text("")

    files = scan_files(str(tmp_path))
    assert len(files) == 1
    assert files[0]["language"] == "python"


def test_scan_lang_filter(tmp_path):
    (tmp_path / "app.py").write_text("pass")
    (tmp_path / "Main.java").write_text("class Main {}")
    result = scan_files(str(tmp_path), "python")
    assert len(result) == 1


def test_read_truncates_large_file(tmp_path):
    (tmp_path / "big.py").write_text("x" * 10000)
    content = read_file_content(str(tmp_path / "big.py"))
    assert "tronqué" in content
    assert len(content) < 7000