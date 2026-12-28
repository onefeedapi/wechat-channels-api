# 视频号一级评论导出与视频转文字

[English](README.en.md) · [OneFeedAPI](README.md)

### [哪些视频号问题还没人回复？](https://onefeedapi.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-channels-api)

在仓库根目录执行 `python3 examples/workflow/unanswered.py examples/workflow/expected.csv`。样例只输出表头。第一条问题已有两条回复，第三条缺少回复数。把第三条的最后一列填为 0 再运行，就能看到「时间轴在哪里？」。按视频和评论编号去重，问句按结尾标点或语气词粗筛，仍需人工复核。

<!-- task-install -->

## 同一个视频，转发数真的涨了吗？

[查看技能说明](https://github.com/onefeedapi/skills/tree/main/wechat-channels-snapshot)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-snapshot
```

仅用样本。作品 A 昨天转发 18、收藏 6，今天转发 23、收藏缺失。列出可确认的变化和仍需核对的字段。

<details>
<summary>其他任务，按需选择一条命令</summary>

[视频号评论购买咨询分类](https://github.com/onefeedapi/skills/tree/main/wechat-channels-buying-questions)

`npx skills add onefeedapi/skills --skill wechat-channels-buying-questions`

[视频号评论答疑缺口](https://github.com/onefeedapi/skills/tree/main/channels-answer-gaps)

`npx skills add onefeedapi/skills --skill channels-answer-gaps`

</details>

<!-- /task-install -->

## [视频号一级评论分页导出 CSV](examples/workflow/README.zh-CN.md)

要统计某条作品下有多少人追问字幕，先从作品详情复制数字编号，作为字符串填入 `video_id`。不要填分享短链。两页样例包含四条记录，第一条在第二页重复，按评论编号去重后剩三行。

```sh
python3 examples/workflow/runner.py
```

访谈剪辑先看能否导出字幕。样例第一句结束于 2.5 秒。实时转写出现 processing 时，保留任务凭据，按返回的等待时间查询进度。不要再次提交原链接。只有文字时请勿推算时间戳。

## 示例与结果核对

在仓库根目录运行。
```sh
python3 transcript.py --demo --out demo-subtitles
```
处理中保存 job，示例中的占位符不能用于查询。完成后从 ext.srt 读取字幕。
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
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "0",
  "author": {
    "id": "a"
  }
}
```
脚本计算结果节选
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

## 相关接口与参数

- [微信搜一搜视频号视频搜索](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_zh)
- [视频号视频转文字（逐字稿）](https://onefeedapi.com/zh/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_zh&capability=wechat_channels.videos.transcript.get) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_zh)

## [续查视频号逐字稿](skills/wechat-channels-transcript/SKILL.md)

已有任务凭据时用它查询进度，避免再提交一次视频。 实时查询需另行配置 OneFeedAPI MCP 并确认费用。

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

[OneFeedAPI Skills](https://github.com/onefeedapi/skills/tree/main/wechat-channels-transcript) · [MIT (wechat-channels-transcript)](skills/wechat-channels-transcript/LICENSE)
