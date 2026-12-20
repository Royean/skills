---
name: pathology-animation
description: >-
  端到端直出疾病/病理机制二维剖面科普动画，并同步交付小红书、抖音、B 站三平台成片、统一系列医学图谱封面与发布包。当用户要求直出或新制某疾病/症状的病理机制动画、将现有科普视频精修升级去 PPT 感、生成系列统一医学图谱封面，或完成多平台验收打包与发布归档时使用。
---

# pathology-animation：疾病病理机制科普动画直出管线

把「选题策划、医学核查、配乐踩点、二维连续剖面动画、统一系列封面、三平台量化验收与发布打包」收束为一条可复现的端到端工作流。

## 固定前提与工作区

- **主工程区**：`/Volumes/AgentData/health-visual-pilots/`（共享配乐 `_shared_bgm/`、三平台安全区 `docs/platforms.json`、素材预检 `scripts/preflight_assets.py`、分目录打包 `scripts/package_publish.py`、参考工程 `remakes/minerals-v2/` 与 `13-lumbar-disc-herniation/`）。
- **锁定视觉与渲染路线**：采用**二维医学图谱剖面 Canvas + Headless Chromium CDP 管道直出 FFmpeg**（参照 `remakes/minerals-v2/render.cjs`），呈现温和、清晰、无血腥感的医学插画质感；不走 Blender 3D，不依赖 Remotion `openBrowser`。
- **完整规格参考**：配色、字体、封面参数、音频曲库、6 问审片表与量化验收门槛见 [references/production-spec.md](references/production-spec.md)。

## Step 1：医学核查与单条顺叙分镜

1. 明确疾病/病理主题、期号目录与目标平台（默认同步产出小红书 3:4、抖音 3:4、B 站 16:9）。
2. 按单一解剖主实体顺叙组织完整故事线：**正常生理 -> 致病触发 -> 局部病理演变 -> 急性发作或并发症 -> 症状与检查线索 -> 现代临床救治 -> 长期管理与就医红旗**；正片前不拼接重复短片头。
3. 核对权威医学资料（中华医学会指南、UpToDate、WHO 或教科书共识），将引用来源写入 `SOURCES.md`，明确标注「机制示意，不替代诊断或个体化治疗」。
4. 编写状态与时序定义（如 `narrative.ts`）：每个阶段同屏交代「可能的感受」（早期明确可无症状）与「检查线索」（对应检验/影像及局限性），首次出现的专业缩写必须绑定对应结构旁的中文名称与作用。

**完成判据**：`narrative.ts` 与 `SOURCES.md` 已落盘；相邻阶段因果闭环清晰，无跳跃式转场，全部首次出现术语均已登记中文释义。

## Step 2：录音棚配乐混音与谱通量节拍网格

1. 先查看/试听近期已发布或精修剧集，确保不与上一期复用同一曲目或仅变速复用。
2. 从 `_shared_bgm/` 或 [references/production-spec.md](references/production-spec.md) 登记的真实录音棚 CC-BY 4.0 曲库选曲（钢琴、大提琴、自然渐强弦乐或克制脉冲；不添加重复电子鼓组、节拍器或高频冲水白噪）。
3. 参照 `remakes/minerals-v2/orchestral.py` 按剧情段落剪辑与短交叉淡化（正常轻盈 -> 病变/急性期收紧 -> 治疗缓解后安静收束），执行 40 Hz 高通与柔和限幅，编码为 `48 kHz` 立体声 AAC，把曲名、作者、来源 URL 与 CC BY 4.0 写入音轨 `comment` 元数据。
4. 对最终 AAC 执行谱通量局部峰值扫描（`±158 ms` 窗口）与低频包络提取，输出 `score.json`，将章节切换、字幕出现与核心动作锁定到真实乐句起音。
5. 若曲风尚未确定，先用 `ffmpeg -c:v copy` 输出 15 秒高潮段无损试听给用户确认；用户明确要求直出时自检通过即可继续。

**完成判据**：`ebur128` 实测综合响度 `-20.5 ~ -19.0 LUFS`、`LRA 5–8 LU`、`TP <= -2.0 dBTP`，无单音高持续嗡声，`score.json` 已锁定全部动作帧号。

## Step 3：二维连续剖面动画与静音手机审片

1. 渲染前先运行 `python3 /Volumes/AgentData/health-visual-pilots/scripts/preflight_assets.py <episode_dir>` 校验全部位图可读无损坏。
2. 按 [references/production-spec.md](references/production-spec.md) 在 `draw.ts` 中实现连续二维剖面动画：
   - 管壁、软骨、纤维环与周边组织绑定同一条变形曲线，近侧组织前唇真实遮挡深处结构，接触暗影、湿润反光与纹理随表面一起运动，消除贴纸悬浮感。
   - 静态背景与微距锁定段严锚定基准坐标（实测位移 `0 px`）；闭塞或静态说明段保持上游脉动、微流或平滑推拉（相邻重复帧 `0` 对）；脉搏与粒子位移对非负流速单调积分。
   - 画内短标采用锚点圆环 + 45° 细折线 + 水平托线 + 深描边大众中文短标（正常/检查/治疗 `#a7dfcd`，病理/警讯 `#f8b499`）；三平台安全区读取 `docs/platforms.json`（抖音额外避开右侧按钮区 `labelRight: 964`）。
