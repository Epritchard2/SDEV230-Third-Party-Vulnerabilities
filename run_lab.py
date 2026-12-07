"""Run the lab commands and preserve their real output. Use: python run_lab.py before|after"""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
APP = str(ROOT / ".venv" / "Scripts" / "python.exe")
AUDIT = str(ROOT / ".venv-audit" / "Scripts" / "python.exe")


def run(args, output=None, allowed=(0,)):
    print("\033[36m" + subprocess.list2cmdline(args) + "\033[0m", flush=True)
    result = subprocess.run(args, cwd=ROOT, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                            errors="replace")
    print(result.stdout, flush=True)
    with (ROOT / "execution-log.txt").open("a", encoding="utf-8") as log:
        log.write("\n> " + subprocess.list2cmdline(args) + "\n")
        log.write(result.stdout + f"\nExit code: {result.returncode}\n")
    if output:
        (ROOT / output).write_text(result.stdout, encoding="utf-8")
    if result.returncode not in allowed:
        raise SystemExit(f"Command failed with exit code {result.returncode}; see execution-log.txt")
    return result


if len(sys.argv) != 2 or sys.argv[1] not in ("before", "after"):
    raise SystemExit("Use: python run_lab.py before|after")

scan_file = ROOT / f"scan-{sys.argv[1]}.txt"
if scan_file.exists():
    raise SystemExit(f"{scan_file.name} already exists. Archive the evidence before rerunning.")

if sys.argv[1] == "before":
    run([sys.executable, "--version"])
    run([sys.executable, "-m", "venv", ".venv-audit"])
    run([sys.executable, "-m", "venv", ".venv"])
    run([AUDIT, "-m", "pip", "install", "--upgrade", "pip", "pip-audit"])
    run([AUDIT, "-m", "pip_audit", "--version"])
    run([APP, "-m", "pip", "install", "-r", "requirements.txt"])
    run([APP, "-m", "pip", "freeze"], "installed-before.txt")
    # Old packages may not support the installed Python version; keep the error as evidence.
    run([APP, "app.py"], "app-before.txt", allowed=(0, 1))
    run([AUDIT, "-m", "pip_audit", "-r", "requirements.txt", "--progress-spinner", "off"],
        "scan-before.txt", allowed=(0, 1))
else:
    run([APP, "-m", "pip", "install", "--upgrade", "Flask", "Jinja2", "requests", "Werkzeug"])
    run([APP, "-m", "pip", "freeze"], "requirements-fixed.txt")
    run([AUDIT, "-m", "pip_audit", "-r", "requirements-fixed.txt", "--progress-spinner", "off"],
        "scan-after.txt", allowed=(0, 1))
    run([APP, "-m", "pip", "check"], "compatibility-check.txt")
    run([APP, "app.py"], "app-after.txt")
