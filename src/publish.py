"""Publishes index.html, and nothing else, to GitHub Pages (the gh-pages branch).
Run: python src/build.py, then python src/publish.py"""
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
def git(*a, data=None): return subprocess.run(['git', *a], cwd=ROOT, input=data, capture_output=True, check=True).stdout.decode().strip()
page = git('hash-object', '-w', '--no-filters', 'index.html')
empty = git('hash-object', '-w', '--stdin', data=b'')
tree = git('mktree', data=f'100644 blob {empty}\t.nojekyll\n100644 blob {page}\tindex.html\n'.encode())
old = subprocess.run(['git', 'rev-parse', '-q', '--verify', 'refs/heads/gh-pages'], cwd=ROOT, capture_output=True).stdout.decode().strip()
commit = git('commit-tree', tree, *(['-p', old] if old else []), '-m', 'Publish mockup from ' + git('rev-parse', '--short', 'HEAD'))
git('update-ref', 'refs/heads/gh-pages', commit); git('push', 'origin', 'gh-pages'); print('published', commit[:7])
