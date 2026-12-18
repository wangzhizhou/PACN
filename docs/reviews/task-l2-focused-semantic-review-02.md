# Task Specification L2 Semantic Review — Focused Batch 2

- Review record: `PACN-TASK-L2-FOCUSED-02`
- Date: 2026-12-19
- Branch: `conformance/phase4-executable-baseline-v4`
- Normative baseline: Task Specification v0.1.22 (Accepted; unchanged)
- Profile baseline: `pacn:mvp-protocol-v1/0.1.0` (accepted)
- Candidate profile: `0.1.1` (Draft; not accepted)
- Status: **逐项审查完成一轮；存在阻断项；不授予 L2**

## 1. 审查范围与结论口径

本批逐项复核上一批未覆盖的 55 个 Scenario 和 47 个 Vector，并对照 Task v0.1.22、Core Semantic Test Vectors、Node、Capability、Security、Scheduling、Execution、Artifact、Common Error Model 及 Profile 0.1.1 Draft。

判定：
- **语义明确**：现有规范已能给出唯一、可观察的结果；仍需 Fixture/独立实现验证。
- **需补验收判据**：语义基本存在，但必须明确外部可观察状态、事件或错误。
- **规范候选修订**：现有文字无法唯一决定结果，提出最小补充，不修改已接受规范。
- **阻断**：跨权威边界未定义，不能以测试假设补齐。

本批没有修改已接受的 Task Specification v0.1.22，也没有修改 Runtime。

## 2. 55 个剩余 Scenario 逐项审查

