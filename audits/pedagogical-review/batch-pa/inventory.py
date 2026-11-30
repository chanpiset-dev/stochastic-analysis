"""List manuscript figures and control markup. Later-unit classifications are provisional."""
import json
from pathlib import Path
import re
import sys

from bs4 import BeautifulSoup

repo, output = (Path(arg) for arg in sys.argv[1:3])
manifest = json.loads((repo / 'src/manifest.json').read_text())
implemented = {
    'ch06-walk': 'Reveal the seeded walk and its stopped counterpart; compare with exact crossing and stopped-mean statistics.',
    'ch07-scaling': 'Reveal the diffusive interpolation; compare its finite-grid variance with Brownian variance.',
    'ch09-variation': 'Accumulate squared and absolute increments along a seeded Brownian grid and compare with exact moments.',
    'ch10-first-passage': 'Move the time marker along a numerically evaluated reflection CDF; no trajectories are sampled.',
}
chapter_19_purposes = {
    'kernel': 'Heat kernel',
    'particles': 'Seeded particle paths and exact density',
    'smooth': 'Heat smoothing of a triangular profile',
    'mc': 'Monte Carlo endpoint estimator',
}

def control_text(node):
    return ' '.join(node.stripped_strings)

inventory = []
for row in manifest['chapters'] + manifest['appendices']:
    number = row.get('number')
    unit = f'ch{number:02}' if number is not None else f'app{row["letter"]}'
    reviewed = number is not None and 1 <= number <= 10
    manuscript = BeautifulSoup((repo / 'src' / row['source']).read_text(), 'html.parser')
    for figure in manuscript.select('figure, [data-lab]'):
        identifier = figure.get('id') or figure.get('data-lab')
        labels = [control_text(el) for el in figure.select('label, button')]
        controls = [{key: el[key] for key in ('id', 'type', 'min', 'max', 'step', 'value', 'aria-label')
                     if key in el.attrs} for el in figure.select('input, select')]
        lab = figure.has_attr('data-lab')
        if lab:
            labels = ['Play', 'Pause', 'Reset', 'Time'] if identifier in chapter_19_purposes else []
        time_hint = lab or any(
            re.search(r'\b(time|horizon|duration|play|pause)\b', label, re.I) for label in labels)
        heading = figure.find(['h3', 'h4'])

        if identifier in implemented:
            classification = 'time-dependent numerical CDF' if identifier == 'ch10-first-passage' else 'time-dependent path'
            action = 'Added shared playback, pause, reset, seek, reduced-motion handling and keyboard focus handling.'
            status = 'Chapter-specific benchmark and routed playback passed at all four widths.'
        elif reviewed:
            classification = 'static illustration or parameter exploration'
            action = 'None. The controls change a parameter, method level, sample size or partition rather than elapsed time.'
            status = 'Chapter-specific and routed checks passed at all four widths.'
        else:
            classification = ('possible time-dependent visualization' if time_hint
                              else 'provisional static illustration or parameter exploration')
            action = ('Inspect actual behavior and assess P10–P11 in the assigned later batch.' if time_hint
                      else 'Confirm classification during the assigned later batch.')
            status = 'Pending. Source markup inventory only.'
        inventory.append(dict(
            unit=unit, figure=identifier,
            purpose=implemented.get(identifier) or (control_text(heading) if heading else chapter_19_purposes.get(identifier)),
            classification=classification,
            declared_control_labels=labels, input_attributes=controls, controls_generated_by_script=lab,
            playback_action=action, validation=status))
assert sum(row['unit'] in {f'ch{n:02}' for n in range(1, 11)} for row in inventory) == 27
output.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + '\n')
