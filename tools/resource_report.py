"""Count review requests in the first 90 days from a private Formspree CSV."""
import argparse
import csv
from collections import Counter
from datetime import date, timedelta

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("csv_file")
parser.add_argument("launch", type=date.fromisoformat, help="YYYY-MM-DD")
parser.add_argument("--date-column", help="Column with ISO date or timestamp")
args = parser.parse_args()
end = args.launch + timedelta(days=90)
counts = Counter()
with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)
    headers = reader.fieldnames or []
    column = args.date_column or next((key for key in headers if key.lower() in
        ('created_at', 'created at', 'submitted at', 'submitted_at', 'date', 'timestamp')), None)
    if column not in headers or not {'request', 'resource', 'resource_status'} <= set(headers):
        parser.error('Expected request, resource, resource_status and an ISO date column. Use --date-column to specify the date header.')
    for row in reader:
        if row['request'] != '30-minute financial health review':
            continue
        try:
            day = date.fromisoformat(row[column][:10])
        except (TypeError, ValueError):
            parser.error(f'Expected YYYY-MM-DD at the start of the date on row {reader.line_num}')
        if not args.launch <= day < end:
            continue
        tool = row['resource']
        if tool not in ('salon', 'contractor', 'trades', 'practice', 'seasonal'):
            tool = 'unattributed'
        status = row['resource_status']
        source_name = row.get('utm_source')
        counts[tool, status if status in ('viewed','edited','completed') else '-',
               source_name if source_name in ('linkedin','facebook','google_business') else 'other/direct'] += 1
print(f'{args.launch} through {end - timedelta(days=1)} | {sum(counts.values())} review requests')
for group, total in sorted(counts.items()):
    print(*group, total, sep=' | ')
