# 本地技能目录

收录 49 个本地独立技能入口，以及角色引用的 2 个配套技能。Matt Pocock 的同名技能复用 fork 中已有目录，其他技能按用途导入。原有 misc、in-progress 等上游分类继续保留。

## 软件工程（20）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [ask-matt](skills/engineering/ask-matt/SKILL.md) | Ask which skill or flow fits your situation. A router over the skills in this repo. | 复用上游 |
| [code-review](skills/engineering/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\". | 复用上游 |
| [codebase-design](skills/engineering/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary. | 复用上游 |
| [diagnosing-bugs](skills/engineering/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. | 复用上游 |
| [domain-modeling](skills/engineering/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. | 复用上游；[本地差异](local-variants/domain-modeling.patch) |
| [grill-with-docs](skills/engineering/grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. | 复用上游 |
| [implement](skills/engineering/implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. | 复用上游 |
| [implement-spec](skills/engineering/implement-spec/SKILL.md) | Implement the result of /to-spec and /to-tickets in code. | 复用上游 |
| [improve-codebase-architecture](skills/engineering/improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. | 复用上游 |
| [pr](skills/engineering/pr/SKILL.md) | Use when writing a PR body. | 复用上游 |
| [prototype](skills/engineering/prototype/SKILL.md) | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. | 复用上游 |
| [research](skills/engineering/research/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent. | 复用上游 |
| [retro](skills/engineering/retro/SKILL.md) | Conduct a retrospective on a coding session. | 复用上游 |
| [setup-matt-pocock-skills](skills/engineering/setup-matt-pocock-skills/SKILL.md) | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. | 复用上游 |
| [tdd](skills/engineering/tdd/SKILL.md) | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. | 复用上游 |
| [to-spec](skills/engineering/to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | 复用上游 |
| [to-tickets](skills/engineering/to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker). | 复用上游；[本地差异](local-variants/to-tickets.patch) |
| [triage](skills/engineering/triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. | 复用上游 |
| [wayfinder](skills/engineering/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. | 复用上游；[本地差异](local-variants/wayfinder.patch) |
| [wizard](skills/engineering/wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself. | 复用上游 |

## 思考与协作（7）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [grill-me](skills/productivity/grill-me/SKILL.md) | A relentless interview to sharpen a plan or design. | 复用上游 |
| [grilling](skills/productivity/grilling/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. | 复用上游；[本地差异](local-variants/grilling.patch) |
| [handoff](skills/productivity/handoff/SKILL.md) | Compact the current conversation into a handoff document for another agent to pick up. | 复用上游 |
| [teach](skills/productivity/teach/SKILL.md) | Teach the user a new skill or concept, within this workspace. | 复用上游 |
| [to-questionnaire](skills/productivity/to-questionnaire/SKILL.md) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. | 复用上游 |
| [wait-what](skills/productivity/wait-what/SKILL.md) | Stop. That last message did not land: re-pitch it. | 复用上游 |
| [writing-for-agents](skills/productivity/writing-for-agents/SKILL.md) | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. | 复用上游 |

## 自动化与工具（4）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [event-hub-monitor](skills/automation/event-hub-monitor/SKILL.md) | 只读查询和持续监控事件中台 | 本地导入 |
| [orca-cli](skills/automation/orca-cli/SKILL.md) | 管理 Orca 工作区、终端、仓库与内置浏览器 | 本地导入 |
| [orca-computer-use](skills/automation/orca-computer-use/SKILL.md) | 通过 Orca 后台操作原生应用和浏览器窗口 | 本地导入 |
| [orchestration](skills/automation/orchestration/SKILL.md) | 调度 Orca worker Agent 并收集结果 | 本地导入 |

## 逆向分析（1）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [reverse-engineer-anything](skills/reverse-engineering/reverse-engineer-anything/SKILL.md) | 使用 REA 分析应用、二进制和运行时证据 | 本地导入 |

## 知识与资料（1）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [inflow-context](skills/knowledge/inflow-context/SKILL.md) | 只读检索 Inflow 笔记、截图文字和文件上下文 | 本地导入 |

## 投资与财务（2）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [investment-advisor](skills/finance/investment-advisor/SKILL.md) | 管理投资组合、财务台账和资产配置复盘 | 本地导入 |
| [portfolio-price-refresh](skills/finance/portfolio-price-refresh/SKILL.md) | 更新持仓正式净值或收盘价，核对组合估值 | 本地导入 |

## 健康管理（2）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [family-doctor](skills/health/family-doctor/SKILL.md) | 整理健康资料、检查报告和就医准备 | 本地导入 |
| [zhiheng](skills/health/zhiheng/SKILL.md) | 通过知衡 MCP 查询和记录健康事项 | 本地导入 |

## 内容与视频（9）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [content-planner](skills/content/content-planner/SKILL.md) | 规划栏目、选题、文稿与视频脚本 | 本地导入 |
| [deadpan-manual](skills/content/deadpan-manual/SKILL.md) | 创作中文人类观察、生活讽刺文章与文字卡片 | 本地导入 |
| [pathology-animation](skills/content/pathology-animation/SKILL.md) | 端到端直出疾病/病理机制二维剖面科普动画、统一系列封面与三平台发布包 | 本地新建 |
| [social-media-agent](skills/content/social-media-agent/SKILL.md) | 处理平台适配、发布准备、排期与运营反馈 | 本地导入 |
| [video-editor](skills/content/video-editor/SKILL.md) | 整理素材、剪辑、字幕音频与成片工程交付 | 本地导入 |
| [video-preprod-align](skills/content/video-preprod-align/SKILL.md) | 开工前与用户分轮对齐视频的材质世界、视觉隐喻、声音素材与逐镜多维规格书 | 本地新建 |
| [video-shotcraft](skills/content/video-shotcraft/SKILL.md) | 用真实页面、镜头配方与 Remotion 制作产品视频 | 本地导入 |
| [video-talkcraft](skills/content/video-talkcraft/SKILL.md) | 将中文口播稿与成品配音制作为 Remotion 视频 | 本地导入 |
| [video-visual-craft](skills/content/video-visual-craft/SKILL.md) | 14 维视频画面导演标准、参考片深拆、PBR 去 UI 化电影质感管线与 6 问评审 | 本地新建 |

## 产品与项目（4）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [product-manager](skills/product/product-manager/SKILL.md) | 定义产品问题、需求范围、优先级和验收标准 | 本地导入 |
| [team-wayfinder](skills/product/team-wayfinder/SKILL.md) | 建立跨角色决策地图，解决复杂任务的关键未知 | 本地导入 |
| [ui-ux-designer](skills/product/ui-ux-designer/SKILL.md) | 设计用户流程、信息架构、交互状态与界面 | 本地导入 |
| [work-assistant](skills/product/work-assistant/SKILL.md) | 维护工作项目上下文、进展、阻塞与交接 | 本地导入 |

## 生活事务（2）

| 技能 | 用途 | 归档方式 |
| --- | --- | --- |
| [buy-groceries](skills/life/buy-groceries/SKILL.md) | 使用指定 vivo 手机在朴朴完成授权范围内的采购 | 本地导入 |
| [life-butler](skills/life/life-butler/SKILL.md) | 安排生活事务、采购清单和已确认事项 | 本地导入 |

## 本地版本差异

4 个本地安装版本与当前 fork 不同。上游版本保留原位，本地差异作为补丁归档，没有重复注册同名技能。需要恢复某个本地版本时，在本仓库先检查，再应用对应补丁，例如：

```sh
git apply --check local-variants/domain-modeling.patch
git apply local-variants/domain-modeling.patch
```

补丁相对于导入时的上游提交生成，之后同步上游可能需要重新核对。来源、路径和文件摘要见 [catalog.json](catalog.json)。