3. 运行 Chromium 实测字框与中文避头断言（距边 `>= 12 px`、字框净距 `>= 8 px`、0 折线交叉、0 遮挡病灶核心、0 行首禁则标点）。
4. **静音审片闸门（全量编码前必做）**：运行 `review` 模式生成去掉外围标题与底栏的状态拼图（`animation_review.jpg`），用图像读取工具按手机尺寸逐张目检 [references/production-spec.md](references/production-spec.md) 中的「6 问因果审片表」，重点核对受压、卡住、破裂、松开等转折帧；发现硬边、穿帮、语义断层或遮挡即刻修复重审。

**完成判据**：`preflight_assets.py` 通过，全部状态字框/避头断言 `0` 报错，静音审片拼图通过 6 问目检无穿帮。

## Step 4：统一系列医学图谱封面直出

1. **定直白标题**：病名前置放第一行，第二行用观众一眼看懂的机制问题（如 `肾结石 / 怎么产生的？`、`痛风发作时 / 大脚趾关节里发生了什么？`）。
2. **生成主图**：调用 `image-generator`（如通过子代理执行，必须启动全新上下文窗口）生成温和、无血腥感的**完整可识别器官或骨骼医学图谱主图**（一眼认出解剖部位 + 局部暖橙/金色病灶高亮；严格零文字、零箭头、零引线、零边框，深青蓝暗底 `#0b1922`）。
3. **脚本合成**：调用本技能内置脚本 [scripts/render_series_cover.py](scripts/render_series_cover.py) 一次性合成 `3:4`（`1080×1440`，小红书与抖音）与 `16:9`（`1920×1080`，主视觉与标题落于居中 `1440×1080` 4:3 安全区，B 站）封面：
   ```bash
   python3 /Users/jiewei/Desktop/HomeRepo/repos/Royean/skills/skills/content/pathology-animation/scripts/render_series_cover.py \
     --art <主图路径> \
     --eyebrow "<部位或病名>  /  机制图解" \
     --line1 "<第一行主标题>" \
     --line2 "<第二行机制问题>" \
     --subtitle "<底部一句导语>" \
     --out-3x4 <小红书封面路径> \
     --out-16x9 <B站封面路径>
   ```
4. **实图目检**：立即用图像读取工具打开合成后的封面，确认解剖主体居中无裁切、四边无缝融入 `#0b1922`、手机缩略图下标题清晰，与既有系列封面（`10-v2` 肾结石、`11-v2` 痛风）一致。

**完成判据**：`cover_3x4.png` 与 `cover_16x9.png` 均落盘并通过实图目检，无标注引线、无硬边接缝、无裁切。

## Step 5：三平台编码、硬验收与分目录打包

1. 通过 Headless Chromium CDP 管道直出三版 H.264 BT.709 视频（`30 fps`、`yuv420p`），三平台**复用完全相同的 AAC 音轨**并内嵌中文章节；覆盖旧文件时先写临时文件校验后再原子替换。
2. 执行确定性量化验收（参照 `remakes/minerals-v2/verify_edition.py`）：
   - `ffprobe` 校验分辨率、帧率、色彩标签、章节，以及三版 `audio_packet_sha256` 100% 一致；
   - 解码抽测静态解剖区 `max_shift_px == 0`、相邻重复帧 `0` 对、动作与乐句峰值最大误差 `< 16.7 ms`（半帧）。
3. 运行 `python3 /Volumes/AgentData/health-visual-pilots/scripts/package_publish.py <episode_dir>`（或等价打包脚本）物理隔离 `out/publish/{xiaohongshu,douyin,bilibili}/` 与 `out/preview/`，并同步更新 `out/preview/` 下的压缩包（确保最新封面与文案写入 ZIP，无陈旧版本残留）。
4. 编写三平台专属 `post_copy.md`：公开发布文案保持干净可直接复制（标题 + 机制正文 + 就医红旗 + 5 个精准 Tag），CC-BY 4.0 曲目署名保留在 MP4 `comment`、`SOURCES.md` 与 `beat_sync_qc.md`，不混入公开平台正文（除非用户明确要求）。
5. 清理 `.render-tmp*` 与中间 `.wav`，确认 `out/` 根目录仅含 `publish/` 与 `preview/`。
6. 回复用户时直接内嵌新版封面图，给出可复制的标题、Tag、正文，并附成片、封面、文案与 ZIP 的绝对路径链接。未获明确指令前只交付本地包或存草稿，不代点正式发布。

**完成判据**：三版成片、封面、文案与 ZIP 全部通过量化实测与实图目检，零临时文件残留。

## Step 6：发布后归档（用户确认已发布时执行）

用户明确告知某平台已正式发布后，配合 `social-publishing` 按标准结构归档至 `/Volumes/AgentData/archives/已发布视频/<YYYY-MM-DD>_<期号>_<短名>/`，写入 `ARCHIVE_RECORD.md` 与 `SHA256SUMS`，并同步更新 `Royean/personal-media-docs/README.md` 与制作排期表（仅更新已确认发布的对应平台）。

**完成判据**：归档目录文件清单与 `SHA256SUMS` 校验 100% 匹配，台账记录准确无误。
