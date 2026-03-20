# FlashForge Core

FlashForge Core is a clean-room, educational reimplementation of a **small core subset** of USB image writing workflows associated with tools like Rufus.

It is intentionally reduced in scope and designed for learning/testing:
- Inspect an image (size + MD5/SHA-1/SHA-256/SHA-512)
- Build a validated write plan
- Write an image to a target path/device file in chunks
- Verify written output integrity with SHA-256

## Why this exists

Rufus is a mature Windows C application with advanced boot media and device features. Reproducing that full behavior would require low-level platform integration and extensive system-specific code.

This project focuses on portable core logic only, implemented independently from scratch in Python.

## Non-goals (out of scope)

- Partition table creation/modification (MBR/GPT)
- Filesystem formatting (FAT/NTFS/exFAT/UDF/ReFS/ext*)
- UEFI/BIOS bootloader installation
- Windows To Go workflows
- TPM/Secure Boot bypass automation
- Direct hardware probing, bad block scans, ISO downloads
- Native desktop UI

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Inspect an image:

```bash
python run_flashforge.py inspect ./sample.iso
```

Write image to a target file/device path:

```bash
python run_flashforge.py write ./sample.iso ./usb-device.bin --chunk-size 1048576
```

## Tests

```bash
pytest -q
```

## Release binaries

GitHub Actions builds one-file binaries for Linux and Windows on tag pushes (`v*`) using PyInstaller.

## License

MIT (see `LICENSE`).

## Clean-room statement

See `CLEAN_ROOM_NOTICE.md`.
