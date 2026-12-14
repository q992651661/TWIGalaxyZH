#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把编译好的 dylib + plist 打成 rootless .deb（不依赖 dpkg-deb）。"""
import io, os, tarfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
PKG = 'com.twigalaxy.zh'
VERSION = os.environ.get('PKG_VERSION', '1.1.0')

CONTROL = """Package: {pkg}
Name: TWIGalaxy 汉化（简体中文）
Version: {ver}
Architecture: iphoneos-arm64
Description: TWiGalaxy 设置面板简体中文汉化 / Chinese (zh-Hans) localization for TWiGalaxy
Maintainer: local
Author: local
Section: Tweaks
Depends: mobilesubstrate
Installed-Size: 300
"""


def ar_append(fh, name, data, mtime):
    header = ('%-16s%-12d%-6d%-6d%-8s%-10d`\n'
              % (name, mtime, 0, 0, '100644', len(data))).encode()
    assert len(header) == 60, len(header)
    fh.write(header)
    fh.write(data)
    if len(data) % 2:
        fh.write(b'\n')


def tar_gz(entries):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:gz', format=tarfile.GNU_FORMAT) as tf:
        for arcname, mode, data in entries:
            info = tarfile.TarInfo('./' + arcname)
            info.size = len(data)
            info.mode = mode
            info.mtime = int(time.time())
            info.uname = info.gname = 'root'
            tf.addfile(info, io.BytesIO(data))
    return buf.getvalue()


def main():
    dylib = os.path.join(ROOT, 'TWIGalaxyZH.dylib')
    if not os.path.exists(dylib):
        raise SystemExit('缺少 TWIGalaxyZH.dylib，先编译')
    with open(dylib, 'rb') as f:
        dylib_data = f.read()
    with open(os.path.join(ROOT, 'TWIGalaxyZH.plist'), 'rb') as f:
        plist_data = f.read()

    lib = 'var/jb/Library/MobileSubstrate/DynamicLibraries/'
    data_entries = [
        (lib + 'TWIGalaxyZH.dylib', 0o755, dylib_data),
        (lib + 'TWIGalaxyZH.plist', 0o644, plist_data),
    ]
    control_entries = [
        ('control', 0o644, CONTROL.format(pkg=PKG, ver=VERSION).encode()),
    ]

    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, '%s_%s_iphoneos-arm64.deb' % (PKG, VERSION))
    with open(out, 'wb') as fh:
        fh.write(b'!<arch>\n')
        now = int(time.time())
        ar_append(fh, 'debian-binary', b'2.0\n', now)
        ar_append(fh, 'control.tar.gz', tar_gz(control_entries), now)
        ar_append(fh, 'data.tar.gz', tar_gz(data_entries), now)
    print('built', out, os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    main()
