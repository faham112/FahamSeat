"""Windows: enumerates raw input devices (ctypes). Routing needs phase 2
(per-seat sessions + input filter); see docs/ARCHITECTURE.md."""
import ctypes, sys
from ctypes import wintypes
from .base import Backend

RIDI_DEVICENAME = 0x20000007
RIM_TYPEMOUSE, RIM_TYPEKEYBOARD = 0, 1

class RAWINPUTDEVICELIST(ctypes.Structure):
    _fields_ = [("hDevice", wintypes.HANDLE), ("dwType", wintypes.DWORD)]

class WindowsBackend(Backend):
    def list_devices(self):
        u = ctypes.windll.user32
        n = wintypes.UINT(0)
        sz = ctypes.sizeof(RAWINPUTDEVICELIST)
        u.GetRawInputDeviceList(None, ctypes.byref(n), sz)
        arr = (RAWINPUTDEVICELIST * n.value)()
        u.GetRawInputDeviceList(arr, ctypes.byref(n), sz)
        out = []
        for d in arr:
            if d.dwType not in (RIM_TYPEMOUSE, RIM_TYPEKEYBOARD): continue
            ln = wintypes.UINT(0)
            u.GetRawInputDeviceInfoW(d.hDevice, RIDI_DEVICENAME, None, ctypes.byref(ln))
            buf = ctypes.create_unicode_buffer(ln.value)
            u.GetRawInputDeviceInfoW(d.hDevice, RIDI_DEVICENAME, buf, ctypes.byref(ln))
            out.append({"id": buf.value,
                        "kind": "keyboard" if d.dwType == RIM_TYPEKEYBOARD else "mouse",
                        "name": buf.value.split("#")[1] if "#" in buf.value else buf.value})
        return out

    def apply(self, config):
        raise NotImplementedError("Windows input routing is phase 2 (see docs).")
