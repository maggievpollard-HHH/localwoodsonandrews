"""Compare question-style searches in a Search Console Queries.csv with guide headings."""
import argparse
import csv
import re
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('queries', type=Path)
args = parser.parse_args()
guide = Path(__file__).with_name('questions.txt').read_text()
questions = [line.split('|')[0] for line in guide.splitlines() if '?|' in line]
ignored = set('how when what why who where which can should could would do does will is are am i we my your the a an from of to if with for in and on business small'.split())

def terms(text):
    return set(re.findall(r'[a-z0-9]+', text.lower())) - ignored

def nearest(query):
    words = terms(query)
    scores = []
    for question in questions:
        other = terms(question)
        if len(words & other) >= 2:
            scores.append((len(words & other) / len(words | other), question))
    return max(scores)[1] if scores else 'Review as a potential new topic'

with args.queries.open(encoding='utf-8-sig', newline='') as file:
    rows = csv.DictReader(file)
    query_key = next((key for key in rows.fieldnames or [] if key in ('Top queries','Query','Queries')), None)
    if not query_key or not {'Impressions','Clicks'} <= set(rows.fieldnames):
        parser.error('Use the English Search Console Queries.csv export with query, Clicks and Impressions columns.')
    matches = []
    for row in rows:
        query = row[query_key].strip()
        if re.match(r'^(how|why|when|what|where|who|which|can|should|could|would|do|does|is|are|will)\b', query, re.I) or query.endswith('?'):
            matches.append((int(row['Impressions'].replace(',','')), row['Clicks'], query))
print('Impressions | Clicks | Search query | Possible matching question')
for impressions, clicks, query in sorted(matches, reverse=True):
    print(impressions, clicks, query, nearest(query), sep=' | ')
