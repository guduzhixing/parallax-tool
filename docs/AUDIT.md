# 审计：parallax-local 哪些可抽离、哪些不可移植

2026-12-27 审计 ~/workspace/parallax-local/（src 约 1,323 行）。

## 可抽离复用（已进 MVP 或可直接搬）

| 模块 | 行数 | 说明 |
|---|---|---|
| src/verify_deterministic.py | 97 | 数字溯源/内部ID/限定词门禁，纯标准库，MVP 已抽核心 |
| src/collect.py | 151 | arXiv/RSS/GitHub 采集+去重，纯标准库；MVP 先用 arXiv RSS 最小版 |
| prompts/*.txt | — | gen_open_map/gen_deep/gen_close/humanize/review，方法论载体；MVP 内置英文版模板 |
| DESIGN.md 方法论 | — | 主问题、三层深讲、地图分组、锚点回访——产品差异化本身 |
| config/sources.yaml | — | 信源池结构可作默认配置 |
| src/publish.py 思路 | 583 | 静态站生成可抽，但与生产站四页签强耦合，MVP 用最小渲染替代 |

## 绑定本机/Muse/MiniMax，不可移植（MVP 已替换）

| 绑定 | 位置 | MVP 替换 |
|---|---|---|
| MiniMax 订阅 Key + Anthropic 协议 | 生产 cron/连接器 | OpenAI 兼容接口，Key 走环境变量 |
| Muse avocado TTS 声线 | tts_local.py、cron | 可选 edge-tts（extras），默认 none |
| Muse cron 调度与交付对话 | 定时任务 | CLI + 可选 GitHub Actions 示例（examples/daily.yml.disabled，启用时复制到 .github/workflows/daily.yml） |
| 五本账/台账/私人记忆 | memory/、archive/ | 不进包；锚点机制留作 roadmap |
| GitHub PAT 发布助手 | git_publish.py、连接器 | 不进包；产出静态文件，用户自选托管 |
| X 热点/经典共读/学科书栏目 | x-archive 等 | 不进 MVP，属节目内容非工具 |

## 定位

不做 Horizon 式浅摘要雷达。主打「深度综述播客生成器」：
每日素材 → 编辑计划（1 主问题+3 深讲）→ 三层深讲 → 异构审稿 →
TTS → 静态站。目标用户：想系统跟前沿科技、听得进硬内容、
愿意自备 API Key 的个人/小团队。
一句话：EN "Yesterday's frontier tech, explained like it matters."
ZH「把昨天的前沿科技讲透——经审稿、带音频的深度综述播客。」
