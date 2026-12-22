"""Extract likely questions with zero recorded replies from local CSV."""
import csv
import sys


def select(rows):
    seen = set()
    for row in rows:
        key = (row['video_id'], row['comment_id'])
        if not all(key) or key in seen or row['reply_count'].strip() != '0':
            continue
        text = row['text'].strip()
        if text.endswith(('?', '？', '吗', '么', '呢')):
            seen.add(key)
            yield (*key, text)


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as source:
        out = csv.writer(sys.stdout)
        out.writerow(['video_id', 'comment_id', 'text'])
        out.writerows(select(csv.DictReader(source)))
