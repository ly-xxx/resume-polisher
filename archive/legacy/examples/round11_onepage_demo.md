# Round 11 - 一页纸简历驱动动态面试（V9）

日期：2026-04-02

外层简历：

- `<onepage-resume-file>`

内层素材库：

- `<full-material-bank-file>`

## Q1

### 面试官

先别展开太细。你基于这页简历，用 1 分钟讲清你最强的两段经历，按 `任务是什么 -> 最大难点是什么 -> 你具体做了什么 -> 最后带来了什么变化` 这个顺序来讲。我更想听你怎么选 strongest story，以及为什么这两段最能证明你适合核心 Agent 岗。

### 候选人

如果只从这页简历里选两段最能代表我适合核心 Agent 岗的经历，我会选 `多模态任务执行、验证与 Replay 闭环系统` 和 `Embodied-R1 / R1.5 后训练`。我刻意这样选，是因为一段最能证明我做过真实 Agent 系统闭环，另一段最能证明我不是只会做 workflow，还能把失败样本转成后训练和 checkpoint 迭代判断。

第一段是 `多模态任务执行、验证与 Replay 闭环系统`。任务是把开放自然语言任务拆成多步 workflow，串起 planning、tool use、state perception 和 execution，去完成 pick/place、rearrangement 这类多模态任务。最大难点不是系统能不能跑，而是 `stage finished != task completed`，也就是动作执行完了不等于任务真的完成。我具体做的核心是 verifier 和 replay 这条链，围绕 false accept、post-place completion check、failure attribution 和 recovery 做重构，把问题从“最后没成功”进一步定位到到底是 place 阶段、completion judgment 还是上游 stage 的问题。最后带来的变化是，系统从“能执行”收敛到了“可验证、可回放、可恢复”，这对核心 Agent 岗很关键，因为真实业务最怕的不是 crash，而是伪成功。

第二段是 `Embodied-R1 / R1.5`。任务是让多模态模型同时具备定位、规划、纠错和完成态判断能力。最大难点不是让模型会回答，而是让它在 near-success、completion judgment、correction 这些 verifier-sensitive 边界样例上别提前 accept。我具体做的是围绕这些难例做样例可验证化改写、question-verification pair 构造、checkpoint 对比和 hard-slice 复盘，去看 SFT 和最终 RFT 在 false accept、completion judgment 和 correction specificity 上到底差在哪。最后带来的变化不是一句“模型更强了”，而是能支持 targeted RFT、数据补强和 verifier 方向判断。我觉得这段最能证明，我不只是会做系统，还能把系统里发现的问题转成后训练迭代，这和核心 Agent 岗很相关。

## Q2

### 面试官

那我们先深挖你这条“多模态任务执行、验证与 Replay 闭环系统”。你挑一个你亲手复盘并且最后真的推动了 verifier 或 recovery 改动的具体 episode，按真实排查顺序讲一遍：`任务是什么 -> 为什么表面上像成功 -> 你先看了哪些信号把问题定位到 completion judgment，而不是 planner / tool / execution -> 你具体改了什么 -> 改完以后系统行为有什么变化`。

### 候选人

我讲一个我亲手复盘过，而且最后确实推动了 verifier 改动的 episode。任务本身很简单，就是自然语言指令：`把黄色球放到紫色盘子里`。这个 case 很典型，因为它不是完全失败，而是很容易出现 `near-success / false accept`，也就是系统表面上看起来做完了，但任务语义上其实没真正完成。

它表面上像成功，是因为抓取点和放置点都不离谱，`trajectory preview` 可达，五阶段执行日志也都正常走完，底层没有报错，夹爪也按预期开合。也就是说如果只看“执行完了没有”，它会被默认当成 success。

我当时按固定顺序排查。第一步先看 `debug_pick_point / debug_place_point`，判断问题更像出在 pick 还是 place；这个 case 里抓取点相对合理，所以先盯 place。第二步看 `trajectory preview` 和五阶段日志，确认 planner 和执行链有没有崩；这里轨迹是通的，所以先把“planner 错了”或“执行没到位”排掉。第三步去 replay 这条 episode，对着 `data.hdf5 + meta.json` 和实际回放看 release 前后状态，最后发现球只是落在盘沿或边界附近，并不是稳定的“在盘内”完成态。所以这不是 `stage failed`，而是 `stage finished but task not completed`，问题落在 completion judgment。

我推动的改动主要有三件事。第一，把 `stage finished` 和 `task completed` 显式拆开，place 执行完以后不能直接记 done。第二，把完成态判断收紧成 `task identity / target relation / stability` 三层，像落在盘沿、边界或退开后不稳定的，不再直接记 success，而归成 `near-success`。第三，把 recovery 逻辑和 failure attribution 绑在一起：如果 replay 之后发现对象和目标都对，只是关系差一点，就走局部 correction；如果更早阶段拿错对象或识别错目标，才往上游 rollback。