| Scenario | 主题 | 审查结论与可判定结果 |
|---|---|---|
| TASK-CONF-001 | Task 创建与身份 | 需补验收判据：成功接受后必须返回稳定 TaskRef、Submitter PrincipalRef 与域标识；不得把提交者等同 Worker。拒绝请求不得留下已接受 Task。 |
| TASK-CONF-004 | Task Class 标识 | 语义明确：缺少命名空间或未知必需类定义时拒绝；错误必须区分格式错误与不支持语义。 |
| TASK-CONF-005 | 任意 Shell | 语义明确：默认拒绝；无 Executor 启动证据。不能只验证返回错误，还应验证没有进程启动。 |
| TASK-CONF-006 | 参数/Executor 版本 | 需补验收判据：类型、范围、必需字段与 Executor 版本均在 Admission 阶段验证；失败不得创建 Attempt。 |
| TASK-CONF-007 | 未知 Task Class | 语义明确：未知必需类不得被当作通用任务执行；不得选择“最接近”定义。 |
| TASK-CONF-009 | Node 生命周期 | 需补验收判据：暂停/撤销的 Node 不得被视为 Worker eligible；必须区分生命周期拒绝与角色缺失。 |
| TASK-CONF-010 | Capability 不满足 | 语义明确：明确 no_match 与 indeterminate；缺失/陈旧证据不得解释为满足。 |
| TASK-CONF-011 | 资源不可用 | 需补验收判据：资源缺失、不可强制执行与 Executor 不存在是不同原因；Admission/LaunchGate 均不得静默降级。 |
| TASK-CONF-014 | Worker Claim 绑定 | 语义明确：Claim 必须绑定完整 TaskRef、AttemptRef、Worker NodeRef 和 generation；错绑拒绝。 |
| TASK-CONF-015 | Claim 失效/撤销 | 语义明确：过期、撤销、superseded generation 不可继续授权；Lease 过期不等于进程已停止。 |
| TASK-CONF-016 | 重复投递与 Claim 幂等 | 需补验收判据：相同逻辑操作返回同一 Claim/Attempt 结果；重复请求不得产生第二个有效独占 Claim。 |
| TASK-CONF-019 | 副作用与重试安全 | 语义明确：不确定副作用不得自动重试；缺少证据不等于无副作用。 |
| TASK-CONF-023 | 取消请求 | 需补验收判据：取消请求、Worker 接收、进程停止确认是三个不同事实；只有后者或等效权威证据可支持 cancelled。 |
| TASK-CONF-024 | 取消授权 | 语义明确：授权拒绝不得改变 Task/Attempt 状态；错误原因不得泄露未授权资源信息。 |
| TASK-CONF-025 | 取消确认 | 语义明确：控制面确认不等于 Worker 停止；必须有与 Attempt/Claim generation 绑定的停止证据。 |
| TASK-CONF-027 | Deadline 与 Timeout | 需补验收判据：deadline miss、执行超时、观察超时、断连必须分别呈现；不能把 deadline passage 当作进程停止证据。 |
| TASK-CONF-029 | Claim/Lease 边界 | 语义明确：半开区间、到期相等即失效；更新由 Claim Authority 的线性化接受点决定。 |
| TASK-CONF-032 | Task 安全约束 | 需补验收判据：Task 声明不能自行授予权限；资源、网络、工作区和副作用范围必须由权威策略约束。 |
| TASK-CONF-035 | 版本兼容 | 语义明确：Task Specification、Task Class、Executor 版本各自独立；未声明兼容对时精确匹配。 |
| TASK-CONF-036 | Task/Attempt 生命周期 | 需补验收判据：Task 聚合状态必须由 Attempt 和已接受 Reconciliation 计算；不能用 Worker 最后一次消息直接覆盖。 |
| TASK-CONF-037 | 终态不可变 | 语义明确：终态不得改写；更正必须以可审计 correction/superseding record 表示。 |
| TASK-CONF-038 | 错误结果分类 | 需补验收判据：错误类别、阶段、结果状态分离；cancelled/unknown 是结果，不是错误类别。 |
| TASK-CONF-039 | 任务契约完整性 | 语义明确：显示文本不能替代结构化 Task Class、参数、输入输出、资源和副作用契约。 |
| TASK-CONF-041 | 兼容性与未知字段 | 需补验收判据：可忽略字段必须明确标为 optional 且语义无变化；未知 mandatory field/semantic 必须拒绝。 |
| TASK-CONF-042 | Idempotency retention | 语义明确：Profile 0.1.1 Draft 给出至少 24h 保证窗口；窗口后不得把不确定提交自动当作新提交。 |
| TASK-CONF-044 | 默认资源值 | 语义明确：只有 pinned immutable class 定义的默认值可补齐；默认值及生效值必须可读回。 |
| TASK-CONF-047 | 显式资源限制 | 需补验收判据：类定义要求显式值时，缺失任何必需资源/retry 限制均在 Admission 拒绝。 |
| TASK-CONF-048 | Worker 断连 | 语义明确：可能已启动或产生副作用时必须 lost/unknown；断连不得变成 cancelled/failed。 |
| TASK-CONF-049 | 执行中取消后断连 | 语义明确：没有停止证据则保持不确定；禁止伪造 cancelled。 |
| TASK-CONF-050 | 无 Idempotency Key | 需补验收判据：必须显式告知重试可能创建新 Task；不得声称自动去重。 |
| TASK-CONF-051 | Task/Attempt 事件乱序 | 语义明确：按各自权威序列处理；缺口缓冲；冲突不 last-write-wins。 |
| TASK-CONF-052 | 资源字段省略 | 语义明确：按 pinned class default 应用并暴露，或拒绝；不得产生无限预算。 |
| TASK-CONF-053 | Claim/Preparing 取消 | 语义明确：只有权威 no-start 证据才允许 Attempt cancelled；单纯超时/断连不足。 |
| TASK-CONF-054 | 不同 Class 的必填策略 | 需补验收判据：对默认值型与显式必填型 Task Class 分别验证，不得跨类继承默认。 |
| TASK-CONF-064 | Deadline 与 lost Attempt | 语义明确：存在 unresolved Attempt 或副作用时不得直接 timed_out；需先 Reconciliation。 |
| TASK-CONF-065 | 取消与成功/失败竞争 | 语义明确：有效 Worker 终态事实不被 cancel_requested 覆盖；聚合结果按规范重算。 |
| TASK-CONF-066 | Worker 确认取消 | 需补验收判据：停止证据绑定准确 Attempt 和 generation；其他 Attempt 未解决时 Task 不得 cancelled。 |
| TASK-CONF-067 | 重复/冲突终态 | 语义明确：同 ID 同语义重复幂等；同 ID 异语义或两个互斥终态进入冲突/人工审查。 |
| TASK-CONF-068 | Attempt 序列缺口 | 语义明确：高序列先到不得应用；缺口补齐后按连续顺序应用。 |
| TASK-CONF-069 | Worker 重启 | 需补验收判据：重启后必须证明序列连续；无法证明则 lost/uncertain，不得重置序列。 |
| TASK-CONF-070 | 两类事件交错 | 语义明确：Task Authority sequence 与 Worker Attempt sequence 独立；不得比较不同域序号。 |
| TASK-CONF-075 | 版本 token 格式 | 语义明确：空值、非法字符、超长、空白均 invalid_request；不做 normalize。 |
| TASK-CONF-076 | 不可变定义 | 语义明确：相同 class/version 改变语义必须冲突；新语义使用新版本。 |
| TASK-CONF-077 | 不支持版本 | 语义明确：unsupported_contract；不得回退 latest/nearest version。 |
| TASK-CONF-078 | 唯一默认版本 | 语义明确：接受时固定并暴露解析出的精确版本。 |
| TASK-CONF-079 | 无唯一默认 | 语义明确：Admission 失败，不得猜测。 |
| TASK-CONF-080 | 不透明版本比较 | 语义明确：1.10 与 1.9 不做词典序或数字序推断。 |
| TASK-CONF-096 | lost Attempt 超时确认 | 需补验收判据：必须同时有 enforced limit、进程停止和结果/副作用证据；否则仍 unresolved。 |
| TASK-CONF-109 | 副作用确定性 | 需补验收判据：none_known 需要权威无副作用证据；missing/conflicting evidence 为 may_have_occurred。 |
| TASK-CONF-071 | 跨域 Task 身份 | 语义明确：TaskRef 必须包含 Administrative Domain ID 与 Task ID；不同域的相同裸 ID 不得合并。 |
| TASK-CONF-072 | Submitter/Node 身份 | 语义明确：PrincipalRef 与 NodeRef 是不同类型，即使文本相同也不得互换。 |
| TASK-CONF-073 | Worker 引用 | 语义明确：裸 Node ID 不构成完整 Worker 身份；缺少域标识的引用拒绝。 |
| TASK-CONF-074 | Attempt 身份 | 语义明确：AttemptRef 必须由完整 TaskRef 与 Attempt ID 组成；跨 Task 重复 Attempt ID 不冲突。 |
| TASK-CONF-081 | Common Error Model 映射 | 需补验收判据：role denial、policy denial、capability indeterminate、resource shortage 各自映射对应稳定类别/phase，不得混淆。 |
| TASK-CONF-082 | Cancelled/Unknown 结果 | 语义明确：cancelled/unknown 是 Task 结果状态，不是错误类别；错误字段不得覆盖结果。 |

