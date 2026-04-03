# Round 12 - 二面深挖（V9）

日期：2026-04-02

外层简历：

- `<onepage-resume-file>`

内层素材库：

- `<full-material-bank-file>`

## Q1

### 面试官

我们直接从 `Embodied-R1 / R1.5` 这条线切。你挑一个你实际分析过、而且最后真的影响了训练决策的 verifier-sensitive hard slice，按二面会关心的这个顺序讲清楚：`这类样例原本哪里最容易出现 false accept 或边界误判 -> SFT checkpoint 在这类样例上具体卡在哪，最终 RFT/GRPO-style 阶段又具体改善了什么 -> 你们当时为什么判断“不是把 verifier 再收紧一点就够了”，而是需要进入 targeted RFT / 补 hard slice / 调训练配比这类更重的动作 -> 这里面的 trade-off 是什么，比如更严的边界会不会伤到别的能力、你们最后靠什么证据决定这个方向值得继续推`。

### 候选人

我挑一个我实际反复分析过、而且最后确实影响了训练决策的 hard slice 来讲：`near-success 的 completion judgment + correction`。这类样例最容易出 `false accept`，也就是模型把“差一点”误判成“已经完成”，从而让系统提前停在伪成功状态。

SFT checkpoint 在这类样例上最典型的卡点是：它已经学会了答题 schema，会输出“完成/未完成 + 原因”，但真正卡住的是边界。它很容易在 near-success 场景里 early accept，或者虽然判断成未完成，但 correction 很泛，比如“再调整一下位置”，没有抓住失败的是 `target relation` 还是 `stability`。这说明普通 QA 或普通 SFT 能教会模型“怎么说”，但不一定能教会模型“什么时候真的算完成”。

所以后面我们围绕这类样例的关键动作，就是把它改写成更 verifier-sensitive 的形式，也就是 `question-verification pair`。不是只保留一个问题和一句自由文本回答，而是把样例拆成：任务目标、当前状态是否满足完成条件、如果不满足违反的是哪条 verification condition、下一步 correction 应该针对哪个失败点、以及对应的 verification slot。对这类 hard slice，我最关心的 verification slot 一般有三类：对象是不是对的、目标关系是不是真的成立、状态是不是稳定。这样改的意义在于，模型不再只是学一句“看起来合理的话”，而是被迫围绕可验证的 post-condition 做判断和修正。

我实际拿来比较的 checkpoint，信息量最大的是 `Embodied-R1.5-SFT` 和最终 `Embodied-R1.5`。SFT 阶段的典型模式是：会用对格式，但更容易提前 accept，或者 correction 过于模板化。到了最终 RFT 阶段，completion judgment 更收紧了，更愿意明确拒绝 false accept；correction 也更贴当前状态，而不是泛泛重试。也就是说，RFT/这类 verifier-sensitive 阶段真正改善的是 decision boundary，而不是语言流畅度。这个现象和公开结果也能对上：planning/correction overall 是 `62.62 -> 65.33`，`EgoPlan2` 是 `49.9 -> 53.82`，`Cosmos (Reason)` 是 `62.2 -> 69.34`；trace / visual prediction 也继续变好，比如 `ShareRobot-V RMSE 20 -> 15.79`，`VABench-V RMSE 11.4 -> 7`。

我为什么判断“不是把 verifier 再收紧一点就够了”，而是需要进入 targeted RFT / 补 hard slice / 调训练配比？因为如果问题只是线上 gate 太松，收紧 verifier 的确可以先拦掉一部分伪成功；但这类样例里更深的问题是，模型本身的判断边界和 correction policy 也不稳。如果只收紧 verifier，它只能告诉你“这次别过”，却不能让模型学会下一步该怎么修，而且 gate 一旦太严，还容易把本来可接受的结果也挡掉，造成 false reject 增加、throughput 下降、交互轮次变长。所以当我看到 SFT checkpoint 在这类 hard slice 上稳定出现 `early accept + generic correction` 时，我会更倾向判断：这不只是 gate 问题，而是应该进入更重的动作，也就是补 hard slice、把样例改成更强的 question-verification pair，并把这类任务放进更 verifier-sensitive 的 RFT/GRPO-style 阶段去压边界。

这里面的 trade-off 也很真实。不是边界越严越好。如果 hard slice 权重拉得太高，模型可能会变得过于保守，明显成功的样例也不敢 accept；或者 planning/correction 提升了，但会干扰别的能力面，比如 pointing 精度、通用认知问答，甚至让整体行为变得更慢、更犹豫。所以我判断这个方向值不值得继续推，不是只看一个总分，而是看几组证据是不是同时成立：hard slice 上的 false accept 有没有稳定下降，明显成功样例上的 false reject 有没有爆炸，planning/correction 和 trace 这类更相关指标有没有改善，整体能力面有没有出现不可接受的回退。

