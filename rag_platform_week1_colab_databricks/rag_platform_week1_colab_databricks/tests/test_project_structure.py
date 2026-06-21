from pathlib import Path


def test_required_raw_files_exist():
    base = Path("data/raw")
    assert (base / "documents.csv").exists()
    assert (base / "document_chunks.csv").exists()
    assert (base / "access_policy.csv").exists()