> 计数校验：本表列出 55 个唯一 pending Scenario ID；不将已覆盖场景重复计入。

### 主题结论

- **取消/终态竞争**：核心状态机基本明确；主要验收风险是 no-start/stop 证据是否来自可信执行边界，以及 Worker event 与 Task Authority reconciliation 冲突时的处理。
- **事件序列连续性**：Task 与 Attempt 双序列域已经明确；Worker 重启后无法证明连续性必须 fail closed。Fixture 需覆盖缺口、重放、冲突 ID、旧 Claim generation 和跨序列域交错。
- **身份与版本**：TaskRef、AttemptRef、PrincipalRef、NodeRef 的类型边界明确；Task Class 与 Executor 版本不得混用或推断兼容。
- **资源约束**：资源单位、请求值/可执行限制、类默认值和显式必填语义已明确；剩余重点是可观察的 Admission 与 LaunchGate 拒绝原因及无进程启动证据。
- **错误语义**：必须引用 Common Error Model 的稳定类别/phase；不得在 Task 结果状态与错误类别之间互相替代。错误码映射未由本轮独立实现验证。

## 3. 47 个剩余 Vector 逐项审查

| Vector | 覆盖语义 | 判定与关键断言 |
|---|---|---|
| TASK-V-001 | claimed + no-start cancel | 语义明确；仅有权威 no-start 证据才允许 cancelled。 |
| TASK-V-002 | preparing + no-start cancel | 语义明确；与 V-001 同规则，需证明 Executor 未启动。 |
| TASK-V-003 | claimed/preparing + timeout/disconnect | 语义明确；不得确认 cancelled，保留 uncertainty。 |
| TASK-V-004 | lost 后 late running | 语义明确；拒绝 Attempt 回退到 running。 |
| TASK-V-005 | superseded Claim 结果 | 语义明确；可留作 evidence，不得直接成为当前权威结果。 |
| TASK-V-006 | Class 默认资源/重试值 | 语义明确；应用 immutable defaults 并暴露 effective values。 |
| TASK-V-007 | Class 要求显式字段 | 语义明确；缺失必填预算/重试字段时 Admission 拒绝。 |
| TASK-V-008 | 不确定副作用自动重试 | 语义明确；无安全声明或 reconciliation 证据不得重试。 |
| TASK-V-009 | 默认顺序执行 | 语义明确；前一 Attempt 活跃时不得启动第二个。 |
| TASK-V-010 | 并发定义不完整 | 语义明确；缺 bounded concurrency/total aggregation rule 时拒绝并发。 |
| TASK-V-011 | 成功与未解决 Attempt 并存 | 语义明确；保留 unknown/manual_review，不允许成功掩盖副作用风险。 |
| TASK-V-017 | running + lost | 语义明确；Task 仍 running，但禁止终态化直至 lost 被安全解决。 |
| TASK-V-018 | deadline + lost side effects | 语义明确；不得仅因 deadline 经过而 timed_out。 |
| TASK-V-019 | cancel 请求后 Worker succeeded/failed | 语义明确；有效终态事件胜过请求状态，按聚合规则决策。 |
| TASK-V-020 | Worker 确认 stopped/cancelled | 语义明确；Task 等待全部相关 Attempt。 |
| TASK-V-021 | 终态重复/冲突 | 语义明确；重复幂等，冲突进入 reconciliation。 |
| TASK-V-022 | 序列 3 先于 2 | 语义明确；缓存 3，不先应用。 |
| TASK-V-023 | Worker 重启丢失序列连续性 | 语义明确；Attempt lost/uncertain，不允许 sequence reset。 |
| TASK-V-024 | Task/Attempt 事件交错 | 语义明确；不同 authority sequence domain 不可比较。 |
| TASK-V-025 | 跨域 Task ID 冲突 | 语义明确；TaskRef 包含 Administrative Domain ID。 |
| TASK-V-026 | PrincipalRef 与 NodeRef 同文本 | 语义明确；typed references 不得强制转换。 |
| TASK-V-027 | 跨 Task 重复 Attempt ID | 语义明确；AttemptRef 由 TaskRef + Attempt ID 唯一限定。 |
| TASK-V-028 | 版本 token 非法 | 语义明确；invalid_request，拒绝 normalize。 |
| TASK-V-029 | 唯一 class default | 语义明确；Task 固定并暴露精确版本。 |
| TASK-V-030 | 多版本无默认 | 语义明确；拒绝任意选择。 |
| TASK-V-031 | 请求不支持的 class version | 语义明确；unsupported_contract，无 fallback。 |
| TASK-V-032 | Executor 1.10/1.9 | 语义明确；不透明 token，无隐式排序。 |
| TASK-V-033 | Task Class 1.10/1.9 | 语义明确；精确身份比较，不做 lexical/numeric ordering。 |
| TASK-V-034 | 聚合身份引用 | 语义明确；域、Task、Attempt、Worker、Submitter、Executor 类型各自独立。 |
| TASK-V-035 | Task Class 完整契约 | 语义明确；class/version、IO、资源、副作用、Executor 与 Secret 边界均需明确。 |
| TASK-V-040 | Claim 绑定/独占/fencing | 需补验收判据；必须观察当前 Claim generation、Worker/Attempt binding、独占性及旧 generation 拒绝。 |
| TASK-V-041 | 重复 Task/Attempt 投递 | 需补验收判据；重复投递不得新建 Task/Claim；Retry 必须新 Attempt 并保留历史。 |
| TASK-V-045 | Task 错误映射 | 需补验收判据；各错误原因/phase 必须映射 Common Error Model，且不得泄露敏感细节。 |
| TASK-V-047 | Specification/Class/Executor 版本兼容 | 需补验收判据；未知 mandatory semantics 拒绝，原 Task 生命周期固定在原定义版本。 |
| TASK-V-048 | Side effects + bounded fields | 语义明确；未声明副作用按可能有副作用处理，资源/重试不得无界。 |
| TASK-V-050 | Worker terminal event authority | 语义明确；旧 Claim event 仅 evidence，Worker sequence 与 Task sequence 分离，重启不可重置。 |
| TASK-V-051 | Claim expiry before/equal/after | 语义明确；严格半开区间，到期相等无效。 |
| TASK-V-052 | Claim Authority renewal ordering | 语义明确；以 Claim Authority 接受线性化点为准，不看 intermediary arrival。 |
| TASK-V-053 | renewal at expiry | 语义明确；恰好到期时续租拒绝。 |
| TASK-V-054 | renewal/revocation ordering | 语义明确；同时间戳用 authority order；revocation 后不可复活。 |
| TASK-V-055 | Launch validity uncertainty | 语义明确；无法证明有效即拒绝启动。 |
| TASK-V-056 | grace period | 语义明确；仅可延迟 recovery，不延长 Claim authority。 |
| TASK-V-057 | reconciliation sequence | 语义明确；权威序号决定记录顺序，不用时间戳/到达顺序。 |
| TASK-V-058 | reconciliation duplicate/conflict | 语义明确；同内容重复幂等，ID/sequence 异义复用冲突。 |
| TASK-V-059 | reconciliation 分支竞争 | 语义明确；同一 predecessor 只能有一个被接受的 successor；另一个 stale conflict，不允许分叉。 |
| TASK-V-060 | late Worker evidence vs reconciliation | 语义明确；仅 evidence，改变有效结论必须追加授权 superseding record。 |
| TASK-V-077 | side-effect certainty | 需补验收判据；四种 certainty 必须由定义/权威证据产生，missing 不可映射 none_known。 |

