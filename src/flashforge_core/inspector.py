from __future__ import annotations

from dataclasses import dataclass
from hashlib import md5, sha1, sha256, sha512
from pathlib import Path


@dataclass(frozen=True)
class ImageProfile:
    path: Path
    size_bytes: int
    md5_hex: str
    sha1_hex: str
    sha256_hex: str
    sha512_hex: str


def inspect_image(image_path: str | Path) -> ImageProfile:
    path = Path(image_path).expanduser().resolve()
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")

    h_md5 = md5()
    h_sha1 = sha1()
    h_sha256 = sha256()
    h_sha512 = sha512()

    with path.open("rb") as handle:
        while True:
            block = handle.read(1024 * 1024)
            if not block:
                break
            h_md5.update(block)
            h_sha1.update(block)
            h_sha256.update(block)
            h_sha512.update(block)

    return ImageProfile(
        path=path,
        size_bytes=path.stat().st_size,
        md5_hex=h_md5.hexdigest(),
        sha1_hex=h_sha1.hexdigest(),
        sha256_hex=h_sha256.hexdigest(),
        sha512_hex=h_sha512.hexdigest(),
    )
