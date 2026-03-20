from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from .planner import WritePlan


@dataclass(frozen=True)
class WriteReport:
    source: Path
    target: Path
    bytes_written: int
    verified: bool


def _sha256_file(path: Path, chunk_size: int) -> str:
    digest = sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(chunk_size)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def verify_target(source: str | Path, target: str | Path, *, chunk_size: int = 1024 * 1024) -> bool:
    src = Path(source).expanduser().resolve()
    dst = Path(target).expanduser().resolve()
    if not src.exists() or not dst.exists():
        return False
    if src.stat().st_size != dst.stat().st_size:
        return False
    return _sha256_file(src, chunk_size) == _sha256_file(dst, chunk_size)


def write_image(plan: WritePlan) -> WriteReport:
    target = plan.target_path
    if target.exists() and not plan.allow_overwrite:
        raise FileExistsError(f"target already exists: {target}")

    target.parent.mkdir(parents=True, exist_ok=True)

    written = 0
    with plan.image.path.open("rb") as source, target.open("wb") as dest:
        while True:
            block = source.read(plan.chunk_size)
            if not block:
                break
            dest.write(block)
            written += len(block)

    verified = True
    if plan.verify_after_write:
        verified = verify_target(plan.image.path, target, chunk_size=plan.chunk_size)
        if not verified:
            raise RuntimeError("verification failed: written target differs from source image")

    return WriteReport(
        source=plan.image.path,
        target=target,
        bytes_written=written,
        verified=verified,
    )
