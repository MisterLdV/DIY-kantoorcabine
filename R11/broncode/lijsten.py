"""Schrijf de lijsten van de handleiding naar build/lijsten."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'build' / 'lijsten'


def write_table(name, columns, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / name).open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(columns)
        writer.writerows(rows)


def main():
    data = json.loads((ROOT / 'broncode/data/cabine.json').read_text(encoding='utf-8'))
    write_table('BOM.csv', ['Code', 'Artikelnummer', 'Product', 'Aantal', 'Eenheid',
                            'Bestemming', 'Bouwcenter Meijer'], data['order'])

    rows = []
    for stock, length, parts, rest in data['plan']:
        assert length == sum(size + 4 for _, size in parts) + rest
        rows.append([stock, length, ' + '.join(f'{code} ({size})' for code, size in parts),
                     len(parts), 4 * len(parts), rest])
    write_table('Balken.csv', ['Balk', 'Kooplengte (mm)', 'Volgorde met zaaglengte (mm)',
                               'Sneden', 'Zaagverlies (mm)', 'Rest (mm)'], rows)

    boards = data['boards']
    assert len({row[0] for row in boards}) == 11 and len(boards) == 15
    assert 1220 - sum(b[4] + 4 for b in boards if b[0] == 'B08') == 71
    assert all(1220 - b[4] - 4 == 321 for b in boards if b[1] in ('C-B01','C-B02'))
    write_table('Platen.csv', ['Koopplaat 2440 × 1220', 'Onderdeel', 'Dikte (mm)',
                               'Lengte (mm)', 'Breedte (mm)', 'Opmerking'], boards)


if __name__ == '__main__':
    main()
