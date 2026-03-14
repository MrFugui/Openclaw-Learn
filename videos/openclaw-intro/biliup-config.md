# B 站上传配置说明

## 方法一：浏览器获取 Cookie

1. 打开浏览器，登录 bilibili.com
2. 按 F12 打开开发者工具
3. 切换到「网络」标签
4. 刷新页面
5. 找到任意请求，复制 Cookie 值
6. 保存到 cookies.json 文件

## 方法二：使用 biliup 登录

在本地终端（有图形界面）运行：

```bash
biliup login
```

会打开浏览器让你扫码登录。

## 上传命令

配置好 Cookie 后，运行：

```bash
biliup upload \
  --title "认识 OpenClaw：你的私人 AI 助手" \
  --desc "OpenClaw 是一个开源的个人 AI 助手框架，不只是聊天，还能真正帮你做事" \
  --tag "AI,OpenClaw,人工智能,效率工具" \
  --tid 171 \
  /root/.openclaw/workspace/videos/openclaw-intro/output.mp4
```

## 分区 ID (tid)

- 171: 科技 → 计算机技术
- 122: 科技 → 软件应用
- 257: 科技 → 科普
- 95: 科技 → 数码

## 视频文件位置

/root/.openclaw/workspace/videos/openclaw-intro/output.mp4
