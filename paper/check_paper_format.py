#!/usr/bin/env python3
"""House-format check for an AFM paper (the Paper L/M/N/K format).

Usage:
  python3 check_paper_format.py PAPER.md [--final|--draft] [--lean-tree DIR]
                                 [--pdf FILE] [--canonical FILE] [--strict]

Severities: FAIL (exit 1), WARN (exit 0 unless --strict).

Checks
  1  title line, title block (`*Final version, YYYY-MM-DD.` / `*Draft vX.Y — YYYY-MM-DD.`)
  2  a final paper carries no version token and no "Draft" line, and names its pin
  3  Abstract present, directly after the title block, 100-350 words
  4  numbered level-2 sections, strictly increasing from 1, no gaps
  5  spine: Introduction is section 1; a verification section; Acknowledgements and use
     of AI; References last; prior art and limitations present (WARN - may be subsections)
  6  the acknowledgements section contains every canonical sentence, verbatim, in order
  7  References has at least three entries
  8  no placeholder text (TODO/TBD/XXX/lorem/citation needed)
  9  with --lean-tree: every `Path.lean:NN` anchor points at a declaration line, every
     `Path.lean` mention exists, every ```lean block is verbatim (a line `…` elides)
 10  with --pdf: file name free of version tokens for a final, text free of "Draft v",
     at least five pages
"""
import argparse
import os
import re
import subprocess
import sys

DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)?'
                  r'(def|theorem|lemma|abbrev|structure|instance|class)\b')
ANCHOR = re.compile(r'([A-Za-z0-9_][A-Za-z0-9_./-]*\.lean):(\d+)')
MENTION = re.compile(r'`(?:[\w./-]+/)?([A-Za-z0-9_]+\.lean)`')
VERSION = re.compile(r'\bv\d+(?:\.\d+)*\b', re.I)
PIN = re.compile(r'`([0-9a-f]{7,40})`')

fails, warns, oks = [], [], []


def fail(msg):
    fails.append(msg)


def warn(msg):
    warns.append(msg)


def ok(msg):
    oks.append(msg)


def norm(s):
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'")
                  .replace('\u201c', '"').replace('\u201d', '"')).strip()


def prose_only(s):
    """Drop inline code spans: version-like tokens inside backticks are usually a toolchain id."""
    return re.sub(r'`[^`\n]*`', ' ', s)


def sentences(text):
    t = norm(text)
    parts = re.split(r'(?<=[.:])\s+', t)
    return [p for p in parts if p]


def strip_fences(text):
    """Return (headings, plain_text_without_code_blocks) so fenced lines are not scanned."""
    out, headings, fence = [], [], None
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r'^\s*(```+|~~~+)\s*([A-Za-z0-9_+-]*)\s*$', line)
        if m:
            fence = None if fence else (m.group(1)[0], m.group(2).lower())
            out.append('')
            continue
        if fence:
            out.append('')
            continue
        h = re.match(r'^(#{1,4})\s+(.*?)\s*$', line)
        if h:
            headings.append((i, len(h.group(1)), h.group(2)))
            out.append('')
            continue
        out.append(line)
    return headings, '\n'.join(out)


