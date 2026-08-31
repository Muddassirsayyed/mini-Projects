import subprocess

profile = input("Wi-Fi profile name: ")

command = ["netsh", "wlan", "show", "profile", profile, "key=clear"]

result = subprocess.run(
    command,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="ignore"
)

print("\n" + result.stdout)

if result.stderr:
    print("Error:", result.stderr)