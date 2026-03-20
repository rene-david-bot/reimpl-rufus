from pathlib import Path

import pytest

from flashforge_core.planner import build_write_plan
from flashforge_core.writer import verify_target, write_image


def test_write_image_copies_content_and_verifies(tmp_path: Path) -> None:
    src = tmp_path / "source.iso"
    dst = tmp_path / "usb-device.bin"
    src.write_bytes(b"x" * 1024 + b"y" * 512)

    plan = build_write_plan(src, dst, chunk_size=128)
    report = write_image(plan)

    assert report.bytes_written == src.stat().st_size
    assert report.verified is True
    assert dst.read_bytes() == src.read_bytes()


def test_write_image_rejects_existing_target_without_overwrite(tmp_path: Path) -> None:
    src = tmp_path / "source.iso"
    dst = tmp_path / "usb-device.bin"
    src.write_bytes(b"hello")
    dst.write_bytes(b"existing")

    plan = build_write_plan(src, dst)
    with pytest.raises(FileExistsError):
        write_image(plan)


def test_verify_target_detects_tampering(tmp_path: Path) -> None:
    src = tmp_path / "source.iso"
    dst = tmp_path / "usb-device.bin"
    src.write_bytes(b"abcdef")

    plan = build_write_plan(src, dst, verify_after_write=False)
    write_image(plan)

    dst.write_bytes(b"tampered")

    assert verify_target(src, dst) is False
