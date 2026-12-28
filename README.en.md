# WeChat Channels comment export and transcription

[Download instructions · 批量转写与评论 CSV](https://github.com/onefeedapi/onefeedapi-python/blob/main/exporters/RESEARCH.md) — start with one video ID for comments or a text file of public share links for transcripts. Preview the budget locally and resume interrupted batches without starting over.

Agent workflows · `npx skills add onefeedapi/skills --skill wechat-channels-transcript` or `npx skills add onefeedapi/skills --skill wechat-channels-buying-questions`

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

### [Which questions have no recorded replies?](https://onefeedapi.com/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-channels-api)

Run `python3 examples/workflow/unanswered.py examples/workflow/expected.csv` from the repository root. Expect a header only. The first question has two replies and the third has no count. Set the last field of row 03 to zero to see the timeline question. The local filter deduplicates per video and comment ID. Review punctuation-based matches manually.

<!-- task-install -->

## Compare two snapshots of one video

[Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-channels-snapshot)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-snapshot
```

Use the sample only. Video A had 18 shares and 6 saves yesterday. Today it has 23 shares and no save count. Report five additional shares and leave the change in saves unknown.

<details>
<summary>Other tasks — choose one command</summary>

[wechat-channels-buying-questions](https://github.com/onefeedapi/skills/tree/main/wechat-channels-buying-questions)

`npx skills add onefeedapi/skills --skill wechat-channels-buying-questions`

[channels-answer-gaps](https://github.com/onefeedapi/skills/tree/main/channels-answer-gaps)

`npx skills add onefeedapi/skills --skill channels-answer-gaps`

</details>

<!-- /task-install -->

## [Export top-level WeChat Channels comments to CSV](examples/workflow/README.md)

To review questions about captions, copy the numeric video ID from the video detail response into `video_id` as a string. A share URL is not a video ID. Two sample pages contain four records and three distinct comment IDs.

```sh
python3 examples/workflow/runner.py
```

For an interview edit, check the first subtitle boundary at 2.5 seconds. When a live response says processing, keep the job private and poll after the suggested delay. Resubmitting the URL can create a separate charge. Use timestamps only when provided.

## Try the example and check the result

Run from the repository root.
```sh
python3 transcript.py --demo --out demo-subtitles
```
Keep the job private while processing. The placeholder below cannot retrieve a task. Read subtitles from ext.srt when available.
```json
{
  "data": {
    "item": {
      "status": "processing",
      "job": "<PRIVATE_JOB>",
      "retry_after_seconds": 5
    }
  }
}
```

```json
{
  "data": {
    "item": {
      "text": "先把咖啡豆磨成粗粉。",
      "ext": {
        "srt": "1\n00:00:00,000 --> 00:00:02,500\n先把咖啡豆磨成粗粉。"
      }
    }
  }
}
```
First record from the [input fixture](sample.json).
```json
{
  "id": "0",
  "author": {
    "id": "a"
  }
}
```
Computed report excerpt
```json
{
  "author": "a",
  "videos": [
    "0",
    "1"
  ],
  "count": 2
}
```

## Endpoint reference

- [WeChat Channels video search](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_en)
- [WeChat Channels video transcript](https://onefeedapi.com/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_en&capability=wechat_channels.videos.transcript.get) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_en)

## [Resume a transcript](skills/wechat-channels-transcript/SKILL.md)

If the first response contains a job token, retain it. Poll that job after the suggested delay instead of uploading the link again. Live lookups require the OneFeedAPI MCP service and cost approval.

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

[OneFeedAPI Skills](https://github.com/onefeedapi/skills/tree/main/wechat-channels-transcript) · [MIT (wechat-channels-transcript)](skills/wechat-channels-transcript/LICENSE)
