#!/usr/bin/env python3
"""Optional macOS-only capture of the Google Earth window, never the desktop."""
import ctypes as c
import argparse
import platform
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main(output=None):
    if platform.system()!="Darwin":raise SystemExit("Google Earth window capture requires macOS.")
    cf=c.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
    cg=c.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
    cg.CGWindowListCopyWindowInfo.argtypes=[c.c_uint32,c.c_uint32];cg.CGWindowListCopyWindowInfo.restype=c.c_void_p
    signatures={"CFArrayGetCount":([c.c_void_p],c.c_long),"CFArrayGetValueAtIndex":([c.c_void_p,c.c_long],c.c_void_p),"CFStringCreateWithCString":([c.c_void_p,c.c_char_p,c.c_uint32],c.c_void_p),"CFDictionaryGetValue":([c.c_void_p,c.c_void_p],c.c_void_p),"CFStringGetCString":([c.c_void_p,c.c_char_p,c.c_long,c.c_uint32],c.c_bool),"CFNumberGetValue":([c.c_void_p,c.c_int,c.c_void_p],c.c_bool)}
    for name,(args,result) in signatures.items():getattr(cf,name).argtypes=args;getattr(cf,name).restype=result
    keys={k:cf.CFStringCreateWithCString(None,k.encode(),0x08000100) for k in ["kCGWindowOwnerName","kCGWindowNumber","kCGWindowLayer"]}
    def string(obj):
        buffer=c.create_string_buffer(2048)
        return buffer.value.decode("utf-8") if obj and cf.CFStringGetCString(obj,buffer,2048,0x08000100) else ""
    def integer(obj):
        number=c.c_int();cf.CFNumberGetValue(obj,3,c.byref(number));return number.value
    windows=cg.CGWindowListCopyWindowInfo(1,0)
    if not windows:raise SystemExit("No accessible on-screen window list.")
    for i in range(cf.CFArrayGetCount(windows)):
        w=cf.CFArrayGetValueAtIndex(windows,i);get=lambda k:cf.CFDictionaryGetValue(w,keys[k])
        if "Google Earth" in string(get("kCGWindowOwnerName")) and integer(get("kCGWindowLayer"))==0:
            path=Path(output) if output else ROOT/"output/previews/google_earth_window.png";path.parent.mkdir(parents=True,exist_ok=True)
            subprocess.run(["screencapture","-x","-l",str(integer(get("kCGWindowNumber"))),str(path)],check=True)
            print(path);return
    raise SystemExit("No Google Earth window found; no screen capture taken.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    main(parser.parse_args().output)
