#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把词表塞进 frida 模板，生成 frida/twigalaxy-zh.js。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    table_path = os.path.join(ROOT, 'resources', 'zh-Hans.json')
    if not os.path.exists(table_path):
        os.system('python3 ' + os.path.join(ROOT, 'tools', 'mk_table.py'))
    with open(table_path, encoding='utf-8') as f:
        table = json.load(f)
    tpl_path = os.path.join(ROOT, 'frida', 'twigalaxy-zh.template.js')
    with open(tpl_path, encoding='utf-8') as f:
        tpl = f.read()
    out = tpl.replace('__TABLE__', json.dumps(table, ensure_ascii=False, indent=0))
    dst = os.path.join(ROOT, 'frida', 'twigalaxy-zh.js')
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(out)
    print('rendered', dst, len(out), 'bytes,', len(table), 'entries')


if __name__ == '__main__':
    main()
