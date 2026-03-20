from pathlib import Path

import pytest

from flashforge_core.planner import build_write_plan


def test_build_plan_rejects_empty_image(tmp_path: Path) -> None:
    image = tmp_path / "empty.img"
    image.write_bytes(b"")

    with pytest.raises(ValueError, match="empty"):
        build_write_plan(image, tmp_path / "target.bin")


def test_build_plan_rejects_same_path(tmp_path: Path) -> None:
    image = tmp_path / "disk.img"
    image.write_bytes(b"payload")

    with pytest.raises(ValueError, match="different"):
        build_write_plan(image, image)


def test_build_plan_rejects_invalid_chunk_size(tmp_path: Path) -> None:
    image = tmp_path / "disk.img"
    image.write_bytes(b"payload")

    with pytest.raises(ValueError, match="chunk_size"):
        build_write_plan(image, tmp_path / "target.bin", chunk_size=0)
