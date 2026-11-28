"""Read-only catalogue audit. Run python check-de.py; exits nonzero on defects."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
duplicates = []
def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            duplicates.append(key)
        result[key] = value
    return result

def flatten(value, prefix=''):
    if isinstance(value, dict):
        return {p: v for k, child in value.items()
                for p, v in flatten(child, f'{prefix}.{k}' if prefix else k).items()}
    return {prefix: value}

def read(lang):
    return flatten(json.loads((root / f'frontend/src/locales/{lang}/translation.json').read_text(encoding='utf-8'), object_pairs_hook=pairs))

en, de = read('en'), read('de')
allowed = set(json.loads((root / 'identical-de.json').read_text(encoding='utf-8'))['values'])
shared = en.keys() & de.keys()
def containers(value, path=''):
    result = {path: type(value).__name__}
    if isinstance(value, dict):
        for key, child in value.items():
            result.update(containers(child, f'{path}.{key}' if path else key))
    return result

trees = [containers(json.loads((root / f'frontend/src/locales/{lang}/translation.json').read_text(encoding='utf-8'))) for lang in ['en', 'de']]
def syntax(value):
    return sorted(re.findall(r'{{.*?}}|</?[A-Za-z0-9]+(?:\s[^<>]*?)?/?>|\$t\([^)]*\)', value))

report = {
    'english_leaves': len(en), 'german_leaves': len(de),
    'shared': len(shared), 'duplicates': duplicates,
    'missing': sorted(en.keys() - de.keys()),
    'extra_preserved_pending_usage_review': sorted(de.keys() - en.keys()),
    'identical_needs_context_review': sorted(k for k in shared if en[k] == de[k]),
    'identical_unapproved': sorted(k for k in shared if en[k] == de[k] and de[k] not in allowed),
    'empty': sorted(k for k, v in de.items() if v == ''),
    'type_mismatch': sorted(k for k in shared if type(en[k]) is not type(de[k])),
    'structure_mismatch': sorted(k for k in trees[0] if k in trees[1] and trees[0][k] != trees[1][k]),
    'syntax_mismatch': sorted(k for k in shared if isinstance(en[k], str) and isinstance(de[k], str) and syntax(en[k]) != syntax(de[k])),
    'replacement_character': sorted(k for k, v in de.items() if isinstance(v, str) and '\ufffd' in v),
    'plural_keys': sorted(k for k in en if re.search(r'_(zero|one|two|few|many|other)$', k)),
}
(root / 'translation-audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: len(v) if isinstance(v, list) else v for k, v in report.items()}, indent=2))
raise SystemExit(int(any(report[k] for k in ['duplicates', 'missing', 'empty', 'type_mismatch', 'structure_mismatch', 'syntax_mismatch', 'replacement_character', 'identical_unapproved'])))
