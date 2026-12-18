"""Export a WeChat Channels transcript as UTF-8 and SubRip."""
import argparse
import time
from pathlib import Path
from budget import execute, options, start

OP = 'wechat_channels.videos.transcript.get'
SAMPLE = {'text': '先把咖啡豆磨成粗粉。再倒入热水，等待三分钟。',
          'ext': {'srt': '1\n00:00:00,000 --> 00:00:02,500\n先把咖啡豆磨成粗粉。\n\n2\n00:00:02,500 --> 00:00:06,000\n再倒入热水，等待三分钟。\n'}}


def fetch(b, params, polls, wait=time.sleep):
    for i in range(polls + 1):
        item = b.call(OP, dict(params, view='full'))['data']['item']
        if not item:
            raise ValueError('Empty transcript')
        if item.get('status') != 'processing':
            return item
        if i == polls or not item.get('job'):
            raise ValueError('Polling limit reached or missing job')
        params = {'job': item['job']}
        delay = int(item.get('retry_after_seconds') or 5)
        if not 1 <= delay <= 300:
            raise ValueError('Invalid retry delay')
        wait(delay)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options(parser)
    parser.add_argument('--out', type=Path, default=Path('transcript'))
    parser.add_argument('--max-polls', type=int, default=10)
    source = parser.add_mutually_exclusive_group()
    for key in ['url', 'export-id', 'id', 'job']:
        source.add_argument('--' + key)
    a = parser.parse_args()
    if not 0 <= a.max_polls <= 60:
        parser.error('Choose 0–60 polls')
    params = {k:vars(a)[k] for k in ('url','export_id','id','job') if vars(a)[k]}
    b = start(a, 1 + a.max_polls)
    if a.dry_run:
        return
    if bool(b) != bool(params):
        parser.error('Live mode requires both --live and one source')
    a.out.mkdir(mode=0o700)
    item = fetch(b, params, a.max_polls) if b else SAMPLE
    (a.out/'video.txt').write_text(item['text'], encoding='utf-8')
    srt = (item.get('ext') or {}).get('srt')
    if not srt:
        raise ValueError('Text saved. No SRT returned')
    (a.out/'video.srt').write_text(srt, encoding='utf-8')


if __name__ == '__main__':
    execute(main)
