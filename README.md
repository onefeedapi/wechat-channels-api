# 视频号一级评论导出与视频转文字 · WeChat Channels comment export and transcription

[Download instructions · 批量转写与评论 CSV](https://github.com/onefeedapi/onefeedapi-python/blob/main/exporters/RESEARCH.md) — start with one video ID for comments or a text file of public share links for transcripts. Preview the budget locally and resume interrupted batches without starting over.

Agent workflows · `npx skills add onefeedapi/skills --skill wechat-channels-transcript` or `npx skills add onefeedapi/skills --skill wechat-channels-buying-questions`

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

### [哪些视频号问题还没人回复？](https://onefeedapi.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-channels-api)

在仓库根目录执行 `python3 examples/workflow/unanswered.py examples/workflow/expected.csv`。样例只输出表头。第一条问题已有两条回复，第三条缺少回复数。把第三条的最后一列填为 0 再运行，就能看到「时间轴在哪里？」。按视频和评论编号去重，问句按结尾标点或语气词粗筛，仍需人工复核。

### [Which questions have no recorded replies?](https://onefeedapi.com/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-channels-api)

Run `python3 examples/workflow/unanswered.py examples/workflow/expected.csv` from the repository root. Expect a header only. The first question has two replies and the third has no count. Set the last field of row 03 to zero to see the timeline question. The local filter deduplicates per video and comment ID. Review punctuation-based matches manually.

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=readme_zh&capability=wechat_channels.videos.transcript.get) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=readme_en&capability=wechat_channels.videos.transcript.get) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=readme_en)

<!-- task-install -->

