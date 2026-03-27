#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Score texts from a CSV using Decopy AI detector (Chinese-friendly) via Playwright.

Inputs:
  - CSV with columns: scenario,prompt,baseline_result,skill_result
Outputs:
  - CSV with added columns:
      baseline_decopy_ai_percent, baseline_decopy_human_percent, baseline_decopy_mixed_percent
      skill_decopy_ai_percent, skill_decopy_human_percent, skill_decopy_mixed_percent
      baseline_word_count, skill_word_count
  - Writes incrementally and can resume from an existing --out file.

Usage:
  python3 scripts/decopy_score_csv.py \
    --in docs/ai-detector-testing/human-style-writing-zh-scope.csv \
    --out docs/ai-detector-testing/human-style-writing-zh-scope-decoy-scored.csv \
    --sleep 1.2

Notes:
- Best-effort: third-party UI may change, rate-limit, or block automation.
- This script is for measurement only (chat/social scope), not for “evasion”.
"""

import argparse, csv, os, re, sys, time
from typing import Dict, List

try:
    from playwright.sync_api import sync_playwright
except Exception as e:
    print("Playwright not installed. Try: python3 -m pip install playwright", file=sys.stderr)
    raise

WORD_RE = re.compile(r"\b\w+[’']?\w*\b", re.UNICODE)


def wc(s: str) -> int:
    return len(WORD_RE.findall(s or ""))


def load_rows(path: str) -> List[Dict[str, str]]:
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_rows(out_path: str, fieldnames: List[str], rows: List[Dict[str, str]]):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)


def ensure_cols(row: Dict[str, str]):
    for k in [
        'baseline_decopy_ai_percent', 'baseline_decopy_human_percent', 'baseline_decopy_mixed_percent',
        'skill_decopy_ai_percent', 'skill_decopy_human_percent', 'skill_decopy_mixed_percent',
        'baseline_word_count', 'skill_word_count',
    ]:
        row.setdefault(k, '')


def parse_result(text: str):
    """Parse Decopy result from a large text blob.

    Caution: the page may contain hidden template values like "0% AI生成概率".
    We prefer the *largest* AI-probability match on the page.
    """
    ai_prob = ''
    human = ''
    mixed = ''

    ai_matches = re.findall(r"(\d+(?:\.\d+)?)%\s*AI\s*生成\s*概率", text)
    if ai_matches:
        # choose the max numeric match to avoid hidden 0% template
        ai_prob = str(max(float(x) for x in ai_matches))
        if ai_prob.endswith('.0'):
            ai_prob = ai_prob[:-2]

    # Breakdown: there can be multiple occurrences; choose the last seen, which
    # tends to be closest to the result card.
    human_matches = re.findall(r"(\d+(?:\.\d+)?)%\s*人类", text)
    mixed_matches = re.findall(r"(\d+(?:\.\d+)?)%\s*混合", text)

    if human_matches:
        human = human_matches[-1]
    if mixed_matches:
        mixed = mixed_matches[-1]

    return ai_prob, human, mixed


def score_text(page, text: str, timeout_ms: int = 90000):
    url = 'https://decopy.ai/zh/ai-detector/'
    page.goto(url, wait_until='domcontentloaded')
    page.wait_for_selector('#operate-input-textarea', timeout=timeout_ms)

    ta = page.locator('#operate-input-textarea')
    ta.click(timeout=timeout_ms)
    ta.fill('', timeout=timeout_ms)
    # Use real typing to trigger all frontend listeners that enable the button.
    # (Decopy often keeps the button disabled if only `.fill()` is used.)
    ta.type(text, delay=10, timeout=timeout_ms)
    try:
        ta.evaluate("(el) => el.dispatchEvent(new Event('input', { bubbles: true }))")
        ta.evaluate("(el) => el.dispatchEvent(new Event('change', { bubbles: true }))")
    except Exception:
        pass

    # The primary action button is labeled “检测文本”
    btn = page.get_by_role('button', name=re.compile(r"^检测文本$"))
    btn.wait_for(state='visible', timeout=timeout_ms)

    # Wait for enabled (Decopy disables the button until it sees a proper input event)
    t0 = time.time()
    while True:
        try:
            if not btn.is_disabled():
                break
        except Exception:
            pass
        if (time.time() - t0) * 1000 > timeout_ms:
            raise TimeoutError('检测文本按钮一直是 disabled，可能页面未接收到输入事件')
        page.wait_for_timeout(250)

    btn.click(timeout=timeout_ms)

    # Wait until the visible page text contains the result section.
    # `innerText` ignores hidden elements, which avoids the hidden "0% AI生成概率" template.
    page.wait_for_function(
        """() => {
          const t = document.body ? (document.body.innerText || '') : '';
          return t.includes('AI生成概率') && (t.includes('概率分析') || /\d+%\s*AI\s*生成\s*概率/.test(t));
        }""",
        timeout=timeout_ms,
    )

    raw = page.locator('body').inner_text(timeout=10000)
    ai_prob, human, mixed = parse_result(raw or '')

    return ai_prob, human, mixed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--in', dest='in_path', required=True)
    ap.add_argument('--out', dest='out_path', required=True)
    ap.add_argument('--sleep', type=float, default=1.2)
    ap.add_argument('--timeout-ms', type=int, default=90000)
    args = ap.parse_args()

    # Resume: if out exists, continue from it
    rows = load_rows(args.out_path) if os.path.exists(args.out_path) else load_rows(args.in_path)
    for r in rows:
        ensure_cols(r)

    # Determine done rows
    done = set()
    for i, r in enumerate(rows):
        if (r.get('baseline_decopy_ai_percent') or '').strip() and (r.get('skill_decopy_ai_percent') or '').strip():
            done.add(i)

    fieldnames = list(rows[0].keys())

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            args=['--no-first-run', '--no-default-browser-check'],
        )
        page = browser.new_page()

        for idx, r in enumerate(rows):
            if idx in done:
                continue

            r['baseline_word_count'] = str(wc(r.get('baseline_result', '')))
            r['skill_word_count'] = str(wc(r.get('skill_result', '')))

            try:
                ai, human, mixed = score_text(page, r.get('baseline_result', ''), timeout_ms=args.timeout_ms)
                r['baseline_decopy_ai_percent'] = ai
                r['baseline_decopy_human_percent'] = human
                r['baseline_decopy_mixed_percent'] = mixed
            except Exception as e:
                print(f"[{idx+1}] baseline scoring failed: {e}", file=sys.stderr)

            time.sleep(args.sleep)

            try:
                ai, human, mixed = score_text(page, r.get('skill_result', ''), timeout_ms=args.timeout_ms)
                r['skill_decopy_ai_percent'] = ai
                r['skill_decopy_human_percent'] = human
                r['skill_decopy_mixed_percent'] = mixed
            except Exception as e:
                print(f"[{idx+1}] skill scoring failed: {e}", file=sys.stderr)

            # Save progress after each row
            write_rows(args.out_path, fieldnames, rows)
            time.sleep(args.sleep)

        browser.close()


if __name__ == '__main__':
    main()
