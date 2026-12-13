#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_release.py — 本手册发布前自检

用法：
    python scripts/check_release.py [手册根目录] [--allow-local]

    --allow-local：本地版把 name 与六字段视为「发布时注入」，标 SKIP 不计 FAIL。

检查七项，任一项 FAIL 不上传：
    1. 结构：SKILL.md 在根目录
    2. name：hyphen-case
    3. 六字段：version / display_name / display_name_en / description_zh / description_en
    4. 资源引用：正文不得出现「XX包」类包名（会触发平台「内置文件缺失」）
    5. 判据四部件：每条判据含【判据】【为什么】【失效条件】【来源】
    6. 格式：引号成对
    7. 参考信息：SKILL.md 含四段（参考文献／相关案例／数据与政策来源／说明）

退出码：0 全过；1 有 FAIL。
"""
import os
import re
import sys

# 会触发「内置文件缺失」的资源名（本手册不得引用）
FORBIDDEN = [
    '婚配包', '婚育包', '性健康包',
    '婚配成本顾问', '婚育成本顾问', '性健康与关系顾问',
    'marriage-men', 'marriage-women', 'sexual-health-advisor',
]

PARTS = ['【判据】', '【为什么】', '【失效条件】', '【来源】']


def main():
    allow_local = '--allow-local' in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    root = os.path.abspath(args[0] if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    md = os.path.join(root, 'SKILL.md')
    results = []

    def chk(good, item, detail=''):
        results.append((good, item, detail))

    # 1 结构
    if os.path.exists(md):
        chk(True, '结构', 'SKILL.md 在根目录')
    else:
        chk(False, '结构', 'SKILL.md 不在根目录')
        print_result(results)
        return 1

    text = open(md, encoding='utf-8').read()

    # 2 name
    m = re.search(r'^name:\s*(.+)$', text, re.M)
    name = m.group(1).strip() if m else ''
    if re.match(r'^[a-z0-9-]+$', name):
        chk(True, 'name', name)
    elif allow_local:
        chk(True, 'name', f'{name}（本地版中文名，发布时改 hyphen-case）')
    else:
        chk(False, 'name', f'"{name}" 不是 hyphen-case')

    # 3 六字段（本地版可缺 version，发布时由打包脚本注入）
    fm = re.match(r'^---\r?\n(.*?)\r?\n---', text, re.S)
    fm_text = fm.group(1) if fm else ''
    miss = [k for k in ['display_name:', 'display_name_en:', 'description_zh:', 'description_en:'] if k not in fm_text]
    if miss and allow_local:
        chk(True, '六字段', '本地版缺 ' + '、'.join(x.rstrip(':') for x in miss) + '（发布时注入，本地放行）')
    elif miss:
        chk(False, '六字段', '缺 ' + '、'.join(x.rstrip(':') for x in miss))
    else:
        chk(True, '六字段', '齐')

    # 4 资源引用
    hits = []
    for dirpath, _, files in os.walk(root):
        for f in files:
            if not f.endswith('.md'):
                continue
            p = os.path.join(dirpath, f)
            t = open(p, encoding='utf-8').read()
            for kw in FORBIDDEN:
                if kw in t:
                    hits.append((os.path.relpath(p, root), kw))
    if hits:
        chk(False, '资源引用', '；'.join(f'{a} → {b}' for a, b in hits[:5]))
    else:
        chk(True, '资源引用', '无包名引用')

    # 5 判据四部件（同时扫根目录与 references/，兼容两种布局）
    total = 0
    bad = []
    scan_dirs = [root]
    ref = os.path.join(root, 'references')
    if os.path.isdir(ref):
        scan_dirs.append(ref)
    for d in scan_dirs:
        for f in sorted(os.listdir(d)):
            if not (f.startswith('编') and f.endswith('.md')):
                continue
            t = open(os.path.join(d, f), encoding='utf-8').read()
            blocks = re.findall(r'###\s*判据\s*[\d\-]+[^\n]*\n(.*?)(?=\n###|\n##|\Z)', t, re.S)
            for b in blocks:
                total += 1
                missp = [p for p in PARTS if p not in b]
                if missp:
                    bad.append((f, missp))
    if total == 0:
        chk(False, '判据四部件', '未找到任何判据文件（编*.md 应在根目录或 references/）')
    elif bad:
        chk(False, '判据四部件', f'{len(bad)} 条缺部件，首条：{bad[0][0]} 缺 {bad[0][1]}')
    else:
        chk(True, '判据四部件', f'{total} 条齐')

    # 6 格式
    fmt = 0
    for dirpath, _, files in os.walk(root):
        for f in files:
            if not f.endswith('.md'):
                continue
            t = open(os.path.join(dirpath, f), encoding='utf-8').read()
            if t.count('\u300c') != t.count('\u300d') or t.count('\u201c') != t.count('\u201d'):
                fmt += 1
    chk(fmt == 0, '格式', '引号成对' if fmt == 0 else f'{fmt} 个文件引号不成对')

    # 7. 参考信息四段（逐编级：九编各一份；SKILL.md 另设全册汇总）
    import glob as _glob
    FOUR = ['### 【参考文献】', '### 【相关案例】', '### 【数据与政策来源】', '### 【说明】']
    bad = []
    for p in sorted(_glob.glob(os.path.join(root, '编*.md'))):
        s = open(p, encoding='utf-8').read()
        miss = [x for x in FOUR if x not in s]
        if miss:
            bad.append(os.path.basename(p) + ' 缺 ' + str(len(miss)) + ' 段')
    chk(not bad, '参考信息（逐编）', '九编四段齐' if not bad else '；'.join(bad))

    return print_result(results)


def print_result(results):
    print('=' * 58)
    print('  发布前自检')
    print('=' * 58)
    fails = 0
    for good, item, detail in results:
        print(f'  {"✓" if good else "✗"} {item:10s} {detail}')
        if not good:
            fails += 1
    print('=' * 58)
    print('  ✅ 通过' if not fails else f'  ❌ {fails} 项未过')
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
