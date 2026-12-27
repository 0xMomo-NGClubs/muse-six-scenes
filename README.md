# 六境成片 · Muse 2

把一个主题拍成六个呼应的镜头。从人物定妆、5 秒试镜到动态片名、配乐和成片验收，都可以在对话里推进。已有素材也可以直接剪辑。

**[下载 Skill 安装包](https://github.com/0xMomo-NGClubs/muse-six-scenes/releases/latest/download/muse-six-scenes-v1.0.zip)** · [版本说明](https://github.com/0xMomo-NGClubs/muse-six-scenes/releases/latest) · [新手使用卡](quickstart.md)

> 用 $muse-six-scenes 带我拍一支《山间一盏》，从采茶到奉茶，先给我两个风格方向。付费前请先报价。

## 从哪里开始

| 你手上有 | 下一步 |
| --- | --- |
| 一个主题 | 让助手提两个方向，选好人物、器物或场景，再定六个动作 |
| 一张有权使用的图 | 先做一条 5 秒试镜，确认造型和动作再扩展 |
| 六条镜头和配乐 | 告诉助手文件位置与顺序，走本地剪辑，不需要注册生成平台 |

[导演手册](references/direct.md) 提供青花、大漆、竹影、敦煌、烟雨、玉韵的示例。可把六个章节换成其他题材。片名随第三镜与第四镜之间的材质变化出现。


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

## 制作和隐私

- [接入指引](references/zzai.md) 分开说明助手连接与普通 API。已有平台或本地素材可跳过注册。
- [后期与验收](references/edit.md) 提供完整动画和无字预览两条路径。默认模板为 1280×720、24 fps、30 秒，其他画幅需重新编排。
- 安装包不含账号、密钥、原片、音乐、字体或第三方库。后期脚本在本地处理文件。选择云端生成时，先确认上传范围、计费与素材授权。请勿将私人素材、配置、签名下载地址或含凭证的日志附到公开 Issue。
