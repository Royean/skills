# 疾病病理机制科普动画制作与验收规格

本参考档为 `pathology-animation` 的单一事实规格源，聚合此前在 `13-lumbar-disc-herniation`、`10-v2`（肾结石）与 `11-v2`（痛风）实战中验证通过的审美、声画、封面与验收标准。

## 1. 视觉与解剖连续性规范（二维医学图谱剖面）

- **温和图谱画风**：暖白/象牙色骨骼、浅青色软骨、柔和生物组织与暖橙/金色病灶光晕；避免血腥写实特写，避免火柴人简笔剪影，不启用 Blender 3D。
- **连续实体与真实遮挡**：相连或变形结构（如输尿管管壁与结石、软骨与痛风石、纤维环与髓核、血管壁与斑块）必须共用连续几何曲线。近侧组织前唇压在深处结构之上，并投射随接触面积动态变化的接触暗影与湿润高光，彻底消除「贴纸漂浮感」。
- **高分辨率程序化纹理**：大面积解剖切面纹理分辨率不低于 `1920×960`（如骨小梁、肌束、黏膜褶皱），降低亮度反差以突出主病灶，纹理随对应表面刚性或连续形变移动，零漂移。
- **零抖动与连续运动**：
  - 静态背景与微距锁帧段将相机锚点锁定在静止解剖基准几何，解码抽测 `56×56` 局部块单拍最大位移 `max_shift_px == 0`。
  - 闭塞、停流或静态阅读段保留上游血流脉动、微颗粒漂移或极缓推拉，确保相邻解码重复帧为 `0` 对。
  - 脉搏、蠕动使用 C² 连续行进波；血细胞、液体颗粒位移对非负流速单调积分，全程零倒退顿挫。

## 2. 静音手机 6 问因果审片表（编码前必过）

遮住外围标题与底栏，在手机阅读尺寸下静音逐帧检查 `animation_review.jpg`，答不出的地方记录帧号并修图重审：

1. **正常基线**：正常时什么物质从哪里流向哪里？关键器官轮廓与流向是否一眼可认？
2. **局部变化**：哪一步先变了？局部病变与直接后果是否在同一镜头或紧邻镜头对得上？
3. **代偿与失衡**：身体为什么代偿、试图维持什么、何时跟不上？用具体对象与机制描述，不用空泛拟人词替代。
4. **跨器官衔接与治疗**：切到下一个器官或引入药物/器械前，是否交代因果联系与干预环节？是否展示干预前后变化与适用边界？
5. **术语首现**：专业缩写首次出现时，对应结构旁是否同时读到中文名与作用？
6. **可读性与无遮挡**：标注锚点与 45° 细折线是否随变化同步出现，且完全不遮挡病灶核心、器械运动与影像区域？

## 3. 画内标注与三平台几何安全区

三平台像素安全区以 `/Volumes/AgentData/health-visual-pilots/docs/platforms.json` 为准（核心摘要如下，执行时直接读取该 JSON）：

| 平台 | 画幅与帧率 | 舞台区（stage） | 底部留白上限 | 标注右界 | 封面安全区 |
| --- | --- | --- | --- | --- | --- |
| B 站 (`MainEpisode`) | `1920×1080` / 30 fps | `x:64, y:159, 1792×696` | `1080` | `1920` | 居中 `4:3`（`x:240..1680`） |
| 小红书 (`XhsEpisode`) | `1080×1440` / 30 fps | `x:0, y:188, 1080×904` | `1264`（下方纯底） | `1080` | `x:90..990` |
| 抖音 (`DouyinEpisode`) | `1080×1440` / 30 fps | `x:0, y:188, 1080×944` | `1310`（下方纯底） | `964`（避开右侧按钮） | `x:0..964` |

- **语义色**：正常生理 / 检查 / 治疗用薄荷青 `#a7dfcd`；病理 / 炎症 / 警讯用暖珊瑚 `#f8b499`；正文字用暖象牙白 `#f3ece0`；底色用深青蓝 `#0b1922`。
- **Chromium 实测字形与避头断言**：距安全区边缘 `>= 12 px`，同屏字框净距 `>= 8 px`，`0` 折线交叉，`0` 压锚点，`0` 遮挡核心病灶，`0` 行首禁则标点（`，。、；：！？）》】”’·`）。

## 4. 统一系列封面规范（由 `scripts/render_series_cover.py` 执行）

参考标杆：第 10 期 `remakes/10-v2/out/preview/kidney-stone-series-3x4.png` 与第 11 期 `remakes/11-v2/out/publish/xiaohongshu/cover_3x4.png`。

