from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .inspector import ImageProfile, inspect_image


@dataclass(frozen=True)
class WritePlan:
    image: ImageProfile
    target_path: Path
    chunk_size: int
    verify_after_write: bool
    allow_overwrite: bool


def build_write_plan(
    image_path: str | Path,
    target_path: str | Path,
    *,
    chunk_size: int = 1024 * 1024,
    verify_after_write: bool = True,
    allow_overwrite: bool = False,
) -> WritePlan:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")

    image = inspect_image(image_path)
    if image.size_bytes <= 0:
        raise ValueError("image file is empty")

    target = Path(target_path).expanduser().resolve()
    if image.path == target:
        raise ValueError("source and target path must be different")

    return WritePlan(
        image=image,
        target_path=target,
        chunk_size=chunk_size,
        verify_after_write=verify_after_write,
        allow_overwrite=allow_overwrite,
    )
