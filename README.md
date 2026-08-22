# Tree Photo to Sketch Style Transfer

![Tree Photo to Sketch Style Transfer](assets/tree-photo-to-sketch-hero.png)

一个面向 **Codex** 的照片转绘 Skill：调用 Codex 内置 ImageGen，在保留原照片构图、透视和标志性轮廓的前提下，将照片转换为克制的铅笔线稿与复古专色版画风格。

## 特点

- 保留人物、建筑、山脊、道路等关键结构，不把原图重新设计成另一幅场景。
- 保留有表现力的铅笔线纹、材质和纸张颗粒，不强行压平成简单色块。
- 严格采用一次生成：首个成功结果直接作为最终转绘图，不自行进行第二轮审美修正。
- 默认交付两份文件：独立转绘图，以及原图在上、转绘图在下的渐变融合对比图。
- 拼接图使用确定性脚本生成，不额外消耗一次图片生成。

## 安装

把下面这一句话复制给 **Codex** 即可：

```text
请从 https://github.com/Tree-oil/Tree-photo-to-sketch-style-transfer 安装这个 Codex Skill。请自动安装到当前 Codex 的 skills 目录；如缺少运行合成脚本所需的 Pillow，请一并处理。安装完成后读取 SKILL.md，并确认 $tree-photo-to-sketch-style-transfer 可以使用。
```

不需要手动执行 Git 命令，也不需要自己寻找 Codex 的技能目录。

## 使用

上传一张照片，然后告诉 Codex：

```text
使用 $tree-photo-to-sketch-style-transfer，把这张照片转换成结构保真的铅笔版画风，并输出独立转绘图和渐变拼接图。
```

你也可以补充比例或布局要求，例如 `3:4`、完整铺满画面，或者在暖白纸张中央保留大面积留白。

## 默认工作方式

1. Codex 分析原图中必须保留的视角、轮廓、层次和关键线条。
2. Codex 内置 ImageGen 只生成一次，首个成功结果即为转绘成品。
3. Skill 保存独立转绘图。
4. `scripts/compose_before_after.py` 将原图和转绘图合成为自然渐变的对比图。
5. Codex 返回两份成品的明确路径。

## 环境要求

- Codex，且当前环境可调用内置 ImageGen。
- Python 3。
- Pillow，仅用于生成渐变拼接图。

## 文件结构

```text
Tree-photo-to-sketch-style-transfer/
├── SKILL.md
├── agents/openai.yaml
├── assets/tree-photo-to-sketch-hero.png
├── references/prompt-template.md
└── scripts/compose_before_after.py
```

## 作者

Tree · [GitHub @Tree-oil](https://github.com/Tree-oil)
