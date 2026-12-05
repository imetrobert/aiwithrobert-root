#!/usr/bin/env python3
"""Offline test of scripts/apply_changes.py (the change-file robot). Run: python3 scripts/test_apply_changes.py"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT = os.path.join(HERE, 'apply_changes.py')
fails = []

def repo(files, changes):
    d = tempfile.mkdtemp()
    for p, t in files.items():
        os.makedirs(os.path.dirname(os.path.join(d, p)) or d, exist_ok=True)
        open(os.path.join(d, p), 'w').write(t)
    os.makedirs(os.path.join(d, 'changes'), exist_ok=True)
    for n, t in changes.items():
        open(os.path.join(d, 'changes', n), 'w').write(t)
    return d

def run(d, check=''):
    r = subprocess.run([sys.executable, ROBOT, '--repo-root', d] + (['--check', check] if check else []), capture_output=True, text=True)
    return r.returncode, r.stdout

def read(d, p):
    return open(os.path.join(d, p)).read()

def ok(name, cond):
    print(('  ok   ' if cond else '  FAIL ') + name)
    if not cond: fails.append(name)

# 1. replace, new file, append in one change file
d = repo({'index.html': '<h1>Hello</h1>\n<p>Price $60</p>\n', 'docs/HISTORY.md': '# History\n'},
         {'fix.txt': '@@@ FILE: index.html\n@@@ FIND\n<p>Price $60</p>\n@@@ REPLACE\n<p>Price $65</p>\n@@@ END\n\n'
                     '@@@ NEW FILE: docs/new.md\nHello\n@@@ END\n@@@ APPEND: docs/HISTORY.md\n- price to 65\n@@@ END\n'})
code, out = run(d)
ok('applies a replace', '$65' in read(d, 'index.html') and '$60' not in read(d, 'index.html'))
ok('creates a new file', read(d, 'docs/new.md') == 'Hello\n')
ok('appends', read(d, 'docs/HISTORY.md').endswith('- price to 65\n'))
ok('moves to applied', any(f.endswith('fix.txt') for f in os.listdir(os.path.join(d, 'changes', 'applied'))) and code == 0)
ok('lists changed files', 'index.html' in read(d, '.robot-changed'))

# 2. FIND missing -> nothing changed, moved to failed with a reason and a hint
d = repo({'a.txt': 'alpha\nbeta\n', 'b.txt': 'keep\n'},
         {'x.txt': '@@@ FILE: b.txt\n@@@ FIND\nkeep\n@@@ REPLACE\nchanged\n@@@ END\n@@@ FILE: a.txt\n@@@ FIND\nbetta\n@@@ REPLACE\ngamma\n@@@ END\n'})
code, out = run(d)
ok('all or nothing: first edit undone', read(d, 'b.txt') == 'keep\n')
ok('failed exit code', code == 1)
why = [f for f in os.listdir(os.path.join(d, 'changes', 'failed')) if f.endswith('.why.txt')]
ok('failure note written with closest line', why and 'closest line' in read(d, 'changes/failed/' + why[0]) and 'beta' in read(d, 'changes/failed/' + why[0]))

# 3. FIND twice -> refused
d = repo({'a.txt': 'x\nx\n'}, {'x.txt': '@@@ FILE: a.txt\n@@@ FIND\nx\n@@@ REPLACE\ny\n@@@ END\n'})
code, out = run(d)
ok('duplicate FIND refused', code == 1 and read(d, 'a.txt') == 'x\nx\n' and 'found 2 times' in out)

# 4. trailing spaces and Windows line endings tolerated
d = repo({'a.txt': 'one  \ntwo\n'}, {'x.txt': '@@@ FILE: a.txt\r\n@@@ FIND\r\none\r\ntwo\r\n@@@ REPLACE\r\nthree\r\n@@@ END\r\n'})
code, out = run(d)
ok('tolerates trailing spaces and CRLF', code == 0 and read(d, 'a.txt') == 'three\n')

# 5. checks fail -> undone
d = repo({'a.txt': 'ok\n'}, {'x.txt': '@@@ FILE: a.txt\n@@@ FIND\nok\n@@@ REPLACE\nbad\n@@@ END\n'})
code, out = run(d, check='grep -q ok a.txt')
ok('failing checks undo the edit', code == 1 and read(d, 'a.txt') == 'ok\n' and 'checks failed' in out)

# 6. forbidden paths and junk text
d = repo({}, {'x.txt': '@@@ NEW FILE: .github/workflows/x.yml\nname: x\n@@@ END\n'})
code, out = run(d)
ok('workflow files refused', code == 1 and not os.path.exists(os.path.join(d, '.github')))
d = repo({'a.txt': 'a\n'}, {'x.txt': 'Here is your fix:\n```\n@@@ FILE: a.txt\n@@@ FIND\na\n@@@ REPLACE\nb\n@@@ END\n```\nUpload it to changes/.\n'})
code, out = run(d)
ok('text and fences outside the blocks are ignored', code == 0 and read(d, 'a.txt') == 'b\n')
d = repo({'a.txt': 'a\n'}, {'x.txt': '@@@ FILE: ../a.txt\n@@@ FIND\na\n@@@ REPLACE\nb\n@@@ END\n'})
code, out = run(d)
ok('paths outside the repo refused', code == 1)

# 6b. REPLACE ALL: whole values only, counts, nothing found = refused
d = repo({'a.html': 'In-home $65/hr, big $650, "price": "65", 165$\n', 'b.js': "fr: '65$/h' and '65 $/h'\n"},
         {'x.txt': '@@@ REPLACE ALL IN: a.html, b.js\n@@@ FIND\n$65\n@@@ REPLACE\n$70\n@@@ END\n'
                   '@@@ REPLACE ALL IN: b.js a.html\n@@@ FIND\n65$\n@@@ REPLACE\n70$\n@@@ END\n'
                   '@@@ REPLACE ALL IN: a.html\n@@@ FIND\n"price": "65"\n@@@ REPLACE\n"price": "70"\n@@@ END\n'})
code, out = run(d)
ok('replace all: whole values only', code == 0 and read(d, 'a.html') == 'In-home $70/hr, big $650, "price": "70", 165$\n')
ok('replace all: french form', read(d, 'b.js') == "fr: '70$/h' and '65 $/h'\n")
ok('replace all: counts reported', '1 x "$65" -> "$70" in a.html' in out)
d = repo({'a.html': 'nothing here\n'}, {'x.txt': '@@@ REPLACE ALL IN: a.html\n@@@ FIND\n$65\n@@@ REPLACE\n$70\n@@@ END\n'})
code, out = run(d)
ok('replace all: nothing found is refused', code == 1 and 'found "$65" nowhere' in out)

# 6c. REPLACE ALL with a wildcard: files without the text are fine, at least one hit needed
d = repo({'index.html': '<button>Show my plan</button> EXACT {"Show my plan": "Voir mon plan"}\n', 'scripts/test_a.py': "assert 'Show my plan' in x\n", 'scripts/test_b.py': 'nothing\n'},
         {'x.txt': '@@@ REPLACE ALL IN: index.html, scripts/*.py\n@@@ FIND\nShow my plan\n@@@ REPLACE\nSee my plan\n@@@ END\n'})
code, out = run(d)
ok('wildcard replace all', code == 0 and 'See my plan' in read(d, 'scripts/test_a.py') and read(d, 'index.html').count('See my plan') == 2)

# 6d. REPLACE ALL: a listed file missing in this repo is skipped and reported (sibling planners differ);
#     all listed files missing is still refused
d = repo({'index.html': '<b>Save as My Rules</b>\n'},
         {'x.txt': '@@@ REPLACE ALL IN: index.html, docs/guide/en.md\n@@@ FIND\nSave as My Rules\n@@@ REPLACE\nSave my rules\n@@@ END\n'})
code, out = run(d)
ok('replace all: missing listed file skipped', code == 0 and 'Save my rules' in read(d, 'index.html') and 'skipped docs/guide/en.md' in out)
d = repo({'index.html': 'x\n'}, {'x.txt': '@@@ REPLACE ALL IN: nope.html, docs/none.md\n@@@ FIND\nx\n@@@ REPLACE\ny\n@@@ END\n'})
code, out = run(d)
ok('replace all: every listed file missing is refused', code == 1 and 'does not exist' in out and read(d, 'index.html') == 'x\n')

# 6e. FIND that lost its indentation: matched when unique, REPLACE re-indented by the same amount
src = 'function a() {\n    if (x) {\n        return 1;\n    }\n}\n'
d = repo({'a.js': src}, {'x.txt': '@@@ FILE: a.js\n@@@ FIND\nif (x) {\n    return 1;\n}\n@@@ REPLACE\nif (x) {\n    return 2;\n}\n@@@ END\n'})
code, out = run(d)
ok('lost indentation: matched and re-indented', code == 0 and read(d, 'a.js') == src.replace('return 1', 'return 2') and 'lost its indentation' in out)
d = repo({'a.js': '  go();\n    go();\n'}, {'x.txt': '@@@ FILE: a.js\n@@@ FIND\ngo();\n@@@ REPLACE\nstop();\n@@@ END\n'})
code, out = run(d)
ok('lost indentation: two candidates refused', code == 1 and read(d, 'a.js') == '  go();\n    go();\n')
d = repo({'a.py': 'if a:\n    x = 1\n        y = 2\n'}, {'x.txt': '@@@ FILE: a.py\n@@@ FIND\nx = 1\ny = 2\n@@@ REPLACE\nx = 3\ny = 4\n@@@ END\n'})
code, out = run(d)
ok('lost indentation: uneven indentation refused', code == 1)

# 7. nothing waiting
d = repo({}, {})
code, out = run(d)
ok('no change files is fine', code == 0)

print('\nOK: change-file robot' if not fails else f'\n{len(fails)} problem(s)')
sys.exit(1 if fails else 0)
