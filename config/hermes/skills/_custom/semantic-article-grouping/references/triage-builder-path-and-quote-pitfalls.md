# Triage builder script pitfalls (validated 2026-11-12; §4 added 2026-11-25, blog-triage run 20261125T100016Z)

Two build-time (not parse-time / not runtime-logic) failures in the `/tmp/` builder script pattern.

## 1. Helper name collision with `open()` -> path doubling

Builder defines a short excerpt helper named `raw(name)` that internally does `open(RAW + name)`, while call sites pass absolute paths built as `RAW + "file.md"` (to feed `raw_path` too). Result:

```
FileNotFoundError: .../wiki/raw/articles//opt/data/ai-topics/wiki/raw/articles/simonwillison.net--....md
```

Fails during `D.append(make(...))` evaluation, i.e. at import time, deep inside the takes block -- easy to misread as a bad filename.

**Fix** - normalize inside the helper, not at every call site:

```python
def raw(name):
    p = name if name.startswith("/") else RAW + name
```

## 2. ASCII double-quote inside a CJK literal in metadata fields

The documented CJK blocker (`SyntaxError: invalid decimal literal`) is usually shown for `reason_ja` containing embedded ASCII double quotes. It fires identically for a quoted keyword inside a grep description:

```python
"reason_ja": "...grep \"Gemini\" de 0 hit..."   # SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

Note the *different* error message (`invalid syntax. Perhaps you forgot a comma?`) -- same root cause. Fix: drop the quotes or use Japanese brackets.

**Always gate** the builder with `python3 -c "import ast; ast.parse(open(f,encoding='utf-8').read())"` before executing, and expect to iterate 1-2 times on CJK string hygiene even for a clean-looking script.

## 4. `raw(None)` when a candidate's raw file was never saved (blog-triage, run 20261125T100016Z)

A checkpoint candidate may carry a `raw_path` whose file does NOT exist on disk (e.g. blog-ingest saved 19 of 20 candidates; one was recovered under a different filename, or a non-AI item was never persisted). Passing `None`/missing name into the `raw()` helper raises:

```
TypeError: can only concatenate str (not "NoneType") to str
```

This fires at `decisions.append(make(...))` time — it is a RUNTIME error, so the `ast.parse` gate passes it.

**Fix** — gate the helper itself so every decision still gets a non-empty `body_excerpt`:

```python
def raw(name):
    if not name:
        return "（rawファイル未取得 — blog-ingest側で保存されず）"
    p = RAW + name
    if not os.path.exists(p):
        return ""   # missing-on-disk fallback
```

The post-build field-completeness check (`missing_excerpt == []`) is what surfaces this — always run it after building, before archiving, since downstream requires `body_excerpt` on every decision.


After `patch` fixes a syntax error, the lint section of the `patch` response may still report the ORIGINAL line/column error ("Pre-existing lint errors - this edit didn't introduce new ones"). Do not chase it - re-lint with `ast.parse` via terminal, which is authoritative.