改完以后，这类 pseudo-success 不容易再被放过了。以前它会流进 success bucket，现在更稳定地会被 verifier 拦下来，或者在 replay / case review 里被明确标成 `near-success / false accept risk`，后续要么触发局部 correction，要么进入复盘。这段经历最能说明，我做的不是单纯让系统跑起来，而是把它从“能执行”推进到了“可验证、可回放、可恢复”。

## Q3

### 面试官

我们换一条线，确认一下你的广度。你在这页简历里还有 `CellAgent` 和 `Embodied Arena / Eval` 两段，这两段都不是纯业务 Agent，但我想听你把它们翻成通用核心 Agent 语言。你选其中一段最有代表性的经历，讲清楚：`原始任务场景是什么 -> 你具体做了什么判断或迭代工作 -> 你怎么看出平均分/最终答案不够用，必须引入 evaluator、sample-level review 或 failure taxonomy -> 这套方法如果迁到阿里/字节常见的工具调用或工作流 Agent，会怎么用`。

### 候选人

我会选 `CellAgent` 这段来讲，因为它最适合翻成通用核心 Agent 语言。表面上它是单细胞分析场景，但真正值钱的不是领域本身，而是它本质上是一个复杂的 multi-step tool-use workflow，而且任务天然不是“调用一下工具就结束”，而是要形成一个可审的 comparative conclusion。

原始任务场景可以理解成：用户问的是 comparative workflow 问题，比如“比较 treatment 前后某类细胞状态是否变化，并给出证据”。这类任务最大的难点，不在于工具会不会调，而在于系统特别容易 detour。也就是工具都调了、答案也写出来了，但它走的是描述型路径，不是真正在回答比较问题。

我在里面做的，是基于真实 task trace 去看：comparative task 有没有先把 `comparison axis` 说清楚，有没有定义应该产出的 `evidence slot`，最后 evaluator 看见的是不是真正的证据闭环，而不是一段写得很像的 narrative。后面我参与推动的，就是把这类 recurring bad case 收成 review checklist，让 comparative task 的评审和迭代不再停在“这段话像不像答案”，而是围绕 comparison axis、evidence slot 和 failure stage 去看。

我为什么会觉得平均分或最终答案不够用？因为这种系统最危险的错法，恰恰不是完全失败，而是 pseudo-success。一个 comparative task 的 final answer 可能看起来很完整，也引用了几个工具结果，但回 trace 会发现：它其实没有真正建立 `treated vs control` 这条比较关系，只是先做了 annotation、再做了描述，最后拼出一个听起来合理的结论。只看最终答案或 aggregate metric，都会误判。

如果把这套方法迁到阿里/字节常见的工具调用或工作流 Agent，我觉得是非常直接的。比如做企业工作流 Agent，任务是“比较两版销售报表，找出异常原因并给出结论”。这时 planner 不能只说“读取报表、分析数据、总结结果”，而要显式写清 comparison axis；executor 调的工具也不能只为了产出更多文本，而要真的补到 evidence slot；evaluator 则不能只看最后一段总结顺不顺，而要看这个结论有没有建立在对的 comparison axis 上、有没有漏关键 evidence、有没有出现“用描述代替比较”的 detour。

## Q4

### 面试官

我们最后深挖一下你这条 `Embodied-R1 / R1.5`。你就挑一个你实际分析过、而且最后真的影响了后续迭代判断的 verifier-sensitive 样例，按这个顺序讲清楚：`原始样例是什么，为什么它对模型最容易形成 false accept 或边界误判 -> 你们怎么把它改写成更适合训练和判断的形式，比如 question-verification pair -> 你对比了哪两个 checkpoint 或训练阶段，它们在这个样例上的输出差异是什么 -> 这个差异最后怎么让你们决定做 targeted RFT/GRPO-style 迭代、补 hard slice，还是调整 verifier / 评测方式`。

### 候选人

我挑一个我实际分析过很多次、而且最后确实影响了后续迭代判断的样例类型来讲：`near-success 的 completion judgment + correction`。这类样例最容易形成 false accept，因为模型并不是完全不会，而是会高置信地把“差一点”说成“已经完成”，或者虽然说未完成，但 correction 很泛，没有真正对准失败点。

普通 QA 学不好这类样例，是因为模型很容易学成一句“看起来合理的话”。尤其在 near-success 场景里，它会说“目标物体已经基本到位，因此任务可以认为完成”，语言上没问题，但对任务闭环没有帮助。只靠普通 SFT 也容易停在这里，因为 SFT 擅长把 schema 教会模型，但这个问题最难的不是格式，而是边界。很多时候 SFT checkpoint 已经会答了，但还是容易 early accept，或者 correction 只会泛泛地说“再调整一下位置”。

所以我们后来更认同把它做成更 verifier-sensitive 的训练对象，也就是 `question-verification pair`。不是只留一个问题和一句自由文本回答，而是把样例拆成：任务目标、当前状态是不是满足完成条件、如果不满足违反的是哪条 verification condition、下一步 correction 应该针对哪个失败点，以及关键的 verification slot。对这类样例，我最关注的是对象是否正确、目标关系是否真的成立、状态是否稳定。

