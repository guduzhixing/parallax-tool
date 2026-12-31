# 🌌 Parallax

**把昨天的前沿科技讲透——你自己生成的深度综述播客，经审稿、带音频。**

[![Stars](https://img.shields.io/github/stars/guduzhixing/parallax-tool?style=social)](https://github.com/guduzhixing/parallax-tool/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![最新发布](https://img.shields.io/github/v/release/guduzhixing/parallax-tool?label=Release)](https://github.com/guduzhixing/parallax-tool/releases/latest)
[![欢迎 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) · 🎧 [线上样例——真实每日节目](https://yunyu-x.github.io/parallax/)

![离线 mock 演示](docs/terminal-demo.svg)

![数字门禁拦截溯源不到的数字](docs/gate-demo.svg)

多数 AI 新闻工具是雷达：采集、打分、摘要。Parallax 押相反的方向——
题材更少，讲得更透。每期只定**一个主问题**和**三个深讲**，每个深讲
三层：基础（定义与第一性原理）→ 入门（机制与关键数字）→ 精通
（边界、反方、什么能证伪它）。第二个模型独立审稿，确定性门禁拦截
一切溯源不到素材包的数字。

**30 秒看懂：** 昨日素材 → 1 个主问题 + 3 个深讲 → 异构审稿 + 数字门禁 →
口播稿、音频、静态站。

## 快速开始（不需要 API Key）

有 [uv](https://docs.astral.sh/uv/) 的话零安装一行试（零运行时依赖，
不污染你的 Python 环境）：

```bash
uvx --from git+https://github.com/guduzhixing/parallax-tool.git parallax run --mock
```

或两步安装：

```bash
pip install git+https://github.com/guduzhixing/parallax-tool.git
parallax run --mock              # 离线演示一期，无需配置和 Key
```

产出在 `output/<日期>/`，打开其中的 `index.html` 或读 `script.md`。

> 需要 Python 3.10+。若 `pip install` 报 externally-managed-environment
> （Ubuntu/Debian/Homebrew），改用 venv 或 pipx：
> `pipx install git+https://github.com/guduzhixing/parallax-tool.git`
> Windows（PowerShell）：用 `py -m pip install ...`，Key 用
> `$env:OPENAI_API_KEY="..."` 设置。


真实生产：配置任意 OpenAI 兼容接口（OpenAI / DeepSeek / MiniMax /
本地 vLLM 均可），Key 走环境变量：

```bash
parallax init                    # 生成 parallax.json
export OPENAI_API_KEY=...
parallax doctor
parallax run                     # 昨日素材 -> output/<日期>/
```

想用 GitHub Actions 定时跑：把 `examples/daily.yml.disabled` 复制到你仓库的
`.github/workflows/daily.yml`，并设置 `OPENAI_API_KEY` secret。

也可以让编码智能体帮你装：`npx skills add guduzhixing/parallax-tool --skill parallax -g`

## 你会得到什么

每次运行产出一期自包含的节目文件夹，可读、可听、可直接发布：

```text
output/<日期>/
├── source_pack.md   # 素材包：每个数字都必须能溯源到这里
├── plan.json        # 1 个主问题 + 3 个深讲
├── script.md        # 口播稿（基础 → 机制 → 边界）
├── review.md        # 第二个模型对照素材包的审稿记录
└── index.html       # 静态节目页，可直接上 GitHub Pages
```

数字门禁不过，节目不发布——把数字改回与 `source_pack.md` 一致再重跑。
真实每日节目样例：[yunyu-x.github.io/parallax](https://yunyu-x.github.io/parallax/)。

## 工作原理

```mermaid
flowchart LR
    A[采集<br/>arXiv · RSS · 博客] --> B[编辑计划<br/>1 个主问题 + 3 个深讲]
    B --> C[写稿<br/>基础 → 机制 → 边界]
    C --> D[确定性门禁<br/>数字可溯源 · 限定词保留]
    D --> E[独立审稿<br/>第二个模型]
    E --> F[TTS 音频<br/>可选]
    E --> G[静态站<br/>GitHub Pages 就绪]
```

## 与新闻雷达类工具的区别

| | 新闻雷达（如 Horizon） | Parallax |
|---|---|---|
| 单位 | 多条资讯，打分加摘要 | 1 个主问题 + 3 个深讲 |
| 深度 | 标题加背景 | 基础 → 机制 → 边界 |
| 可信 | 附来源链接 | 数字溯源门禁 + 异构审稿 |
| 产出 | 文字简报 | 口播稿 + 音频 + 静态站 |
| 适合 | 「发生了什么？」 | 「我该相信什么，为什么？」 |

雷达用来扫，Parallax 用来懂。

## 常见问题

**需要 API Key 吗？** 试用不需要——`parallax run --mock` 离线跑通全骨架。
真实生产需要任意 OpenAI 兼容接口（OpenAI / DeepSeek / MiniMax / 本地 vLLM）。

**要花多少钱？** Parallax 本身 MIT 免费，只付你自己的模型费用：
一期就是几次 LLM 调用（计划、写稿、审稿），成本取决于选的模型；
推荐写稿用便宜模型、审稿换另一个模型——这正是设计意图。

**支持中文吗？** 支持——生产流水线每天中文出刊（见线上样例），
在 `parallax.json` 里设置 `language` 即可。

**和 Horizon 等新闻雷达有什么区别？** 雷达扫很多条做摘要；
Parallax 把少数题材讲透——一个主问题、三个三层深讲、异构审稿、
数字溯源门禁。雷达用来扫，Parallax 用来懂。

**能定时跑吗？** 能——把 `examples/daily.yml.disabled` 复制到你仓库的
`.github/workflows/daily.yml` 并设置 `OPENAI_API_KEY` secret，
或用 cron 跑 `parallax run`。

## 开发

零运行时依赖，测试只用标准库：

```bash
python -m unittest discover -s tests -v   # 数字门禁 + 离线 mock 冒烟
```

## 路线图

- [ ] PyPI 包（`pip install parallax-tool`）
- [ ] 更丰富的采集（更多信源类型、跨日去重）
- [ ] 更好的 TTS 声线与双人对谈模式
- [ ] 锚点回访：新证据出现时回访旧判断
- [ ] 更多语言与主题包

## 状态与许可证

MVP 抽自 2026 年 11 月起每日生产的真实流水线（见线上样例）。采集与 TTS
在本版刻意保持最小，编辑方法——计划、三层、门禁、审稿——才是产品。
## ⭐ 觉得对路就点个 Star

想要题材更少、讲得更透、每个数字都能溯源的简报，Star 能帮更多人
找到 Parallax，也告诉我们继续把采集与 TTS 做硬。欢迎 Issue 与 PR。

MIT 许可证。
