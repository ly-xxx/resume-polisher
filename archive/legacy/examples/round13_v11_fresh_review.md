# Round 13 - Fresh Round Review (V11)

日期：2026-04-02

## 面试官公开评价

这轮给 `强通过`。

最认可的地方：

- 候选人能从项目内视角把一个 `near-success` hard slice 讲成完整闭环：
  - 如何暴露
  - 为什么它是 `completion boundary` 问题
  - 如何改写成 pair 和 rationale
  - 如何用 cross-checkpoint review 区分“收 gate”还是“投 targeted post-training”
  - 如何迁移到真实业务上线门控
- 候选人不只是会讲 `tool use / verifier / evaluator / post-training`
  - 还能讲清它们如何一起作用
  - 什么时候该把问题定义在数据层、模型层、系统层
  - 什么时候该用 sample-level review 而不是总榜分数
- 候选人对：
  - `false accept`
  - `generic correction`
  - `completed-after-recovery`
  - `release gate`
  的理解明显超过“只会做 benchmark”的候选人

改进建议：

- strongest story 是对的，但一页纸和口头表达都还有一点 `密度高于锋利度`
- 简历上有些 bullet 仍偏“压缩论文摘要”
- 回答里少数地方会先给完整方法论，再落到最关键的一个动作
- 如果能更早亮出：
  - `我当时最关键的判断是什么`
  - `我为什么支持这个 decision`
  - `证据是什么`
  整体攻击性会更强

## 面试官 Private Hiring Memo

建议：`推进，且按强一面通过处理`

结论依据：

- strongest signal 已经坐实
- 候选人能从项目参与者视角讲：
  - `slice 定义`
  - `schema 改写`
  - `review checklist`
  - `checkpoint judgment`
  - `训练 / 系统 trade-off`
  - `上线 gate`

最强项：

1. 对 `completion judgment / correction / verifier` 的关系理解较深
2. `sample-level review` 能真正服务决策
3. 已有一定 `launch judgment`

保留风险：

1. strongest evidence 仍主要集中在 `near-success` 这一条 slice，需要下一轮验证 breadth
2. 训练侧回答更像 `owner summary`，还需验证更细粒度的执行深度
3. 一页纸本身仍稍密，部分 ownership 用词还能再 sharpen

评分：

- `一页纸形式分：30/35`
- `回答与岗位胜任度分：58/65`
- `总分：88/100`

## 候选人 Private Reflection

候选人认为本轮最值钱的地方，是把 `Embodied-R1 / R1.5` 从“做过后训练数据和评测”讲成：

- `completion boundary`
- `question-verification pair`
- `rationale / correction target`
- `checkpoint judgment`
- `targeted post-training`
- `release gate`

并成功翻译到通用 Agent 语境。

候选人还指出当前简历里最像“压缩论文摘要”的几条表述：

- `围绕 correction、completion judgment、near-success 等 verifier-sensitive 难例做样例可验证化改写、question-verification pair 构造与 checkpoint 复盘`
- `基于 hard-slice 分析... 支持 targeted RFT 与数据补强`
- `结合 benchmark 与 demo 复盘，分析 Planner-Grounder-Corrector...`

候选人建议下一轮最该深挖的非 `ER1/R1.5` strongest story 是：

- `多模态任务执行、验证与 Replay 闭环系统`

## Controller Review

这轮应定性为 `强通过`，而且是比较扎实的强通过，不是靠术语密度拿分。

controller 最关键的判断：

- `Embodied-R1 / R1.5` 这条线已经被坐实成一个真实项目参与者闭环：
  - `slice 暴露`
  - `边界定义`
  - `pair/schema 改写`
  - `review checklist`
  - `cross-checkpoint judgment`
  - `targeted post-training`
  - `release gate`
- 这轮最强的信号不只是研究叙事
  - 还包括系统判断和上线判断
