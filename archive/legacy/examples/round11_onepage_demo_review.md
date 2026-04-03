# Round 11 - 一页纸简历驱动动态面试复盘

日期：2026-04-02

## 面试官公开评价

从这一轮“一页纸简历驱动”的开场表现看，最强的信号有两个。

- 候选人已经能把自己稳定地讲成“核心 Agent 候选人”，而不是“做过具身/评测/论文的学生”；选出来的两段 strongest story 也很对，一段是执行闭环，一段是后训练迭代。
- 候选人的表达没有停在 paper claim，而是自然带出了 `workflow / verifier / replay / recovery` 和 `verifier-sensitive sample / checkpoint judgment / targeted post-training` 这两条主线，这很符合阿里/字节核心 Agent 岗一面想先确认的东西。

如果继续往下深挖，最想确认的是：候选人能不能把这些好框架继续落到更硬的证据上，比如一个真实 false accept trace、一个具体样例改写、一个 checkpoint 对比后真正改变迭代方向的判断。基于这一轮的目标和一页纸简历的使用方式，建议继续推进下一轮。

## 面试官内部 Hiring Memo

- 当前岗位胜任度：中高，适合进入核心 Agent 岗的下一轮深挖，尤其匹配“系统闭环 + verifier/evaluator + sample-level evaluation + 后训练协同”这一类岗位画像。
- 最强录用信号：一页纸首屏就能看出 `一个执行闭环 + 一个后训练 + 一个评测`，候选人开场回答也能主动沿这三条线组织 strongest story，说明岗位叙事已经比较成熟。
- 最强录用信号：候选人会把具身/多模态经历翻译成通用 Agent 语言，而且翻译点是对的，不是泛泛说“都可以迁移”，而是落在 `false accept / verifier / replay / checkpoint / hard slice / targeted RFT` 这些核心判断点上。
- 最强录用信号：开场回答具备“任务-难点-动作-结果”的结构，说明在一面场景里可读性和信息效率都不错，值得继续投入面试时间。
- 最弱证据链：这一轮公开回答主要是开场自述，后面深挖题虽然方向正确，但 hands-on 证据、训练深度、checkpoint judgment 的硬度还没有被完全坐实到终面级。
- 最弱证据链：`Embodied-R1 / R1.5` 虽然叙事方向是对的，但 `GRPO-style / targeted RFT / hard slice` 这些词目前仍偏“有潜力的强信号”，还不是已经完全验证过的强事实。
- 如果继续下一轮会优先确认：一个真实 `false accept / near-success` episode，从信号读取、failure attribution 到 verifier/recovery 改动是否足够手感化。
- 如果继续下一轮会优先确认：一个 `Embodied-R1 / R1.5` 的真实 hard slice 证据链，最好能讲清 `原始样例 -> 改写 -> checkpoint 差异 -> 为什么进入 targeted RFT 或补数`。
- 如果继续下一轮会优先确认：候选人能不能把 `CellAgent evaluator`、`Arena sample-level review` 和 `执行闭环 verifier` 真正统一成业务 Agent 的上线前质量判断机制，而不是三个平行故事。
- 这份一页纸简历是否比之前更会引导高质量问题：是，明显更好。它不再逼面试官钻进低层视觉/机器人实现细节，而是更自然地把问题引到 `workflow、verifier、evaluation、post-training` 这些岗位真正关心的点上。

## 分数

- 评分：`82 / 100`
- 结论：`可推进`

## Controller 复盘

### 一页纸版是否比之前更会引导高质量问题

是，明显更会。

- 它把最强的 hands-on Agent 证据放到了最前面：`多模态任务执行、验证与 Replay 闭环系统`。这会自然把面试官引到 `false accept / replay / verifier / failure attribution`，而不是先卡在“你是不是论文协作型”。
- 每段都更像“任务 + 难点 + 动作 + 结果”，不再像更早的版本那样一上来塞太多机制词。
- 全量细节被下沉到了内层素材库，这个分层是对的：简历负责引题，素材库负责深挖。

### 页面内容密度

当前单页 PDF：

- `candidate_onepage_resume.pdf`

页面内容密度已经接近“刚好占满一页”的实战状态：

- 不空，不会显得单薄。
- 也没有明显挤成“技术报告缩印版”。
- 当前最满的区域是 `后训练 + 技术能力`，但整体仍在合理范围内。

一句话判断：不需要为了凑满再继续加东西。

### 当前最建议作为正式投递稿的文件

- 正式投递稿：`candidate_onepage_resume.pdf`
- 内层备战材料：`candidate_full_material_bank.md`

### 如果继续迭代，最该修的一刀

如果只修一刀，最值得修的是 `后训练｜Embodied-R1 / R1.5` 这一段，把它再收得更“岗位化”一点。

具体方向是：

- 主语更聚焦到 `样例可验证化改写`
- `checkpoint / hard-slice 判断`
- `targeted RFT / 数据补强`

因为整份一页纸里，最容易重新把面试官带去“训练 owner 审问”或“具身细节”的，还是这一段。把这段再收得更像“我最值钱的是训练判断，不是 owner claim”，整份投递稿就会更稳。
