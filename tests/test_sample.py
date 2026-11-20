from pathlib import Path

from flaeming_revisit.sample import resolve_first_sample


def test_resolves_expected_class_subfolder(tmp_path: Path) -> None:
    table = tmp_path / "predictions.csv"
    table.write_text("file,pr\nCOSMOS/example.jpg,0.9\n", encoding="utf-8")
    image = tmp_path / "test" / "COSMOS" / "example.jpg"
    image.parent.mkdir(parents=True)
    image.write_bytes(b"test")

    result = resolve_first_sample(table, tmp_path / "test")

    assert result.exists is True
    assert result.image_path == str(image)
    assert result.metadata["pr"] == "0.9"
