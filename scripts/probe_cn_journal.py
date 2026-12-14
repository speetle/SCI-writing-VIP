#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
probe_cn_journal.py — 探测中文核心期刊摘要可得性（v2.14.0 C9 语料前置）

用途：在写正式采集器前，逐个站点实测「能否拿到中文摘要原文」。
原则：**不猜测、不伪造**。抓不到就写抓不到，绝不用英文标题充数、绝不自造中文摘要。

用法：
  python3 probe_cn_journal.py --out /tmp/cn_probe.md
"""
import argparse
import json
import sys
import time

TARGETS = [
    # (名称, 列表页 URL, 类型)
    ("中华医学杂志", "https://www.yiigle.com/CN112137", "yiigle"),
    ("中华内科杂志", "https://www.yiigle.com/CN112138", "yiigle"),
    ("中华外科杂志", "https://www.yiigle.com/CN112139", "yiigle"),
    ("中华肿瘤杂志", "https://www.yiigle.com/CN112152", "yiigle"),
    ("中华心血管病杂志", "https://www.yiigle.com/CN112148", "yiigle"),
]

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def probe(page, name, url, kind):
    rec = {"name": name, "url": url, "kind": kind}
    try:
        page.goto(url, timeout=45000, wait_until="domcontentloaded")
        page.wait_for_timeout(5000)
        body = page.inner_text("body")
        rec["body_len"] = len(body)
        rec["has_cjk"] = any('\u4e00' <= c <= '\u9fff' for c in body)
        rec["head"] = body[:400].replace("\n", " | ")
        # 抓文章链接
        links = page.eval_on_selector_all(
            "a[href]",
            "els => els.map(e => ({t: (e.innerText||'').trim(), h: e.href})).filter(x => x.t.length > 8)"
        )
        cand = [l for l in links if "CN" in l["h"] and len(l["t"]) > 10][:8]
        rec["article_links"] = cand
        rec["ok"] = bool(rec["has_cjk"]) and len(cand) > 0
    except Exception as e:
        rec["ok"] = False
        rec["err"] = f"{type(e).__name__}: {str(e)[:200]}"
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, locale="zh-CN")
        page = ctx.new_page()
        for name, url, kind in TARGETS:
            r = probe(page, name, url, kind)
            results.append(r)
            print(f"[{'OK ' if r.get('ok') else 'FAIL'}] {name} len={r.get('body_len')} "
                  f"cjk={r.get('has_cjk')} links={len(r.get('article_links', []))} {r.get('err','')}")
            time.sleep(2)
        b.close()

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("# 中文核心期刊摘要可得性探测\n\n")
        f.write("| 期刊 | URL | 页面字数 | 含中文 | 文章链接数 | 判定 |\n|---|---|---:|---|---:|---|\n")
        for r in results:
            f.write(f"| {r['name']} | {r['url']} | {r.get('body_len',0)} | "
                    f"{'是' if r.get('has_cjk') else '否'} | {len(r.get('article_links',[]))} | "
                    f"{'可取' if r.get('ok') else '不可取'} |\n")
        f.write("\n## 原始记录\n\n```json\n")
        f.write(json.dumps(results, ensure_ascii=False, indent=2))
        f.write("\n```\n")
    print(f"\n写入 {args.out}")
    return 0 if any(r.get("ok") for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
