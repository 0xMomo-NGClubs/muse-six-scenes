# 六境成片 · Muse 2 使用卡

用一句话选主题，跟着助手完成定妆、试镜和剪辑。可以拍东方器物、花木、茶事，也可以拍自己有权使用的商品或人物。推荐从一条 5 秒试镜开始。

## 先装 Skill

1. 解压 ZIP，找到直接包含 SKILL.md 的 muse-six-scenes 文件夹。将整个文件夹放进用户的 Skills 目录，不要只复制一个文件。已有同名文件夹时先备份。
2. Codex 在 macOS 和 Linux 下可放在 ~/.agents/skills/，Windows 可在资源管理器地址栏输入 %USERPROFILE%\.agents\skills。若文件夹还不存在，可在用户目录下创建。最终结构为 .agents/skills/muse-six-scenes/SKILL.md。参阅 [Codex Skills](https://developers.openai.com/codex/skills/)。
3. 重开会话，输入 $muse-six-scenes 调用。其他支持 SKILL.md 的客户端按其技能导入方法安装，工具及本地执行能力可能不同。

## 复制一句开始

- 第一次做　「用 $muse-six-scenes 带我做一支东方器物短片。我还没选工具，先教我接入，报价后再决定是否生成。」
- 有主题　「用 $muse-six-scenes 做一支从采茶到奉茶的 30 秒横版，题名山间一盏，先给我两个风格方向。」
- 有素材　「用 $muse-six-scenes 剪我的六条视频和已授权的配乐。只用本地文件，先核对素材再排版。」
- 先试镜　「用 $muse-six-scenes 先试 5 秒竹影，给我动作、运镜和预算，等我确认再开跑。」

## 没有生图和视频工具时

可通过 [ZZAI 邀请链接](https://0xmomo.com/zzai) 注册。此为作者推荐链接，推荐人可能获得奖励。已有工具可以跳过。注册可选 Google 或邮箱验证，随后打开 [助手接入](https://www.zzai.app/console/agent-connect)，按客户端设置预算、单次上限和权限。Codex 推荐登录授权，无需另办普通 API Key。告诉助手你用的设备和客户端，它会引导你完成本地连接。先让它「只检查连接、余额和 Muse 2 权限，不生成」。密码、验证码和密钥都不要发到对话里。

生成服务按实际使用计费。使用自己的素材和许可，别上传敏感文件。默认案例为 30 秒横版，程序化后期需要 Python 和 FFmpeg，动态题名还用到 HyperFrames、GSAP 及可用的中文字体。包内含方法、可编辑工程模板和制作工具，不含素材、配乐、字体、账户或额度。
