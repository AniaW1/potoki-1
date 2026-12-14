#!/usr/bin/env python
'''
Użycie:
    download.py --input input/data_id.tsv --organism ... \
                --output output/proteomes/....tsv
'''

import argparse
import csv
import shutil
import urllib.request

# Kolumny pobierane z UniProt: identyfikator, długość białka,
# lokalizacja w komórce, GO (składnik komórki), sekwencja
FIELDS = 'accession,length,cc_subcellular_location,go_c,sequence'
URL = ('https://rest.uniprot.org/uniprotkb/stream'
       '?format=tsv&fields={fields}&query=proteome:{proteome}')


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--table', required=True,
        help='Tabela organizmów (TSV) z kolumnami organism i proteome')
    parser.add_argument('--organism', required=True,
        help='Krótka nazwa organizmu z kolumny organism')
    parser.add_argument('--output', required=True,
        help='Plik wynikowy (TSV z białkami)')
    return parser.parse_args()


def main():
    args = parse_args()

    # Znalezienie w tabeli wiersza z danym organizmem
    with open(args.table) as f:
        rows = {row['organism']: row for row in csv.DictReader(f, delimiter='\t')}
    if args.organism not in rows:
        raise SystemExit(f'Brak organizmu {args.organism} w tabeli {args.table}')
    proteome = rows[args.organism]['proteome']

    # Pobranie proteomu z UniProt i zapis do pliku
    url = URL.format(fields=FIELDS, proteome=proteome)
    print(f'Pobieram {args.organism} ({proteome}): {url}')
    with urllib.request.urlopen(url) as response, open(args.output, 'wb') as out:
        shutil.copyfileobj(response, out)
    print('Gotowe')


if __name__ == '__main__':
    main()