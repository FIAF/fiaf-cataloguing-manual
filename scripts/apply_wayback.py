
# apply wayback csv to markdown docs.

import pandas
import pathlib

path = pathlib.Path.cwd() / 'wayback-harvest.csv'
if not path.exists():
    raise Exception(f'{path} not found.')

df = pandas.read_csv(path)
for x in df.to_dict('records'):
    if x['status'] != 'found':
        continue

    refs = x['references']
    for ref in refs.split('|'):
        ref = ref.split(':')[0].strip()

        page = pathlib.Path.cwd().parent / ref
        if not page.exists():
            raise Exception(f'{page} not found.')

        text = page.read_text()
        text = text.replace(f'({x['source_url']})', f'({x['archive_url']})')
        with open(page, 'w') as out:
            out.write(text)