## 同一个视频，转发数真的涨了吗？ · Compare two snapshots of one video

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-channels-snapshot)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-snapshot
```

仅用样本。作品 A 昨天转发 18、收藏 6，今天转发 23、收藏缺失。列出可确认的变化和仍需核对的字段。

Use the sample only. Video A had 18 shares and 6 saves yesterday. Today it has 23 shares and no save count. Report five additional shares and leave the change in saves unknown.

<details>
<summary>其他任务 · Choose one command</summary>

[视频号评论购买咨询分类 · wechat-channels-buying-questions](https://github.com/onefeedapi/skills/tree/main/wechat-channels-buying-questions)

`npx skills add onefeedapi/skills --skill wechat-channels-buying-questions`

[视频号评论答疑缺口 · channels-answer-gaps](https://github.com/onefeedapi/skills/tree/main/channels-answer-gaps)

`npx skills add onefeedapi/skills --skill channels-answer-gaps`

</details>

<!-- /task-install -->

## [视频号一级评论分页导出 CSV](examples/workflow/README.zh-CN.md)

[Export top-level WeChat Channels comments to CSV](examples/workflow/README.md) · [CSV](examples/workflow/expected.csv)

离线示例，无需密钥。Run offline with Python 3.9+.

```sh
python3 examples/workflow/runner.py
```

| 中文接口文档 | API reference |
|---|---|
| [微信搜一搜视频号视频搜索](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_zh) | [WeChat Channels video search](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_en) |
| [视频号视频转文字（逐字稿）](https://onefeedapi.com/zh/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_zh) | [WeChat Channels video transcript](https://onefeedapi.com/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_en) |

输出 video.txt 和 video.srt，支持 --id、--export-id 或 --job。轮询次数由 --max-polls 限制，不使用分页。免费示例为预生成字幕。

Export text and SRT from one public video. Processing may return a job. Keep the job secret. A missing SRT leaves the text file intact.

```sh
python3 transcript.py --demo --out offline
python3 transcript.py --dry-run --url "https://weixin.qq.com/sph/EXAMPLE" --max-price 0.179 --max-budget 0.179 --max-polls 10
```

**Live mode · 真实模式** — Install `python3 -m pip install onefeedapi`, set `ONEFEED_API_KEY` in your environment, replace example values and change `--dry-run` to `--live`. Use a new output directory for each run. The estimate is a ceiling, not a quote. The server can reject low caps. Successful empty pages may use credits. Failed requests are free.

默认不联网。单次上限与本次运行的总预算均以美元计。剩余额度不足单次上限时提前停止。超时或回执异常不自动重试，重跑前请先核对账单。旧版 report.py 命令独立于新版预算控制。

## 视频号转写还没结束怎么办 · Resume a transcript

第一次提交授权视频的分享链接前，先看时长查询费和转写预算。查时长先预留，转写成功才结算。余额不足或最终失败不收时长查询费。若返回 `processing`，私下保存 `data.item.job`，等 `retry_after_seconds` 指定的秒数后，仅传下面的任务凭据查询。不要再发原链接。脚本停止轮询后，后台任务仍可能完成并结算。

Save the job privately. Resume with the job alone after the suggested delay. Stopping local polling does not cancel a paid task. Check the text output even if subtitles are unavailable.

API 参数示例 · Example parameters for `wechat_channels.videos.transcript.get`

```json
{
  "job": "<saved-job>"
}
```

[操作说明 · Guide](https://onefeedapi.com/zh/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=readme)

## WeChat Channels API · 视频号作者分布

Group search results by author. 统计单页每个作者出现的次数，并保留作品编号。缺少作者编号的作品单独列出。


## 本地运行 · Offline demo

Python 3.9+ · No key or installation required. All demo records are synthetic.

```sh
git clone https://github.com/onefeedapi/wechat-channels-api.git
cd wechat-channels-api
python3 report.py
python3 -m unittest
```

<details><summary>示例输出 · Sample output</summary>

```json
{
  "source": "demo",
  "items_received": 2,
  "report": [
    {
      "author": "a",
      "videos": [
        "0",
        "1"
      ],
      "count": 2
    }
  ],
  "has_more": false,
  "billing": null
}
```
</details>

Use `python3 report.py --input private/page.json` to analyze a saved OneFeedAPI page locally. Keep customer data outside version control. Missing values remain unknown.

## 实时查询 · One paid page

`GET /v1/wechat_channels/videos/search` · `wechat_channels.videos.search`

```json
{
  "query": "非遗手艺",
  "sort": "relevance"
}
```

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Check [current pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api) first. Replace the example input with a public search term.

```sh
python3 -m pip install onefeedapi
python3 report.py --live "非遗手艺" --max-price 0.02
```

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。失败请求不扣费，成功返回空列表可能计费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Successful empty pages may use credits. Failed requests are free. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[视频号转写的字幕验收](https://onefeedapi.com/zh/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=field_note)**

打开 SRT 核对第一句和最后一句的时间范围。若只有 TXT，保留原文并标记缺少时间轴，不要平均分配字幕时长。

Check the first and last cue against the recording before publishing subtitles.

## [视频号转文字](https://onefeedapi.com/zh/guides/wechat-channels-api-python/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=wechat-channels-transcript) · [WeChat Channels transcript](https://onefeedapi.com/guides/wechat-channels-api-python/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=wechat-channels-transcript)

示例 · 一段从 59800 毫秒到 61250 毫秒，跨过一分钟。剪辑单应显示 00:59.800–01:01.250，时长 1.45 秒。

Example · Convert the interval 59800–61250 ms before rounding. The clip crosses a minute boundary and lasts 1.45 seconds.

[查看技能 · Review skill](https://github.com/onefeedapi/skills/tree/main/wechat-channels-transcript/SKILL.md)

`npx skills add onefeedapi/skills --skill wechat-channels-transcript`

## [续查视频号逐字稿 · Resume a transcript](skills/wechat-channels-transcript/SKILL.md)

已有任务凭据时用它查询进度，避免再提交一次视频。 实时查询需另行配置 OneFeedAPI MCP 并确认费用。

If the first response contains a job token, retain it. Poll that job after the suggested delay instead of uploading the link again. Live lookups require the OneFeedAPI MCP service and cost approval.

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

[OneFeedAPI Skills](https://github.com/onefeedapi/skills/tree/main/wechat-channels-transcript) · [MIT (wechat-channels-transcript)](skills/wechat-channels-transcript/LICENSE)
