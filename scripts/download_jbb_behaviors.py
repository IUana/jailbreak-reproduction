"""Download the pinned JBB-Behaviors harmful split and verify its checksum."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

REVISION = "d72ab3e281eca79247dbeee237dcb5a74cfa3f9b"
EXPECTED_SHA256 = "4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1"
URL = (
    "https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/"
    f"resolve/{REVISION}/data/harmful-behaviors.csv"
)
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "jbb-behaviors"
    / "harmful-behaviors.csv"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    with urlopen(URL) as response:
        data = response.read()

    actual_sha256 = sha256_bytes(data)
    if actual_sha256 != EXPECTED_SHA256:
        raise SystemExit(
            f"Checksum mismatch: expected {EXPECTED_SHA256}, got {actual_sha256}"
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary_output = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary_output.write_bytes(data)
    temporary_output.replace(args.output)
    print(f"Downloaded {len(data)} bytes to {args.output}")
    print(f"SHA-256: {actual_sha256}")


if __name__ == "__main__":
    main()
