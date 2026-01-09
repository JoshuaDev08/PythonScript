import os
import subprocess
import platform

def ping_host(host):
    """
    Returns True if host responds to ping
    """
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]

    return subprocess.call(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    ) == 0


def is_share_accessible(share_path):
    """
    Checks if shared folder is accessible
    """
    return os.path.exists(share_path)


def check_bridge_connection(host, share_path):
    if not ping_host(host):
        return False, "Bridge PC is unreachable (ping failed)"

    if not is_share_accessible(share_path):
        return False, "Shared folder not accessible"

    return True, "Bridge PC connected"
