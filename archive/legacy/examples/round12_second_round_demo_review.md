# Round 12 - 二面深挖复盘

日期：2026-04-02

## 面试官公开评价

按二面标准看，这一轮候选人最强的信号已经不只是“会讲一个 Agent 故事”，而是开始有比较稳定的判断框架了。

- 在执行闭环这条线上，候选人已经能把 `false accept / near-success / verifier / replay / rollback` 讲成真实系统决策。
- 在后训练这条线上，也能把 `verifier-sensitive hard slice -> checkpoint 对比 -> targeted RFT / hard-slice 补数` 串成一条比较完整的迭代链。

风险点也还在，主要不是主线不对，而是训练侧离“能独立拍板训练策略”的强 owner 信号还差半步。尤其到了二面后段，如果继续往 `指标打架时怎么选 checkpoint、怎么平衡 false accept / false reject、什么时候改 verifier 不改训练` 这些更硬的 trade-off 题上压，仍然需要更具体、可复盘的判断依据。

结论：建议继续推进下一轮，但下一轮应该更聚焦训练判断与上线门控，而不是再重复确认主线。

## 面试官内部 Hiring Memo

- 当前岗位胜任度：中高偏上，适合继续推进到更偏 decision-making 的下一轮，匹配阿里/字节核心 Agent 岗中“系统闭环 + verifier/evaluator + sample-level evaluation + post-training 协同迭代”这一类画像。
- 最强录用信号：候选人已经能把具身/多模态项目稳定翻译成通用 Agent 语言，而且不是空泛迁移，是真正落在 `workflow / verifier / replay / failure attribution / checkpoint judgment / targeted post-training` 上。
- 最强录用信号：对 `pseudo-success / false accept` 非常敏感，这一点比单纯会讲成功率更像真实核心 Agent 候选人。很多业务 Agent 的核心价值不在“能跑”，而在“不会高置信地错判完成”。
- 最强录用信号：评测观念成熟，知道 `average 不够`、`sample-level review 更重要`、`failure taxonomy 要反哺 evaluator 和 post-training`，这使候选人更像能做系统闭环迭代的人，而不是只会单点调 prompt 或单点调训练。
- 最弱证据链：训练侧仍然不是最硬的 owner 画像。当前最稳的位置是 `verifier-sensitive 样例设计 + checkpoint 判读 + targeted RFT 决策支持`，还没有完全坐实到“我主导了 reward / rollout / KL / 训练配比 / 选型策略”的程度。
- 最弱证据链：二面最想听到的那类“指标相互打架时怎么做 checkpoint 选择和上线决策”的题，目前虽然已经开始成形，但还没有被完整验证到 owner 级。
- 如果继续下一轮会优先确认：一次更硬的训练 trade-off 决策链，最好是 `planning / correction 上升，但 false reject 或某些 benchmark 变差` 这种场景下，候选人如何决定 checkpoint 选择、verifier 门槛、targeted RFT 配比和上线策略。
- 如果继续下一轮会优先确认：真实业务 Agent 的上线门控方案，重点看能不能把 `线上 verifier / rollback` 和 `线下 sample review / targeted post-training` 真正接成同一套发布-回滚-迭代机制。
- 与上一轮相比候选人的增量：上一轮最大的悬念是 `ER1/R1.5` 会不会停在抽象叙事；这一轮至少已经能较稳定地讲出 `hard slice / question-verification pair / checkpoint comparison / targeted RFT` 这条链，说明离岗位所需的“训练判断协同者”更近了一步。
- 与上一轮相比候选人的增量：另一个增量是迁移框架更成熟了，不再是分别讲四段经历，而是逐渐能把 `执行闭环 + evaluator + sample-level review + post-training` 收成一套 Agent 生命周期方法。

## 分数

- 评分：`86 / 100`
- 结论：`可推进`

## Controller 收尾复盘

### Round 12 相比 Round 11 的最大增量

最大增量不是又多讲了一些项目细节，而是候选人已经能把“线上执行闭环”与“线下后训练闭环”统一成一套方法。

- 能用真实 `false accept / near-success` episode 讲线上 `verifier -> replay -> failure attribution -> recovery`
- 能用 `question-verification pair -> checkpoint 对比 -> hard slice / targeted RFT` 讲线下训练判断
- 最后还能把两者统一到业务 Agent 场景里

一句话说，Round 12 把“会讲框架”推进成了“会把框架落到真实判断和迭代决策上”。

### 现在这套一页纸简历 + 全量素材库是否已经足以支撑真实二面

结论：足够，而且已经是实战可用状态。

- 一页纸简历已经能稳定把面试官引到 strongest signal
- 全量素材库已经不是“堆资料”，而是按 `对外 30 秒版 -> 深挖证据 -> 边界` 组织好的追问库
- 对真实二面最关键的几条线，现在都有可展开素材：
  - hands-on Agent 闭环
  - CellAgent 的 evaluator / checklist / evidence slot
  - ER1/R1.5 的 verifier-sensitive post-training
  - Arena 的 sample-level evaluation judgment

### GitHub 目录是否像可发的 repo

现在已经像一个可发 GitHub 的雏形 repo 了。

好的地方：

- 有清楚的 `README`
- 有 `prompts / docs / templates / examples` 结构
- 主题清晰：一页纸简历 + 全量素材库 + 三角色动态面试框架

本轮补完之后，核心缺口已经明显减少：

- 已有 `LICENSE`
- 已有 `quickstart`
- 已有 `round_runner_template`

### 下一步最值得做的一件事

如果只做一件事，最值得做的不是再修简历，而是：

补一份 `GRPO / RFT 深挖问答卡 + hard-slice 训练判断手册`，专门服务真实二面和终面。

原因：

- 简历和一页纸框架已经够用了
- GitHub repo 也已经有可发布雏形
- 当前最真实的剩余不确定性，就是训练侧深挖时，候选人能不能继续保持现在这种“真实现象 -> 判断 -> 迭代方向”的证据密度