## 4. 重点规范候选：TASK-L2-MAJOR-001

**问题仍然成立，保持 Major / Open。** TASK-REQ-167 与 TASK-CONF-115 要求 LaunchGate 验证 Node lifecycle，但没有规定 Node lifecycle transition 与 LaunchGate 最终提交之间的原子顺序。仅在 Security decision 后读取一次 revision 仍存在 TOCTOU。

建议的最小候选条款见：
[Task LaunchGate 与 Artifact Authority 最小规范修订候选](task-authority-boundary-candidate-01.md)。

核心原则：
1. Node Authority 对每个 Node 提供单调递增 lifecycle revision/order。
2. LaunchGate 必须在其最终 launch-commit 线性化点向 Node Authority 执行 compare-and-authorize：提交所绑定的 NodeRef/revision 必须仍为当前 eligible revision。
3. Lifecycle transition 若在 launch-commit 前线性化，则 compare-and-authorize 必须失败，且不得启动 Executor。
4. Lifecycle transition 若在线性化点之后发生，不追溯抹除已提交的 LaunchRef；是否终止已启动进程由独立的 revocation/Execution stop 规则处理，不得把 Node 状态变更伪装成进程停止证据。
5. 不同 Authority 的 wall-clock 时间和消息到达顺序不得用于裁决。若 Node Authority 无法提供可验证的原子 compare-and-authorize，LaunchGate 必须 fail closed。

