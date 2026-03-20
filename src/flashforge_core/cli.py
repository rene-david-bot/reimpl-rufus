from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .inspector import inspect_image
from .planner import build_write_plan
from .writer import write_image


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="flashforge-core")
    sub = parser.add_subparsers(dest="command", required=True)

    inspect_cmd = sub.add_parser("inspect", help="Inspect image checksums and size")
    inspect_cmd.add_argument("image", help="Path to source image (ISO/IMG/etc)")

    write_cmd = sub.add_parser("write", help="Write image into target path/device file")
    write_cmd.add_argument("image", help="Path to source image")
    write_cmd.add_argument("target", help="Path to target device file")
    write_cmd.add_argument("--chunk-size", type=int, default=1024 * 1024)
    write_cmd.add_argument("--no-verify", action="store_true")
    write_cmd.add_argument("--overwrite", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "inspect":
        profile = inspect_image(args.image)
        data = asdict(profile)
        data["path"] = str(profile.path)
        print(json.dumps(data, indent=2))
        return 0

    if args.command == "write":
        plan = build_write_plan(
            args.image,
            args.target,
            chunk_size=args.chunk_size,
            verify_after_write=not args.no_verify,
            allow_overwrite=args.overwrite,
        )
        report = write_image(plan)
        output = {
            "source": str(report.source),
            "target": str(report.target),
            "bytes_written": report.bytes_written,
            "verified": report.verified,
        }
        print(json.dumps(output, indent=2))
        return 0

    parser.error("unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
