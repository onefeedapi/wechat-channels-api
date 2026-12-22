import unittest
from unanswered import select


class TestQuestions(unittest.TestCase):
    def test_questions(self):
        row = dict(video_id='01', comment_id='003', text='有字幕吗？', reply_count='0')
        rows = [row, row, dict(row, video_id='02', text='Subtitles?')]
        self.assertEqual(list(select(rows)), [('01','003','有字幕吗？'),('02','003','Subtitles?')])

    def test_unknown_and_answered(self):
        row = dict(video_id='01', comment_id='003', text='有字幕吗？', reply_count='')
        self.assertEqual(list(select([row, dict(row, reply_count='2'), dict(row, reply_count='0', text='谢谢')])), [])
