"""Bind the reviewed manuscripts to the historical Global and Pedagogical batches."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

global_commits = {
    'a': '883eae4f5eb722e2c4af10097282157dafcddfac',
    'b': 'bfd6ab50ed3e832759459e08140303cd5a2d3c1e',
    'c': 'f06d76649dfcaeb9e14312f92b1f6a4eccf2391a',
    'd': 'fc39ad6a841662de7a4f4fe841af5e0ed06ef726',
}
pedagogical_commits = {
    'a': 'ecdbffd7fc50d09ae0b0784b05643bea3948d5a0',
    'b': 'b8dc79543c06f960834dd3203c77397d6f0b418d',
    'c': '26e09ca893d576e4b28886afb59e2a3f6f3cf882',
    'd': '48d92659ac9c46dcba371d1f36e789c6154a643c',
}
p_start = pedagogical_commits['d']

def at(commit, path):
    return subprocess.check_output(['git', 'show', f'{commit}:{path}'])

def digest(data):
    return sha256(data).hexdigest()

for group in 'abcd':
    p_base = Path(f'audits/pedagogical-review/batch-p{group}')
    g_root = Path('audits/global-review')
    g_base = g_root / f'batch-{group}'
    g_commit, p_commit = global_commits[group], pedagogical_commits[group]
    g_entries = json.loads(at(g_commit, g_base / 'evidence-hashes.json'))['sha256']
    p_entries = json.loads(at(p_commit, p_base / 'evidence-hashes.json'))['sha256']
    for name, expected in g_entries.items():
        assert digest(at(g_commit, g_root / name)) == expected, name
    for name, expected in p_entries.items():
        assert digest(at(p_commit, name)) == expected, name
    g_bindings = json.loads(at(g_commit, g_base / 'source-bindings.json'))['test_inputs_sha256']
    p_bindings = json.loads(at(p_commit, p_base / 'source-bindings.json'))['test_inputs_sha256']
    units = ([f'src/appendices/{unit}.html' for unit in 'abcdefgh'] if group=='d' else
             [f'src/chapters/{n:02}.html' for n in range(1+10*'abc'.index(group),11+10*'abc'.index(group))])
    for unit in units:
        assert digest(at(g_commit, unit)) == g_bindings[unit], unit
        assert digest(at(p_start, unit)) == digest(at(p_commit, unit)) == p_bindings[unit], unit
    print(f'{group.upper()}: {len(g_entries)} Global and {len(p_entries)} Pedagogical artifacts, {len(units)} source matches per stage.')