- **主图要求**：完整可识别的器官剖面或骨骼结构（如完整肾脏剖面含结石、完整足部骨骼含大脚趾关节针状结晶与微弱暖橙光晕），**严格无任何文字、引线、箭头或边框**，深青蓝暗底，温和医学图谱绘画质感。
- **3:4 竖版 (`1080×1440`) 精确版式**：
  - 纯背景 `RGB(11, 25, 34)`（`#0b1922`），文字统一左对齐 `x = 107`（右边距留白至 `x <= 978`）。
  - 顶眉（`y = 78`，`#a7dfcd`，`Hiragino Sans GB W6 33px`）：`<部位或病名>  /  机制图解`。
  - 主标题第 1 行（`y = 204`，`#f3ece0`，`Songti SC Bold 90px`）：直白病名或核心情境（如 `痛风发作时`）。
  - 主标题第 2 行（`y = 314`，`#f6b08f`，`Songti SC Bold`，默认 `90px`，超宽时自动缩放至 `<= 871px`）：直白机制问句（如 `大脚趾关节里发生了什么？`）。
  - 主图框（`x = 60, y = 397, 960×640`）：居中适配后对四边执行平滑余弦/线性透明度羽化，无缝融进 `#0b1922`。
  - 底部导语（`y = 1120`，`#f3ece0`，`Hiragino Sans GB W6 41px`，超宽自动缩放）：一句通俗导览（如 `跟着一束针状结晶，看关节里的变化`）。
- **16:9 横版 (`1920×1080`) 精确版式**：
  - 所有文字与核心解剖主图严格落在居中 `4:3` 安全区（`x: 240..1680`）内，保证 B 站信息流裁切不切字不切图。

## 5. 配乐曲库、混音与节拍对齐门槛

优先选用真实录音棚录音（共享目录 `/Volumes/AgentData/health-visual-pilots/_shared_bgm/`），避免 General MIDI 与机械鼓点循环：

| 情绪定位 | 曲目与作者 | 来源链接（CC BY 4.0） | 适用场景 |
| --- | --- | --- | --- |
| 肃穆叙事（标杆） | `Signal to Noise` · Scott Buckley | `https://www.scottbuckley.com.au/library/wp-content/uploads/2020/04/sb_signaltonoise.mp3` | 腰椎间盘、肾结石等严肃病程推进 |
| 舒缓钢琴 | `Dreams Become Real` · Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500027` | 痛风、慢性代谢与长期管理题材 |
| 暗流紧迫 | `Nightfall` (No Solo Strings) · Scott Buckley | `https://www.scottbuckley.com.au/library/wp-content/uploads/2019/05/sb_nightfall_nosolostrings.mp3` | 血管闭塞、血栓等急性危机推进 |
| 冷峻倒计时 | `Inexorable` · Kevin MacLeod | `https://incompetech.com/music/royalty-free/mp3-royaltyfree/Inexorable.mp3` | 急诊黄金时间窗与抢救节奏 |

- **分段响度曲线**：潜伏/正常约 `-22 ~ -23 LUFS` -> 危机/发作/介入约 `-18.5 ~ -17.9 LUFS` -> 缓解收束约 `-22 ~ -23 LUFS`。
- **全片硬门槛**：综合响度 **`-20.5 ~ -19.0 LUFS`**、`LRA 5–8 LU`、真峰值 **`<= -2.0 dBTP`**；40 Hz 高通 + 柔和限幅；无单音高持续嗡声。
- **节拍对齐**：参照 `remakes/minerals-v2/orchestral.py`，在预定动作点前后 `158 ms` 内用高斯加权寻找最终 AAC 谱通量局部峰值，成片复测最大误差 **`< 16.7 ms`（<= 0.5 帧）**。
- **署名边界**：CC BY 4.0 曲名、作者、来源与改编说明必须写入 MP4/M4A `comment` 元数据、`SOURCES.md` 与 `beat_sync_qc.md`；小红书/抖音公开发布文案保持简洁，不放原始外链与 `BGM:` 行（用户另有要求除外）。

## 6. 物理分目录与独立验收清单

交付目录必须经 `scripts/package_publish.py` 严格分为两区，`out/` 根目录不留散落文件：

```text
out/
├── publish/
│   ├── xiaohongshu/   # full_episode_3x4.mp4 + cover_3x4.png + post_copy.md
│   ├── douyin/        # full_episode_3x4.mp4 + cover_3x4.png + post_copy.md
│   └── bilibili/      # full_episode.mp4 + cover_16x9.png + post_copy.md (含空降时间轴)
└── preview/
    ├── animation_review.jpg / *_stages.png / *_detail.png
    ├── beat_sync_qc.md / audio_hits.json / verification.json / motion_review.json
    └── xiaohongshu_complete.zip / xiaohongshu_covers_copy.zip
```

**交付前 4 项必过检查**：
1. 实图逐张目检三平台封面、审片拼图与关键微距详图。
2. 校验三版成片 `ffprobe` 参数、`bt709` 色彩、内嵌章节及 `audio_packet_sha256` 三版完全一致。
3. 核验 `duplicates == 0`、`max_shift_px == 0`、`max_abs_ms < 16.7` 与响度达标。
4. 校验所有 ZIP 包内容与 `out/publish/` 最新封面和文案完全一致，且工作目录内无 `.render-tmp*` 或中间 `.wav` 残留。
