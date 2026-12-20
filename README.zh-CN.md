# 微信视频号转文字 API 与带时间戳的 SRT 字幕

[English](README.en.md) · [OneFeedAPI](README.md)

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

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_zh) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=guide_zh)
