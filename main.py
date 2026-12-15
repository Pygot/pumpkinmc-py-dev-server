from scripts.config import config

import urllib.request
import subprocess
import os

pumpkin_bin = config.get("PUMPKIN_BIN")
url = config.get("PUMPKIN_URL")

print(os.path.abspath(pumpkin_bin), flush=True)

if not os.path.exists(pumpkin_bin):
    print("Downloading PumpkinMC...", flush=True)
    urllib.request.urlretrieve(url, pumpkin_bin)
    os.chmod(pumpkin_bin, 0o755)

if __name__ == "__main__":
    from scripts.builder import build
    import os

    plugins = os.listdir("plugins")

    for plugin in plugins:
        if plugin.endswith(".py"):
            print(f"Building {plugin}...", flush=True)
            build(plugin[:-3])

print("Starting Pumpkin...", flush=True)

subprocess.run(["./" + pumpkin_bin], check=True)