## Q2

### 面试官

那我顺着这个继续往下问一个更像二面中段会碰到的决策题。假设你现在看到的是这种情况：做完一轮 targeted RFT 之后，`planning / correction` 这类 verifier-sensitive slice 确实明显变好了，false accept 也下来了，但与此同时有些 benchmark 没涨，甚至某些样例上 false reject 变多了，模型变得更保守。你如果要在真实项目里做 checkpoint 选择和下一轮迭代决策，会怎么联合考虑这几件事：`哪些指标你会优先信，哪些你只当参考 -> 你怎么判断这是 verifier 门槛过严，还是训练把决策边界推偏了 -> 下一步你会优先调训练配比、补什么 hard slice、改 verifier，还是先改上线策略 -> 最后什么条件下你会让这个 checkpoint 进入更大流量或主执行链`。

### 候选人

如果我在真实项目里看到这种情况，我不会直接问“这个 checkpoint 总分是不是更高”，而是先把决策拆成三层：`风险值不值得接受`、`问题是在 gate 还是在模型边界`、`下一轮该动系统还是动训练`。对我来说，最优先看的不是 overall average，而是和真实主执行链风险最相关的几类指标。

我会把指标优先级排成这样：第一层是 `false accept on critical hard slices`，比如 near-success、completion judgment、correction-needed 这些 slice 上，模型是不是还会把“差一点”误判成“已经完成”；第二层是 `hard-slice completion precision / correction usefulness`；第三层是 `false reject on obvious-success slices`，专门看明显成功样例是不是也开始被卡掉；第四层我才看 overall benchmark 和一般性的 aggregate 指标。线上我还会多看 rollback 触发率、rollback 后恢复成功率，以及平均交互轮次或任务时延。

怎么判断这是 verifier 门槛过严，还是训练把边界推偏了？我会做一个比较明确的分离诊断：第一，固定 verifier 看 raw model behavior。拿同一批 hard slice 和 obvious-success slice，让旧 checkpoint 和新 checkpoint 在同一 verifier 下跑，先看模型本身输出有没有变。如果新 checkpoint 在同一 verifier 下就已经明显更保守，那更像训练把边界推偏了。第二，固定 checkpoint 看 verifier sensitivity。如果 false reject 主要是 verifier 一收紧就上来了，而 raw output 本身没那么大变化，那更像 gate 过严。第三，看错误分布是不是有结构。如果 false reject 主要集中在 borderline-acceptable 样例，通常更像 verifier 定义过严；但如果连 obvious-success 都开始受影响，或者 correction 也变得过度保守，那更像训练把 decision boundary 往“宁可不放过”方向推太多了。第四，看 correction quality。如果 checkpoint 更保守了，但 correction 也更具体、更有用，那说明它可能是在往对的方向走，只是 gate 或阈值还要重新配。

下一步优先调什么，取决于前面的诊断结果。如果主要是 verifier 门槛过严，我不会先动训练，而会先改 verifier 和上线策略，把部分二元 success/failure 判断改成 `success / near-success / failure` 三段式，并把 verifier 的 post-condition 从“完美完成”收回到“语义完成 + 稳定成立”。如果是训练把边界推偏了，我会优先调训练配比和 hard slice，而不是一味继续加大 targeted RFT。我下一轮会补两类数据：一类是 `obvious-success positive slice`，防止模型把正常成功样例也推回去；一类是 `borderline-but-acceptable` 样例，让模型知道什么是可接受完成。如果 correction 还不够具体，我还会补 `successful correction trajectory` 这类样例，让它不只是学会拒绝，而是学会修正。如果问题两边都有，我不会同时大改所有东西，而是先做 verifier calibration + hard-slice rebalance，再观察一次 checkpoint 行为变化。

上线策略上，我不会直接因为 planning/correction 变好就推主执行链。我会先分层上线：shadow mode 或低风险流量，先观察 false accept、false reject、rollback 率和人工兜底成本；然后 limited domain rollout，只放在边界更清楚、失败代价更低的场景里；最后才考虑主执行链。如果 checkpoint 更保守，我甚至会在一段时间里让它做 verifier-assist 或 second-pass reviewer，而不是直接做 primary actor。最后，让它进入更大流量或主执行链的前提至少是：critical hard slices 上的 false accept 稳定下降，obvious-success slice 上的 false reject 没有高到不可接受，rollback 后的恢复成功率是上升的，failure taxonomy 已经开始收敛，线上体验指标可接受。

## Q3

### 面试官

