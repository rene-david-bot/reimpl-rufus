from pathlib import Path

import pytest

from flashforge_core.inspector import inspect_image


def test_inspect_image_hashes(tmp_path: Path) -> None:
    image = tmp_path / "sample.img"
    image.write_bytes(b"abc123")

    profile = inspect_image(image)

    assert profile.size_bytes == 6
    assert profile.md5_hex == "e99a18c428cb38d5f260853678922e03"
    assert profile.sha1_hex == "6367c48dd193d56ea7b0baad25b19455e529f5ee"


def test_inspect_missing_file_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        inspect_image(tmp_path / "missing.iso")
