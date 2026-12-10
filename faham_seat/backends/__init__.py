import sys
def get_backend():
    if sys.platform.startswith("win"):
        from .windows import WindowsBackend; return WindowsBackend()
    if sys.platform.startswith("linux"):
        from .linux import LinuxBackend; return LinuxBackend()
    raise RuntimeError("Unsupported platform")