def section_body(headings, lines, idx):
    """Body lines of headings[idx] up to the next heading of the same or a higher level."""
    level = headings[idx][1]
    start = headings[idx][0]
    end = len(lines)
    for i in range(idx + 1, len(headings)):
        if headings[i][1] <= level:
            end = headings[i][0] - 1
            break
    return '\n'.join(lines[start:end])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('paper')
    ap.add_argument('--final', action='store_true')
    ap.add_argument('--draft', action='store_true')
    ap.add_argument('--lean-tree')
    ap.add_argument('--pdf')
    ap.add_argument('--canonical', default=os.environ.get(
        'AFM_AI_STATEMENT', '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/AI_USAGE_STATEMENT.md'))
    ap.add_argument('--strict', action='store_true', help='treat WARN as FAIL')
    a = ap.parse_args()

    text = open(a.paper, encoding='utf-8').read()
    lines = text.splitlines()
    headings, flat = strip_fences(text)

    # 1. title + title block
    h1 = [(i, n, t) for i, n, t in headings if n == 1]
    if not h1:
        fail('no level-1 title')
        title = ''
    else:
        title = h1[0][2]
        if title.endswith('.'):
            fail(f'title ends with a full stop: {title!r}')
        if len(title) > 130:
            warn(f'title is {len(title)} characters')
        if not re.search(r'lean|formal|machine-checked', title, re.I):
            warn('title does not say what kind of result it is ("... in Lean 4" / "A formal proof of ...")')

    body = [l for l in lines if l.strip()]
    title_i = next((i for i, l in enumerate(lines) if l.startswith('# ')), None)
    block_i = next((i for i in range((title_i or 0) + 1, len(lines)) if lines[i].strip()), None)
    block = lines[block_i] if block_i is not None else ''
    title_block = ''
    if block_i is not None:
        j = block_i
        while j < len(lines) and lines[j].strip():
            title_block += lines[j] + ' '
            j += 1
    title_block = title_block.strip()
    if not (title_block.startswith('*') and title_block.endswith('*')):
        fail('line 3 is not a single italic title block (* ... *)')

    is_final = a.final or (not a.draft and not re.match(r'^\*Draft\b', title_block))
    if is_final:
        if not re.match(r'^\*Final version, \d{4}-\d{2}-\d{2}\.', title_block):
            fail(f'final title block must start "*Final version, YYYY-MM-DD." — found {title_block[:60]!r}')
        if VERSION.search(title_block) or re.search(r'\bdraft\b', title_block, re.I):
            fail('final title block carries a version token or the word "draft"')
        if not PIN.search(title_block):
            fail('final title block does not name the pinned commit in backticks')
        ok('title block: final')
    else:
        if not re.match(r'^\*Draft v\d+(?:\.\d+)*\s+—\s+\d{4}-\d{2}-\d{2}\.', title_block):
            fail(f'draft title block must start "*Draft vX.Y — YYYY-MM-DD." — found {title_block[:60]!r}')
        ok('title block: draft')

    # 2. version tokens in a final paper
    if is_final:
        prose = prose_only(flat)
        hits = [m.group(0) for m in VERSION.finditer(prose)
                if not re.fullmatch(r'v4(?:\.\d+)*', m.group(0), re.I)]   # Lean toolchain ids
        if hits:
            fail(f'version token(s) in a final paper: {sorted(set(hits))[:6]}')
        ok('no version token')

    # 3. abstract
    ai = next((i for i, (_, lvl, t) in enumerate(headings) if lvl == 2 and t.strip().lower() == 'abstract'), None)
    if ai is None:
        fail('no "## Abstract"')
    else:
        if h1 and headings[ai][0] < h1[0][0]:
            fail('abstract is not after the title')
        abs_body = section_body(headings, lines, ai)
        w = len(abs_body.split())
        if not (100 <= w <= 350):
            fail(f'abstract is {w} words (house range 100-350)')
        else:
            ok(f'abstract {w} words')
        if '[' in abs_body or '```' in abs_body:
            warn('abstract contains a citation bracket or a code block')

    # 4. numbered level-2 sections
    secs = [(i, t) for i, lvl, t in headings if lvl == 2 and i > (h1[0][0] if h1 else 0)]
    nums = []
    for i, t in secs:
        m = re.match(r'^(\d+)\.\s+\S', t)
        if m:
            nums.append((int(m.group(1)), t, i))
    if not nums:
        fail('no numbered level-2 sections')
    else:
        if nums[0][0] != 1:
            fail(f'first numbered section is {nums[0][0]}, not 1')
        for k in range(1, len(nums)):
            if nums[k][0] != nums[k - 1][0] + 1:
                fail(f'section numbering jumps: {nums[k - 1][0]} -> {nums[k][0]} ({nums[k][1]!r})')
        ok(f'{len(nums)} numbered sections, numbering contiguous')

    # 5. spine
    def find(pred):
        for idx, (_, lvl, t) in enumerate(headings):
            if pred(t.lower()):
                return idx
        return None

    intro = find(lambda t: re.match(r'^\d+\.\s+introduction\b', t) is not None)
    if intro is None:
        fail('no "N. Introduction" section')
    elif nums and nums[0][0] != 1 or (nums and not nums[0][1].lower().startswith('1. introduction')):
        fail(f'Introduction is not section 1 (first section: {nums[0][1]!r})')

    ver = find(lambda t: any(s in t for s in ('verification', 'what was checked',
                                              'method and verification', 'formal development')))
    if ver is None:
        fail('no verification section ("Verification" / "What was checked" / "Method and verification")')

    ai_h = find(lambda t: 'use of ai' in t)
    if ai_h is None:
        fail('no "Acknowledgements and use of AI" section')

    refs = find(lambda t: t.strip() == 'references')
    if refs is None:
        fail('no "## References"')
    else:
        ref_line = headings[refs][0]
        later = [i for i, t in secs if i > ref_line]   # secs holds heading line numbers
        if later:
            warn('References is not the last section')
        body_refs = section_body(headings, lines, refs)
        n = len([l for l in body_refs.splitlines()
                 if re.match(r'^\s*(?:[*-]|\d+\.)\s+\S', l)])
        if n < 3:
            fail(f'References has {n} entries (at least 3 required)')
        else:
            ok(f'{n} references')

    if find(lambda t: 'prior art' in t or 'related work' in t) is None:
        warn('no prior-art / related-work section heading (allowed only if §1 carries it)')
    if find(lambda t: any(s in t for s in ('limit', 'what is not claimed', 'what is not formalised'))) is None:
        warn('no limitations section (allowed as a subsection of the introduction)')

    # 6. AI paragraph, sentence by sentence, in order
    if ai_h is not None and os.path.exists(a.canonical):
        canon_src = open(a.canonical, encoding='utf-8').read()
        m = re.search(r'## Standard text.*?\n\n(.*?)\n\nLaTeX:', canon_src, re.S)
        if not m:
            warn(f'cannot parse the canonical statement in {a.canonical}')
        else:
            canon = [s for s in sentences(m.group(1))]
            body_ai = norm(section_body(headings, lines, ai_h))
            pos, missing = 0, []
            for s in canon:
                k = body_ai.find(s, pos)
                if k < 0:
                    missing.append(s[:70])
                else:
                    pos = k + len(s)
            if missing:
                fail('acknowledgements section does not carry the canonical AI statement verbatim; '
                     f'missing/altered: {missing[:2]}')
            else:
                ok('AI statement: canonical sentences present in order')
            for bad in ('openai', 'chatgpt', 'claude', 'gpt', 'gemini', 'llama', 'qwen', 'anthropic'):
                if bad in body_ai.lower():
                    fail(f'model or vendor name in the AI statement: {bad!r}')
    elif ai_h is not None:
        warn(f'canonical statement not found at {a.canonical}')

    # 8. placeholders
    for pat in ('TODO', 'TBD', 'FIXME', 'XXX'):
        if re.search(r'\b' + pat + r'\b', prose_only(flat)):
            fail(f'placeholder text in the paper: {pat!r}')
    for pat in ('lorem ipsum', 'citation needed'):
        if pat in flat.lower():
            fail(f'placeholder text in the paper: {pat!r}')

    # 9. Lean anchors, code blocks
    if a.lean_tree:
        files = {}
        for root, _, names in os.walk(a.lean_tree):
            for n in names:
                if n.endswith('.lean'):
                    files[n] = os.path.join(root, n)
        cache = {}

        def src_of(base):
            if base not in cache:
                cache[base] = (open(files[base], encoding='utf-8').read().splitlines()
                               if base in files else None)
            return cache[base]

        anchors = sorted(set(ANCHOR.findall(text)))
        for path, ln in anchors:
            base = os.path.basename(path)
            ls = src_of(base)
            if ls is None:
                fail(f'anchor {path}:{ln} — file not in the tree')
                continue
            n = int(ln)
            if not (1 <= n <= len(ls)):
                fail(f'anchor {path}:{ln} — line out of range ({len(ls)} lines)')
            elif not DECL.match(ls[n - 1]):
                fail(f'anchor {path}:{ln} — not a declaration: {ls[n - 1].strip()[:80]!r}')
        if anchors:
            ok(f'{len(anchors)} line anchors resolve to declarations')

        for path in sorted(set(re.findall(r'([A-Za-z0-9_][A-Za-z0-9_./-]*\.lean)(?!:)', text))):
            if ANCHOR.search(path + ':0'):
                continue
            if os.path.basename(path) not in files:
                fail(f'mentioned file not in the tree: {path}')

        allsrc = '\n'.join('\n'.join(src_of(b) or []) for b in files)
        blocks = []
        for m in re.finditer(r'```lean\n(.*?)```', text, re.S):
            before = text[:m.start()]
            att = re.findall(r'([A-Za-z0-9_][A-Za-z0-9_./-]*\.lean)(?::(\d+))?', before)
            blocks.append((m.group(1).rstrip('\n'), att[-1] if att else None))
        for i, (b, att) in enumerate(blocks, 1):
            if att is None:
                fail(f'lean block {i} — no source attribution')
                continue
            ls = src_of(os.path.basename(att[0]))
            if ls is None:
                fail(f'lean block {i} — {att[0]} not in the tree')
                continue
            src = '\n'.join(ls)
            pos, good = 0, True
            for part in [p.strip('\n') for p in re.split(r'^\s*…\s*$', b, flags=re.M)]:
                if not part.strip():
                    continue
                k = src.find(part, pos)
                if k < 0:
                    k = src.find(part)
                if k < 0:
                    good = False
                    break
                pos = k + len(part)
            if not good:
                fail(f'lean block {i} — not verbatim in {att[0]}')
        if blocks:
            ok(f'{len(blocks)} lean blocks quoted')

    # 10. pdf
    if a.pdf:
        if not os.path.exists(a.pdf):
            fail(f'pdf not found: {a.pdf}')
        else:
            name = os.path.basename(a.pdf)
            if is_final and VERSION.search(name):
                fail(f'final pdf file name carries a version token: {name}')
            try:
                info = subprocess.run(['pdfinfo', a.pdf], capture_output=True, text=True).stdout
                pages = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
            except Exception:
                pages, info = 0, ''
            if pages and pages < 5:
                fail(f'pdf is {pages} pages')
            elif pages:
                ok(f'pdf {pages} pages')
            txt = subprocess.run(['pdftotext', a.pdf, '-'], capture_output=True, text=True).stdout
            if is_final and re.search(r'\bdraft\s*v\d', txt, re.I):
                fail('pdf text still carries a draft version label')
            t = norm(title).lower()
            if t and norm(txt).lower().find(t[:40]) < 0:
                warn('pdf text does not open with the title')

    for m in oks:
        print(f'ok   {m}')
    for m in warns:
        print(f'WARN {m}')
    for m in fails:
        print(f'FAIL {m}')
    print(f'\n{len(fails)} failure(s), {len(warns)} warning(s)')
    if fails or (a.strict and warns):
        sys.exit(1)


if __name__ == '__main__':
    main()
