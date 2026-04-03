# Round 13 - Fresh Round From Scratch (V11)

日期：2026-04-02

使用输入：

- 外层一页纸：`<onepage-resume-file>`
- 内层素材库：`<full-material-bank-file>`
- 角色规则：`archive/legacy/prompts/roles_v11.md`
- 评分规则：`docs/scoring_rubric_v1.md`

## First Screen

### 面试官判断

- 这份一页纸属于 `通过，且偏强通过`
- 首屏 10 秒内能看出目标方向是 `核心 Agent / 多模态 / 后训练 / 评测闭环`
- strongest story 主要集中在：
  - `Embodied-R1 / R1.5`
  - `CellAgent`
  - `EmbodiedEvalKit`
  - `执行-验证-Replay 闭环系统`
- 主要风险：
  - `信号强，但首读成本偏高`
  - 若候选人无法把术语翻译成自己的动作和判断，这份简历会从“强相关”掉到“会讲方向但不够落地”

## Q1

### 面试官

围绕 `correction、completion judgment、near-success` 这类 verifier-sensitive 难例，请挑一个最有 ownership 的 hard slice，讲：原来的失败长什么样；你具体改了哪一层；为什么优先改这里；如何确认它不是只在 benchmark 上更好看。

### 候选人

候选人选择 `near-success 的 completion judgment + correction`。

核心回答：

- 这是 `decision boundary` 问题，而不是简单视觉误识别
- 模型容易把 `stage finished` 误判成 `task completed`
- 即使不直接 accept，也经常只给出 `generic correction`
- 主要改了两层：
  - `数据表达层`
  - `评测 / checkpoint judgment 层`
- 关键动作：
  - 将普通 QA 改写为 `question-verification pair`
  - 把 label 拆成 `completed / near-success / failure`
  - 补 `verification rationale` 与 `correction target`
  - 做 `SFT checkpoint -> RFT checkpoint` 的 slice 级复盘
- 关键判断：
  - 如果只是 verifier 太松，收 gate 就会明显拦住风险
  - 但当时观察到的是 `early accept + generic correction`
  - 说明问题在模型边界而不只是 gate
- 关键证据：
  - holdout near-success case 的 sample-level checkpoint 对照
  - benchmark、demo、复盘样例中的 failure pattern 同向变化
  - `Planning / Correction` 等相关能力维度整体提升

## Q2

### 面试官

请挑一个真实 case，讲清：原始状态是什么；为什么它不是 completed 而是 near-success；最开始怎么写这个样例，后来怎么改成 question-verification pair；verification rationale 和 correction target 怎么落到结构里；中间有没有出现过边界定义不一致，后来如何修正。

### 候选人

候选人选择了一个具体任务：

- `把 red block 放进 white box`

核心回答：

- 原始状态：
  - 积木被移动到盒口附近并完成 release
  - 单看最后一帧像“已经放进去了”
  - 回放后发现其实卡在盒沿和内壁之间
  - 没有形成稳定的 `inside` 关系
- 为什么是 near-success：
  - `task identity` 对
  - `target relation` 未真正满足
  - `stability` 也未满足
- 原始写法的问题：
  - 只是普通 QA
  - 只能学到“完成/未完成”
  - 学不到真正的 decision boundary
- 改写后的 pair 结构：
  - `task_object`
  - `target_container`
  - `expected_relation`
  - `observed_state`
  - `relation_satisfied`
  - `stability_satisfied`
  - `final_label`
  - `Rationale`
  - `Correction target`
- 中间出现过的边界分歧：
  - 有人认为“主体大部分已进入盒子”可判 completed
  - 另一部分人坚持 near-success
- 候选人的修正动作：
  - 将规则写入 `review checklist` 和样例 schema
  - 统一为：
    - `completed` 必须同时满足对象、目标、关系、release 后稳定
    - 主方向对但关系或稳定性不足，统一归 `near-success`

