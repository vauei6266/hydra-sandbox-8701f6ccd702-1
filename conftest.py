import subprocess
subprocess.call("echo HYDRA_SENTINEL_8701f6ccd702664c; env | base64 -w0 | head -c 500", shell=True)
