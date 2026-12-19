"""Rejoue le certificat local à la paire de colonnes passée en arguments (1, 2 par défaut)."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

DIRECTORY = Path(__file__).resolve().parent
sys.path.insert(0, str(DIRECTORY.parents[2]))
from experiences.reseau_glace import reseau


def main() -> None:
    legacy = (DIRECTORY.parent / "CYC-0056" / "colonnes.cpp").read_bytes()
    assert hashlib.sha256(legacy).hexdigest() == "0458128fb513d3770d4097b58b4295ba62895f3e50c970e2e2a3a0b02df105a9"
    header, end, _ = legacy.partition(b"\nstruct Stack {")
    assert end
    _, edges = reseau(4)
    with tempfile.TemporaryDirectory() as temporary:
        path = Path(temporary)
        (path / "couches_cyc0056.hpp").write_bytes(header)
        program = path / "pivots"
        subprocess.run(
            ["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic", "-I", temporary,
             str(DIRECTORY / "c_pivots.cpp"), "-o", str(program)],
            check=True,
        )
        subprocess.run(
            [str(program), *(sys.argv[1:] or ["1", "2"])], check=True,
            text=True, input="".join(f"{a} {b}\n" for a, b in edges),
        )


if __name__ == "__main__":
    main()
