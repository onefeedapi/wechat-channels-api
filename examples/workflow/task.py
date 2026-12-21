from datetime import datetime
import re


def consume(job, response, state, config):
    for item in response['data']['items']:
        if not item.get('id'):
            raise ValueError('Missing record ID')
        row = project(item, config)
        if row is not None:
            state['rows'].setdefault(str(item['id']), row)
    page = response['page']
    if page['has_more'] is False:
        return True
    cursor = page['next_cursor']
    if not cursor or cursor in state['seen']:
        raise ValueError('Missing or repeated cursor')
    state['cursor'] = cursor
    state['seen'].append(cursor)
    if page.get('cursor_expires_at'):
        state['expires'] = datetime.fromisoformat(page['cursor_expires_at'].replace('Z', '+00:00')).timestamp()
    return False


def files(folder, state, save):
    pass

NAME = 'channels-comments'
COLUMNS = 'video_id comment_id text published_at likes reply_count'.split()


def plan(c):
    if not re.fullmatch('[0-9]{1,24}', c['video_id']):
        raise ValueError('Use a numeric video ID as a string')
    return [('wechat_channels/videos/comments/list', {'id': c['video_id']}, '0.02')]


def project(item, c):
    m = item.get('metrics') or {}
    return dict(video_id=c['video_id'], comment_id=item['id'], text=item['text'],
                published_at=item.get('published_at'), likes=m.get('likes'), reply_count=m.get('comments'))
