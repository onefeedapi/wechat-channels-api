# Export top-level WeChat Channels comments to CSV

To review questions about captions, copy the numeric video ID from the video detail response into `video_id` as a string. A share URL is not a video ID. Two sample pages contain four records and three distinct comment IDs.

The first comment has two replies. Only its top-level text is exported. An empty reply count means unknown. Author profiles and location are omitted, but review the text itself for personal information before sharing. Import both ID columns as text to preserve long numbers. Allow $0.02 per page.

[wechat_channels/videos/comments/list](https://onefeedapi.com/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-api&utm_content=channels-comments)

## Reproduce a stop and restart

Run from the repository root with Python 3.9+ and the standard library. The first command stops after one step. The second resumes it.

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

Compare the [synthetic responses](responses.json) and [expected CSV](expected.csv). No customer data is included. Local mode never sends requests, even if a key is set.

`~/.onefeedapi-examples/channels-comments/demo/results.csv`

## Optional paid use

Copy [input.json](input.json) to `my-input.json` in your home folder. Replace the sample values and supply the key through the environment variable `ONEFEED_API_KEY`.

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.04 --run review01
```

The budget is a cumulative USD ceiling for this run, not the invoice. Successful empty pages may use credits. Failed requests are free. Increase the total with the same run name, input and key to continue. Replace demo in the output path with your run name. Keep state.json private. Resume after interruption with the identical command. Unconfirmed requests reuse the same idempotency key for up to 23 hours. Reconcile older requests before proceeding. Page cursors typically last one hour. Expiration does not restart a paid scan.