我实际做对比时，最有信息量的一组 checkpoint 就是 `Embodied-R1.5-SFT` 和最终 `Embodied-R1.5`。SFT 阶段已经学会按 schema 回答了，但更容易提前 accept，或者虽然判断成未完成，correction 还是很泛。到了最终 RFT 阶段，completion judgment 更收紧了，更愿意明确说“还没完成”，correction 也更贴状态，不再只是模板化地说“重试”，而是更像在针对具体失败点修。

这个观察和结果侧是对得上的。比如 planning/correction 这一块，`Embodied-R1.5-SFT` 到最终 `Embodied-R1.5` 的 overall 是 `62.62 -> 65.33`，`EgoPlan2` 是 `49.9 -> 53.82`，`Cosmos (Reason)` 是 `62.2 -> 69.34`，trace / visual prediction 这类和状态边界相关的指标也继续变好。但我也很看重另一件事：不是所有 benchmark 都线性上涨，这说明 checkpoint comparison 不能只看 average，而要回到 hard slice 和 verifier-sensitive 样例本身。

这个差异最后对后续迭代的影响非常明确：第一，保留 targeted RFT / GRPO-style 阶段，因为这类问题难的是边界，不是格式；第二，专门补 near-success、completion judgment、correction-needed 这类 hard slice，而不是泛泛补数；第三，verifier 和评测方式本身也要跟着收敛，否则训练和 checkpoint 对比都会被污染。

## Q5

### 面试官

最后一题，我们看岗位迁移和你能不能把几段经历真正收成一套方法。假设你入职后接一个阿里/字节核心 Agent 场景，比如“带工具调用的多模态工作流 Agent”，线上经常出现那种表面上流程跑通了、但结果其实没真正闭环的伪成功。你结合前面讲过的执行闭环、CellAgent 的 evaluator 思维、`Embodied-R1 / R1.5` 的 verifier-sensitive 后训练、`Embodied Arena` 的 sample-level evaluation，按这个顺序讲一遍：`你会怎么拆 workflow 和定义 planner / executor / verifier / rollback -> 你会怎么定义 false accept 并设计 sample-level 评测和 failure taxonomy -> 什么时候你会优先改 workflow / evaluator，什么时候会进入 targeted post-training 或 hard-slice 补数 -> 你会用什么信号判断这套 Agent 已经值得上线或继续放量`。

### 候选人

如果我接的是一个阿里/字节典型的核心 Agent 场景，比如“带工具调用的多模态工作流 Agent”，我不会先把它当成一个单纯的模型问题，而会先把它收成一条闭环：`planner -> executor -> verifier -> rollback -> offline iteration`。我第一件事一定是把 `stage finished` 和 `task completed` 显式拆开。

`planner` 负责把任务结构化成可验证的执行计划，定义任务目标、关键约束、evidence slot 和最终必须成立的 post-condition。`executor` 负责具体调工具，但不是“把工具全调一遍”，而是要产出能支撑下一步判断的中间结果。`verifier` 负责把“流程通了”和“任务真的完成了”区分开，检查 evidence slot 有没有补齐、最终 post-condition 有没有成立、有没有出现 pseudo-success。`rollback` 按 failure stage 做：局部 evidence 缺失或 near-success，就走局部 correction；如果 planner 任务约束错了或工具路由一开始就偏了，就上游回退。

`false accept` 我会定义成：流程上看像完成了，甚至 final answer 也很像样，但关键 post-condition 没成立，或者 evidence slot 其实没补齐。常见的几类是：unsupported conclusion、wrong relation but plausible wording、tool succeeded but task not closed、evaluator false pass。评测上我不会只看 overall average，而会切 sample-level hard slice，比如 evidence-missing、boundary case、tool-routing error、completion judgment、correction-needed，并把 bad case 分成 `planner miss`、`routing detour`、`verifier false pass`、`verifier false reject`、`rollback inefficiency` 这些 failure taxonomy。

什么时候改 workflow / evaluator，什么时候做 targeted post-training？我的顺序是固定的：如果 replay 或 trace 一看就知道任务结构化错了，或者 verifier 根本没检查核心 post-condition，那我先改 workflow / evaluator；如果 workflow 比较清楚，但 current evaluator 看不出某类 hard slice，那我先补 sample-level 评测和 failure taxonomy；如果 verifier 和评测都已经相对稳定了，但模型在同类样例上还是持续 false accept，或者 correction 总是很泛，那我才明确进入 targeted post-training，用 verifier-sensitive 的 question-verification pair、hard-slice 补数和 targeted RFT / GRPO-style 训练去压边界。

我判断这套 Agent 值不值得上线或继续放量，不会只看总成功率，而会看几组更接近真实上线判断的信号：`false accept rate`、hard-slice completion precision、evidence completeness、rollback 之后的恢复成功率、verifier false reject，以及 sample-level failure distribution 是否已经收敛。如果 average 看着不错，但 false accept 和 hard-slice precision 不稳，我不会让它直接上主执行链。