这不要求分布式全局时钟或跨域共识；它要求对单个 Node 的生命周期更新与启动提交有一个权威串行化点。Security 决策仍需满足自身 DecisionOrder/单次消费规则。

## 5. F-005：Artifact 发布与 Task 权威结果接受

F-005 仍然 Open。当前 Artifact Authority 负责对象/传输/完整性/发布，Task Authority 负责 Attempt generation、结果接受和 Task 终态。仅有 Artifact published 不能使 Task 成功。

候选握手：
1. Task Authority 在 Attempt 当前且可提交时创建一次性 Output Reservation，绑定 TaskRef、AttemptRef、Worker NodeRef、Claim generation、输出 slot/name、Task Class version、有效期和约束。
2. Artifact Authority 只接受绑定该 Reservation 的上传/完成请求；校验长度、digest、media type/约束后发布不可变 ArtifactRef，并记录 reservation + producer binding。
3. Artifact publication 通过幂等回执向 Task Authority 提供 ArtifactRef、完整性元数据、reservation ID 和 producer binding。
4. Task Authority 在单一线性化点重新校验 Reservation 未撤销/消费、Attempt generation 仍有提交权、Claim/Worker binding 正确、Artifact 已 published 且完整、Task Class 输出契约满足；通过后将 ArtifactRef 加入 authoritative accepted-output set。
5. 仅 Task Authority 的 accepted-output record 能满足 required output 并允许 Task success。Artifact published、upload completed、Worker success report 都不能替代。
6. 同一 reservation/output 重复提交返回同一接受结果；同一 reservation 绑定不同 Artifact 或不同内容时 conflict。旧 Attempt generation 的 Artifact 可保持为 immutable orphan，但不得成为 accepted Task output。
7. Task Authority 不可用/响应不确定时，不得推断接受成功；使用相同 reservation/idempotency identity 查询或重试，不得创建第二个权威输出绑定。
8. 输出无需 reservation 的 Task Class 必须在 immutable definition 中显式声明；禁止实现自行省略 reservation。

