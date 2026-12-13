"""OrbitLap NodeMCU ESP8266 installer. Run without arguments to list ports."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import venv

HERE = Path(__file__).resolve().parent
IMAGE = HERE.parents[1] / "firmware" / "OrbitLap-NodeMCU-30rpm.bin"
EXPECTED = "2fb62dfe4834007ff146584349042ecdc3449837c732822397ac1e00147b4d3c"
FLASH_BYTES = 4 * 1024 * 1024


def tools_python():
    env = HERE / ".venv"
    exe = env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    if not exe.exists():
        venv.create(env, with_pip=True)
    check = "import esptool, serial; assert esptool.__version__ == '4.8.1'"
    if subprocess.run([str(exe), "-c", check], stderr=subprocess.DEVNULL).returncode:
        subprocess.run([str(exe), "-m", "pip", "install", "esptool==4.8.1"], check=True)
    return str(exe)


def flash(tool, image, destination):
    info = tool("flash_id")
    if not re.search(r"Chip is ESP8266(?:EX)?\b", info) or not re.search(
            r"Detected flash size:\s*4MB\b", info):
        raise SystemExit("Expected ESP8266 with 4 MB flash. No write attempted.")
    destination.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="OrbitLap-", dir=str(destination)))
    backup = folder / "original.bin"
    print("Local backup:", backup, flush=True)
    tool("read_flash", "0x0", "0x400000", str(backup))
    if backup.stat().st_size != FLASH_BYTES:
        raise SystemExit("Incomplete backup. No write attempted.")
    tool("verify_flash", "0x0", str(backup))
    if hashlib.sha256(image.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("Firmware changed after preflight. No write attempted.")
    tool("write_flash", "0x0", str(image))
    tool("verify_flash", "0x0", str(image))
    print("OrbitLap verified at 0x0. Backup:", backup)
    print("Auto-start is active. Power down USB before reconnecting motor power.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", help="Confirmed NodeMCU port, e.g. COM5")
    parser.add_argument("--flash", action="store_true", help="Back up, write and verify")
    parser.add_argument("--check", action="store_true", help="Check firmware file only")
    args = parser.parse_args()
    if not IMAGE.is_file() or hashlib.sha256(IMAGE.read_bytes()).hexdigest() != EXPECTED:
        parser.error("Missing or incorrect firmware. Download the complete OrbitLap repo.")
    print("Verified image SHA-256:", EXPECTED, flush=True)
    if args.check:
        return
    if args.flash and not args.port:
        parser.error("--flash requires an explicit --port")
    python = tools_python()
    if not args.flash:
        subprocess.run([python, "-m", "serial.tools.list_ports", "-v"], check=True)
        return

    def tool(*command):
        final = command == ("verify_flash", "0x0", str(IMAGE))
        cmd = [python, "-m", "esptool", "--chip", "esp8266", "--port", args.port,
               "--baud", "115200", "--after", "hard_reset" if final else "no_reset", *command]
        print("Running", command[0], flush=True)
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, errors="replace")
        print(result.stdout, flush=True)
        if result.returncode:
            raise SystemExit("Failed at " + command[0] + ". Keep motor power off.")
        return result.stdout

    flash(tool, IMAGE, Path.home() / "OrbitLap-backups")


if __name__ == "__main__":
    main()