我们把几条线收成一个更像真实业务的系统题。假设你接手一个阿里/字节内部的多模态工作流 Agent，能调工具、能执行多步任务，但线上已经开始出现两类问题：一类是流程跑通了但结果没真正闭环的 pseudo-success，另一类是模型为了保守降低了 false accept，却开始频繁 false reject。你结合你在 `执行闭环`、`CellAgent`、`Embodied Arena` 和 `ER1/R1.5` 里的方法，设计一套 `上线前质量门控 + 离线迭代闭环`，按这个顺序讲：`线上 workflow 里 planner / executor / verifier / rollback 怎么分工 -> evaluator 或 evidence slot 怎么定义，才能让系统不是只看最终答案像不像 -> 离线你怎么做 sample-level review、failure taxonomy 和 checkpoint judgment -> 当线上和离线信号打架时，你最后靠什么做发布、回滚和下一轮 post-training 决策`。

### 候选人

如果我接手的是一个阿里/字节内部的多模态工作流 Agent，我会先把它当成一个“闭环系统问题”，不是单纯模型问题。因为线上常见的两类问题，本质上对应我之前几段经历里最核心的两类风险：一类是 `pseudo-success`，也就是流程通了但任务没真正闭环；另一类是 `false reject`，也就是为了压风险把系统做得过于保守。我会把整套方案拆成四层：线上 workflow 分工、evaluator 和 evidence slot、离线 sample-level 评测与 checkpoint judgment、以及最终发布/回滚/下一轮 post-training 决策。

在线上 workflow 里，我会先把 `planner / executor / verifier / rollback` 的边界钉死。`planner` 要把任务目标、关键约束、成功定义和需要补齐的 evidence slot 明确写出来；`executor` 负责调工具，但不能只追求“工具都调用成功”，而要产出对下一步判断有用的中间结果；`verifier` 负责显式区分 `stage finished` 和 `task completed`，检查 post-condition 有没有成立、evidence slot 有没有补齐、多模态信息和工具结果是不是一致；`rollback` 则按 failure stage 分层，如果是局部 evidence 不足或 near-success，就局部重试或局部重写；如果是 planner 目标定义错了、comparison axis 错了，或者 tool routing 一开始就 detour，那就上游 rollback。

evaluator 和 evidence slot 的核心目的，是让系统不是只看最终答案像不像，而是看证据链完整不完整。这里我会直接借用 CellAgent 里最值钱的方法：对照 evidence slot 去判断这个任务需要哪些关键证据、这些证据是不是来自正确的工具或输入、结论和证据之间是不是同构、有没有 narrative 很流畅但 comparison axis、grounding 或 post-condition 根本没闭环的情况。以业务 Agent 为例，evidence slot 可能包括事实依据、图文一致性、规则命中情况、目标渠道约束以及最终发布条件。这样 evaluator 才不是事后看一眼答案顺不顺，而是像 CellAgent 里那样，真的能反过来约束 planner 和 executor。

离线我会重点做 sample-level review、failure taxonomy 和 checkpoint judgment，而不会只看 overall average。我会先把线上真实 bad case、shadow traffic 和人工复核数据拉下来，按 hard slice 切开，比如 `obvious-success`、`near-success`、`evidence-missing`、`tool-routing detour`、`correction-needed`。然后做 failure taxonomy，把 bad case 按层级归成：`planner miss`、`executor detour`、`verifier false pass`、`verifier false reject`、`rollback inefficiency`。checkpoint judgment 也不能只看总分，我会专门看三类信号：critical hard slice 上 false accept 有没有下降、obvious-success slice 上 false reject 有没有失控、correction 是否真的变得更贴状态，而不是只是更保守。

当线上和离线信号打架时，我的优先级是：先信线上风险，再看离线解释。也就是说，如果线上 critical path 上的 pseudo-success 还在伤业务，哪怕 offline average 很好，我也不会直接放量。反过来，如果离线 hard slice 提示模型更保守了，但线上 verifier 已经把 false accept 压住，而且 false reject 主要发生在可接受边界样例上，我不会立刻回滚训练，而会先做 verifier calibration 和上线策略分层。具体决策上，如果线上主要问题是 `verifier false pass`，我优先改 workflow / evaluator / gate；如果线上 gate 已经很清楚了，但离线 hard slice 一直显示模型 `early accept` 或 correction 过泛，那我会进入 targeted post-training；如果 false reject 已经伤到 obvious-success，rollback 率和人工介入率也上升，我会先限制流量，必要时回退到更稳的 checkpoint，把当前 checkpoint 放到 secondary reviewer 或 low-risk path，而不是主执行链。一个 checkpoint 值不值得进入更大流量，我会看几件事是不是同时成立：critical hard slice 上 false accept 稳定下降，obvious-success 上 false reject 没到不可接受，rollback 后恢复成功率上升，failure taxonomy 开始收敛，线上时延、回合数和人工兜底成本没有被拖坏。
