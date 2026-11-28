"""Apply reviewed, key-specific translations without removing legacy keys."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
target = root / 'frontend/src/locales/de/translation.json'
en = json.loads((root / 'frontend/src/locales/en/translation.json').read_text(encoding='utf-8'))
de = json.loads(target.read_text(encoding='utf-8'))
def translate_descriptors(source, dictionary):
    if isinstance(source, dict):
        return {key: translate_descriptors(value, dictionary) for key, value in source.items()}
    return dictionary[source]

dictionary_path = root / 'descriptor-values-de.json'
if dictionary_path.exists():
    dictionary = json.loads(dictionary_path.read_text(encoding='utf-8'))
    translated = translate_descriptors(en['documents']['descriptors'], dictionary)
    # Preserve any legacy German keys even within descriptor objects.
    def merge(destination, source):
        for key, value in source.items():
            if isinstance(value, dict):
                merge(destination.setdefault(key, {}), value)
            else:
                destination[key] = value
    merge(de.setdefault('documents', {}).setdefault('descriptors', {}), translated)
for source in sorted((root / 'translations-de').glob('*.json')):
    for key, value in json.loads(source.read_text(encoding='utf-8')).items():
        original, destination = en, de
        segments = key.split('.')
        for segment in segments[:-1]:
            original = original[segment]
            destination = destination.setdefault(segment, {})
        assert isinstance(original[segments[-1]], str), key
        destination[segments[-1]] = value
target.write_text(json.dumps(de, ensure_ascii=False, indent=4) + '\n', encoding='utf-8')
