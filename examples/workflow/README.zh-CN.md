# 视频号一级评论分页导出 CSV

要统计某条作品下有多少人追问字幕，先从作品详情复制数字编号，作为字符串填入 `video_id`。不要填分享短链。两页样例包含四条记录，第一条在第二页重复，按评论编号去重后剩三行。

`reply_count` 是回复数量。第一条有两条回复，但 CSV 只包含一级评论正文。第三条回复数未知，保留空白。导出省略昵称、头像和 IP 属地，公开分享前仍需检查正文中的个人信息。用表格软件导入时把两个编号列设为文本，避免长编号被截断。每页上限 $0.02。

[wechat_channels/videos/comments/list](https://onefeedapi.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=channels-comments)

## 先离线跑一次

在仓库根目录执行，Python 3.9 以上，无第三方依赖。首条命令只跑一步，第二条接着跑。

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

对照 [模拟响应](responses.json) 和 [预期 CSV](expected.csv)。全部为虚构样例，不含客户数据。离线模式即使设置了密钥也不联网。

`~/.onefeedapi-examples/channels-comments/demo/results.csv`

## 需要真实数据时

以下操作会产生费用。把 [输入样例](input.json) 复制到个人目录的 `my-input.json`，替换成自己的参数。在环境变量 `ONEFEED_API_KEY` 中设置密钥。

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.04 --run review01
```

同名运行累计按上限分配美元预算，不代表实扣。失败请求不扣费，成功返回空列表可能计费。预算用完后，沿用运行名、输入文件和密钥，提高总预算即可继续。结果和私有进度保存在上面的目录中，子目录名换成运行名。不要分享 state.json。网络中断后用原命令恢复，未确认的请求沿用幂等键，超过 23 小时停止，请先核对账单。 翻页游标通常一小时有效，过期后不会自动从首页重查。
