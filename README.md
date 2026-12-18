# 视频号转文字与作者分析 · WeChat Channels transcripts and author analytics

输出 video.txt 和 video.srt，支持 --id、--export-id 或 --job。轮询次数由 --max-polls 限制，不使用分页。免费示例为预生成字幕。

Export text and SRT from one public video. Processing may return a job. Keep the job secret. A missing SRT leaves the text file intact.

```sh
python3 transcript.py --demo --out offline
python3 transcript.py --dry-run --url "https://weixin.qq.com/sph/EXAMPLE" --max-price 0.179 --max-budget 0.179 --max-polls 10
```

**Live mode · 真实模式** — Install `python3 -m pip install onefeedapi`, set `ONEFEED_API_KEY` in your environment, replace example values and change `--dry-run` to `--live`. Use a new output directory for each run. The estimate is a ceiling, not a quote. The server can reject low caps. Empty results and some errors may incur charges.

默认不联网。单次上限与本次运行的总预算均以美元计。剩余额度不足单次上限时提前停止。超时或回执异常不自动重试，重跑前请先核对账单。旧版 report.py 命令独立于新版预算控制。

[Console · 控制台](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api) · [Pricing · 定价](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api)

## WeChat Channels API · 视频号作者分布

Group search results by author. 统计单页每个作者出现的次数，并保留作品编号。缺少作者编号的作品单独列出。

[中文接口说明](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api) · [API reference](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api) · [Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api)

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

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。空结果或部分异常也可能收费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Empty pages and some errors can incur charges. Check the receipt before running again. Never share credentials or raw customer records in issues.