## 6. 当前状态与后续门槛

- Scenario：本批审查了 55 项 pending inventory；上一批 62 项仍保持覆盖记录。Scenario 审查不等于机器执行。
- Vector：本批审查 47 项 pending inventory；上一批 37 项仍保持覆盖记录。
- Requirement criteria：本批提出需补充/修订的验收判据候选；仍需写入 Requirement-level observables 并经 owner approval。
- Fixture：本报告是审查记录，不是已执行 Fixture。
- Major：TASK-L2-MAJOR-001 open。
- F-005：open，等待 Profile 0.1.1 明确握手、幂等、错误映射和证据要求。
- Task L2：未完成。
- Full PACN conformance / L3：未声明。
- Runtime：未修改；未启动 CONF-005/011/015 的实现。

## 7. Requirement-level acceptance criteria and fixture materialization

The follow-on materialization is recorded in [Task Requirement Fixture Batch 01](task-requirement-fixture-batch-01.md).

- Remaining 88 Task Mandatory Requirements now have candidate externally observable acceptance criteria and requirement-linked cases.
- Seven already-reviewed Task requirements not yet referenced by the Task fixture package were also added: TASK-REQ-023, TASK-REQ-057, TASK-REQ-112, TASK-REQ-125, TASK-REQ-126, TASK-REQ-129, TASK-REQ-130.
- The Task fixture package now references all 165/165 Task Mandatory Requirements.
- The package contains 12 fixture files and 164 cases.
- Fixture structure validation passed; no fixture execution or protocol-surface conformance is claimed.
- TASK-L2-MAJOR-001 and F-005 remain Open; the dedicated authority-order and output-acceptance fixtures encode candidate assertions only.

## 8. Formal protocol execution gate

Structural validation is complete. Formal execution is blocked by the current Reference Runtime's missing public protocol surface and Task/Security/Artifact operations; no protocol test was sent. See [Formal Protocol-Surface Execution Readiness](task-protocol-execution-readiness-01.md).
