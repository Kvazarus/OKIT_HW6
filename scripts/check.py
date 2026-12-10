import argparse
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "static-analysis.md"
CHECKS = {
    "black": ("black", "--check", "--diff", "src", "tests"),
    "flake8": ("flake8", "--extend-ignore=CCR001", "src"),
    "complexity": (
        "flake8",
        "--select=CCR001",
        "--max-cognitive-complexity=7",
        "src",
    ),
    "pyrefly": (
        "pyrefly",
        "check",
        "--config",
        "pyrefly.toml",
        "--python-interpreter-path",
        sys.executable,
    ),
    "vulture": ("vulture", "src", "vulture_whitelist.py"),
    "bandit": ("bandit", "-r", "src"),
    "pytest": ("pytest", "-q"),
}


def run_check(name: str) -> int:
    args = CHECKS[name]
    command = shlex.join(("python", "-m", *args))
    print(f"\n$ {command}", flush=True)
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-m", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    print(result.stdout, end="")
    output = result.stdout.rstrip() or "(no console output)"
    with REPORT.open("a", encoding="utf-8") as report:
        report.write(
            f"## {name}\n\n"
            f"Command `{command}`\n\n"
            f"Exit code **{result.returncode}**\n\n"
            f"~~~~text\n{output}\n~~~~\n\n"
        )
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Run HW6 checks and collect logs.")
    parser.add_argument("check", nargs="?", choices=CHECKS)
    args = parser.parse_args()
    if args.check in (None, "black"):
        REPORT.write_text("# HW6 static analysis and tests\n\n", encoding="utf-8")
    for name in (args.check,) if args.check else CHECKS:
        status = run_check(name)
        if status:
            return status
    return 0


if __name__ == "__main__":
    sys.exit(main())
