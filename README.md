# 动画成片导演

Codex 技能。给出完整稿件后，由 Codex 编写并执行动画工程，交付 MP4、TXT、SRT、分镜和可编辑工程。

## 在另一台电脑安装

安装 Git 后，在 Windows PowerShell 运行：

    git clone https://github.com/cheshun2001-code/mp4-animation-director.git "$HOME/.codex/skills/mp4-animation-director"

macOS 或 Linux 使用：

    git clone https://github.com/cheshun2001-code/mp4-animation-director.git ~/.codex/skills/mp4-animation-director

自定义 CODEX_HOME 时改用该目录下的 skills。重启 Codex，新建对话，输入「$mp4-animation-director 请将以下稿件做成动画」并附完整文案。后续在同一制作对话里可以直接发新稿。

默认渲染需要 Python 3、Pillow、NumPy、可调用的 ffmpeg 和 ffprobe，以及中文字体。可用 python -m pip install Pillow numpy 安装 Python 依赖。技能中的 check.py 负责生成字幕与验收，由 Codex 另行创建每条影片的渲染工程。

安装后在技能目录运行 git pull --ff-only 更新。跨设备续作时单独同步项目中的 creative-history.jsonl。公开仓库不保存客户稿件、样片或项目记录。
