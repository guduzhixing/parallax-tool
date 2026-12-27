# 🌌 Parallax

**把昨天的前沿科技讲透——你自己生成的深度综述播客，经审稿、带音频。**

[English](README.md) · 线上样例：https://yunyu-x.github.io/parallax/

<!-- 截图占位：发布前补 docs/screenshot-site.png（期次页）与
     docs/screenshot-terminal.png（parallax run --mock 输出）。 -->

多数 AI 新闻工具是雷达：采集、打分、摘要。Parallax 押相反的方向——
题材更少，讲得更透。每期只定**一个主问题**和**三个深讲**，每个深讲
三层：基础（定义与第一性原理）→ 入门（机制与关键数字）→ 精通
（边界、反方、什么能证伪它）。第二个模型独立审稿，确定性门禁拦截
一切溯源不到素材包的数字。

## 快速开始（三步）

```bash
pip install parallax-tool        # 或克隆后 pip install -e .
parallax init                    # 生成 parallax.json
parallax run --mock              # 离线演示，不需要 API Key
```

真实生产：配置任意 OpenAI 兼容接口（OpenAI / DeepSeek / MiniMax /
本地 vLLM 均可），Key 走环境变量：

```bash
export OPENAI_API_KEY=...
parallax doctor
parallax run                     # 昨日素材 -> output/<日期>/
```

想用 GitHub Actions 定时跑：把 `examples/daily.yml.disabled` 复制到你仓库的
`.github/workflows/daily.yml`，并设置 `OPENAI_API_KEY` secret。

也可以让编码智能体帮你装：`npx skills add <owner>/parallax --skill parallax -g`

## 与新闻雷达类工具的区别

| | 新闻雷达（如 Horizon） | Parallax |
|---|---|---|
| 单位 | 多条资讯，打分加摘要 | 1 个主问题 + 3 个深讲 |
| 深度 | 标题加背景 | 基础 → 机制 → 边界 |
| 可信 | 附来源链接 | 数字溯源门禁 + 异构审稿 |
| 产出 | 文字简报 | 口播稿 + 音频 + 静态站 |
| 适合 | 「发生了什么？」 | 「我该相信什么，为什么？」 |

雷达用来扫，Parallax 用来懂。

## 状态与许可证

MVP 抽自 2025-11 起每日生产的真实流水线（见线上样例）。采集与 TTS
在本版刻意保持最小，编辑方法——计划、三层、门禁、审稿——才是产品。
MIT 许可证。