- 下一轮不应继续只在 ER1/R1.5 上横向加细节
  - 应优先深挖 `Replay / verifier / recovery` 那条系统故事

## Resume Revision Advice

### 1. 优先改 Embodied-R1 / R1.5 的三条 bullet

建议改成更像大厂会追问的版本：

- `围绕 near-success 场景中的 completion boundary 与 false accept 问题，主推将普通 QA 改写为 question-verification pair，并补充 rationale、correction target 与 final label 等结构，推动这类 verifier-sensitive hard slice 进入 4M+ SFT 与 190K RFT/GRPO-style 的 targeted strengthening 闭环`
- `基于 hard-slice 的 cross-checkpoint review，识别 SFT->RFT 在 false accept、completion judgment 与 correction specificity 上的边界变化，推动 near-success slice 进入 targeted post-training 与数据补强优先级；项目最终在 20+ embodied VLM benchmarks 与 4 个主流 VLA evaluation suites 上取得 SOTA`
- `结合 benchmark、demo 与 replay review，归因 Planner-Grounder-Corrector 闭环在 verifier-sensitive 任务中的收益边界，识别高置信伪成功风险，并将结论回收为 release gate 与 post-check 设计输入`

### 2. 升级 Replay 闭环系统三条 bullet

建议重点强化：

- `主导将开放语言指令拆解为可执行 workflow`
- `stage finished != task completed`
- `verifier / post-check / replay`
- `task identity / target relation / stability`
- `recovery / rollback`

### 3. 做一次全局动词清理

尽量把：

- `参与构建`
- `基于……分析`
- `结合……复盘`
- `支持……`

改成：

- `主推`
- `重构`
- `定义`
- `推动`
- `识别`
- `将……纳入……`
- `用……支撑……`

### 4. 清理项目外部观察者措辞

素材库与备答中，避免使用明显站在项目外部做逆向分析的说法。

统一改成项目参与者视角：

- `我实际参与并能确认的是……`
- `我主推的是……`
- `更底层超参不是我 owner`

## Next-Round Focus

下一轮优先深挖：

- `多模态任务执行、验证与 Replay 闭环系统`

原因：

- 它最能补足 `hands-on system closure`
- 它能验证能力是否跨 `训练判断` 和 `系统闭环` 都成立
- 它最适合继续往：
  - `failure attribution`
  - `recovery / rollback`
  - `release gate`
  这几条大厂最关心的线推进

建议的下一轮主线：

1. 一个典型的 `stage finished != task completed` case
2. verifier / post-check / replay 分别暴露了什么
3. local correction 和 upstream rollback 的分界
4. 如何迁移到真实业务 Agent 上线门控

## QA Cards Update

### Card 1

- 标题：`Near-Success Boundary`
- 题目：讲一个 near-success case，说明它为什么不是 completed
- 要点：
  - `task identity / target relation / stability`
  - `completion boundary`
  - `false accept`

### Card 2

- 标题：`Verifier vs Targeted Post-Training`
- 题目：什么时候该收 gate，什么时候该投入 targeted post-training
- 要点：
  - cross-checkpoint review
  - early accept
  - generic correction
  - over-reject / long turns

### Card 3

- 标题：`Generic Correction to State-Grounded Correction`
- 题目：如何把 generic correction 改成 state-grounded correction target
- 要点：
  - rationale
  - correction target
  - state gap

### Card 4

- 标题：`Release Gate For Agent Systems`
- 题目：把 completion judgment / correction / verifier 迁到 GUI 或 workflow agent，上线前怎么设 gate、灰度、回滚
- 要点：
  - `quality gate + recovery gate`
  - P0 / P1 / P2 分层
  - `高价值任务上的伪成功，权重高于平均分`

### Card 5

- 标题：`Replay Closure Story`
- 题目：讲一个 `stage finished != task completed` 的真实系统 case，如何通过 verifier / replay / recovery 收敛
- 要点：
  - hands-on system closure
  - failure attribution
  - rollback vs local correction
