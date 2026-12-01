# 江湖体生成

给我几个字，把它们写成一张江湖体毛笔字图。可以用来做标题、封面或单独的书法图，支持横排和竖排。

这套规则从我自己的毛笔手书和几张风格参考里磨出来。同一个字里，能认出这个字的那部分可以写得规矩一些，另一部分就放开连写。钩往哪里走、哪里该压实、哪里该露白，都跟着这个字的笔路来。横竖排也会各自安排字的大小、间距和留白。

## 怎么用

需要一个能调用图像生成工具的 Codex 环境。把这个仓库下载或克隆到本地，将仓库目录命名为 `jianghu-style-generation`，放进项目的 `.agents/skills/`，或放进个人的 `~/.agents/skills/`。保留目录里的 `SKILL.md`、`agents/` 和 `examples/`。使用方法见 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)。

在 Codex 里选中「江湖体生成」，或者在请求中写 `$jianghu-style-generation`，然后把要写的文字发过去。

```text
用 $jianghu-style-generation 写「厚德载物」，横排，白底黑墨。
```

```text
用 $jianghu-style-generation 写「真空妙有」，出一张从上到下的竖排和一张从左到右的横排。
```

也可以只给文字，由技能按字势选布局。想要更厚重一点、更草一点，或想用自己的手书作参考，在同一条请求里说明即可。出图后会按原文字序和简繁逐字核对。

## 效果示例

以下图片是用这套规则生成的效果图。

### 真空妙有 · 横排与竖排

| 横排 | 竖排 |
| --- | --- |
| <img src="examples/zhen-kong-miao-you-horizontal.png" alt="真空妙有，黑墨横排" width="640"> | <img src="examples/zhen-kong-miao-you-vertical.png" alt="真空妙有，黑墨竖排" width="205"> |

### 厚德载物 · 横排

![厚德载物，黑墨横排](examples/hou-de-zai-wu.png)

### 天道酬勤 · 横排

![天道酬勤，黑墨横排](examples/tian-dao-chou-qin.png)

完整生成规则见 [SKILL.md](SKILL.md)。