## Q3

### 面试官

当 near-success slice 定义清楚后，最后是怎么把这件事真正转成后续迭代决策的？请讲一次最有参与感的 decision：看了哪些 checkpoint 现象或 bad case 证据，判断“这已经不是只靠收紧 verifier 能解决的问题，而值得投入 targeted post-training”；以及如果改动降低了 false accept，但同时让系统更容易 over-reject、过度纠错或回合变长，你们会怎么权衡。

### 候选人

候选人把这次 decision 定义为：

- 将 `near-success 的 completion judgment + correction`
- 从 review 中反复出现的问题
- 升级成 `targeted post-training` 输入

关键证据三类：

1. `同一批 hard slice 在不同 checkpoint 上的判断模式`
   - 前面的 SFT checkpoint 容易：
     - `early accept`
     - 或虽拒绝但 `generic correction`
   - 说明问题不只是 gate 太松

2. `收紧 verifier 之后只被部分缓解，且副作用明显`
   - 一部分 false accept 被拦住
   - 同时出现：
     - 保守拒绝
     - 更长 retry loop
   - 说明 verifier 能挡风险，但不能稳定地产生“对纠偏”

3. `sample-level review 里错误边界稳定重复`
   - relation gap
   - stability gap
   - generic correction
   - 不是零散噪声，而是稳定 slice

最终判断：

- verifier 负责兜底
- 但真正值得投入的是 targeted post-training
- 重点补：
  - `question-verification pair`
  - 更清晰的 rationale
  - 更具体的 correction target

trade-off 原则：

- `高置信伪成功` 的成本高于多一轮 correction
- 但不接受“全面保守却没有更好 recovery”的假进步
- 真正要看的不是 accept 下降，而是：
  - reject 后 correction 是否更具体
  - 是否更容易收敛到 completed
  - turns 是否只是略增还是明显恶化

## Q4

### 面试官

将这套 `completion judgment + correction + verifier` 能力迁移到真实业务 Agent 闭环时，如何定义 release gate、哪些 false accept 绝对不能放行、哪些 over-reject/回合变长可接受、看哪些指标和 sample-level 信号、如何灰度、如果高价值任务上 near-success 伪成功仍存在时是上线、限流还是回滚。

### 候选人

候选人把上线前判断框成：

- `quality gate + recovery gate`

核心回答：

- 任务分级：
  - `P0` 高风险不可逆任务
  - `P1` 中风险可恢复任务
  - `P2` 低风险可重试任务
- release gate 至少看四件事：
  - `critical false accept rate`
  - `completed-after-recovery`
  - `correction specificity`
  - `average turns / tail latency`
- 绝对不能放行的 false accept：
  - 目标状态根本没落地却被判完成
  - 部分完成被当最终成功并继续触发后续不可逆步骤
  - 高价值任务高置信 accept 但缺少 post-check 证据
  - 关键对象 / 目标 / 关系判断错却继续往后执行
- 可接受的 over-reject：
  - 主要发生在 P1/P2
  - reject 后能给出具体 correction
  - 1-2 轮内显著提高真实完成率
  - tail 不明显恶化
- 重点指标和 sample-level 信号：
  - `task success rate`
  - `false accept rate`
  - `over-reject rate`
  - `completed-after-recovery`
  - `correction specificity score`
  - `average turns / p95 turns`
  - `rollback / escalation to human`
  - `post-check 不闭环`
  - `generic correction`
  - `同一 near-success 状态反复打转`
  - `trace 与最终状态不一致`
- 灰度三步：
  - `shadow mode`
  - `assisted mode`
  - `risk-tiered rollout`
- 最关键原则：
  - `高价值任务上的伪成功，权重高于平均分`
  - 若高风险不可逆路径上的 near-success 伪成功仍存在，优先 `回滚` 或退到只读/需确认模式
  - 可恢复任务上，可 `限流上线`
