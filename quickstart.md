# 六境成片 · 新手使用卡

用一句话选主题，跟着助手完成定妆、试镜和剪辑。可以拍东方器物、花木、茶事，也可以拍自己有权使用的商品或人物。推荐从一条 5 秒试镜开始。

## 先装 Skill

1. 解压 ZIP，找到直接包含 SKILL.md 的 muse-six-scenes 文件夹。将整个文件夹放进用户的 Skills 目录，不要只复制一个文件。已有同名文件夹时先备份。
2. Codex 在 macOS 和 Linux 下可放在 ~/.agents/skills/，Windows 可在资源管理器地址栏输入 %USERPROFILE%\.agents\skills。若文件夹还不存在，可在用户目录下创建。最终结构为 .agents/skills/muse-six-scenes/SKILL.md。参阅 [Codex Skills](https://developers.openai.com/codex/skills/)。
3. 重开会话，输入 $muse-six-scenes 调用。其他支持 SKILL.md 的客户端按其技能导入方法安装，工具及本地执行能力可能不同。

## 视频模型怎么选

没有偏好时默认用 **Muse Video 2**，和《东方雅物》示例相同。想先省预算，可以让助手拿同一条 5 秒分镜，先比较 Muse 和 MiniMax 的报价，不提交生成。

| 你的目标 | 建议先看 | 试镜时重点检查 |
| --- | --- | --- |
| 按示例拍人物与衣料 | [Muse Video 2](https://www.zzai.app/docs/muse-video.html) · 默认 | 用定妆图作参考，看转身后是否仍像同一个人、水袖能否扫过镜头 |
| 低成本试动作 | [MiniMax H3 ComfyUI Max](https://www.zzai.app/docs/minimax-h3-drama.html) | 先报低清试镜价，再单报成片档。看看走位和挥袖是否值得继续 |
| 明确规定动作的起点和落点 | [可灵 Kling 4.5 Preview](https://www.zzai.app/docs/kling-4.html) | 给出抬盏和回眸的首尾画面，检查过渡是否连贯 |
| 想同时参考人物、衣服、器物 | [HappyWan](https://www.zzai.app/docs/happywan.html) | 分开指定每张参考图的作用，检查纹样、手势和道具 |
| 想用动作片段或多种素材试镜 | [Seedance 2.6 Flash](https://www.zzai.app/docs/seedance-2-6.html) | 按输入选图生或多模态，先试最难的一次转身 |

可以直接说「我想拍敦煌飘带，先比较同款和省预算两种拍法。列出 5 秒样片和六镜成片各要多少钱，先别生成。」

各模型的可用模式、分辨率和费用以当前账户为准。选定模型后先确认预算，不会因为某条线路不可用就自动换到另一条。

## 复制一句开始

- 第一次做　「用 $muse-six-scenes 带我做一支东方器物短片。我还没选工具，先教我接入，报价后再决定是否生成。」
- 有主题　「用 $muse-six-scenes 做一支从采茶到奉茶的 30 秒横版，题名山间一盏，先给我两个风格方向。」
- 有素材　「用 $muse-six-scenes 剪我的六条视频和已授权的配乐。只用本地文件，先核对素材再排版。」
- 先试镜　「用 $muse-six-scenes 先试 5 秒竹影，给我动作、运镜和预算，等我确认再开跑。」

## 没有生图和视频工具时

可通过 [ZZAI 邀请链接](https://0xmomo.com/zzai) 注册。此为作者推荐链接，推荐人可能获得奖励。已有工具可以跳过。注册可选 Google 或邮箱验证，随后打开 [助手接入](https://www.zzai.app/console/agent-connect)，按客户端设置预算、单次上限和权限。Codex 推荐登录授权，无需另办普通 API Key。告诉助手你用的设备和客户端，它会引导你完成本地连接。先让它「只检查连接、余额和所选模型权限，不生成」。密码、验证码和密钥都不要发到对话里。

生成服务按实际使用计费。使用自己的素材和许可，别上传敏感文件。默认案例为 30 秒横版，程序化后期需要 Python 和 FFmpeg，动态题名还用到 HyperFrames、GSAP 及可用的中文字体。包内含方法、可编辑工程模板和制作工具，不含素材、配乐、字体、账户或额度。

## 灵感与致谢

这套 Skill 的创作思路受到 [Manna（@MannaAGI）](https://x.com/MannaAGI) 分享的[《东方霓裳》30 秒中式汉服时尚大片提示词教程](https://x.com/MannaAGI/status/2134481610988990646)启发。感谢 Manna 把造型、运镜与节奏拆解成可供大家学习的步骤。

我们从这篇[教程原文](https://x.com/i/article/2134473125677125632)出发，把《东方雅物》的六个镜头串在器物与衣料之间，从青花盏的圆弧、竹影下的水袖，一直拍到白玉般的收尾。
