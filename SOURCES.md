# 来源与许可

## 导入范围

- `~/.codex/skills/`：34 个独立技能，其中 27 个 Matt Pocock 技能已存在于 fork 中，7 个为本次新增。
- `~/.agents/skills/`：4 个独立安装的 Orca / REA 技能。
- `~/.codex/team-roles/agents/roles/`：9 个角色技能。原目录通过 `team-roles` 软链接被技能系统发现，仓库保存真实文件。
- 角色引用的 `agents/specialties/buy-groceries/` 和 `agents/shared/skills/wayfinder/`：2 个配套技能，后者归档为 `team-wayfinder`。

具体来源与目标映射见 [catalog.json](catalog.json)。该清单仅记录技能来源，不包含私人上下文仓库的数据。插件管理的技能、Codex `.system` 内置技能、依赖目录、缓存、环境凭据和渲染产物不属于此次归档。

## 第三方来源

| 内容 | 来源 | 许可或声明 |
| --- | --- | --- |
| Matt Pocock 技能、文档与原仓库工具 | [mattpocock/skills](https://github.com/mattpocock/skills) | 根目录 [MIT LICENSE](LICENSE)；保留上游文件及版权声明 |
| 产品视频制作 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | [Apache 2.0](skills/content/video-shotcraft/LICENSE)；音频另见 [ATTRIBUTION](skills/content/video-shotcraft/assets/audio/ATTRIBUTION.md) |
| 口播视频制作 | [Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | [PolyForm Noncommercial](skills/content/video-talkcraft/LICENSE) 与 [THIRD_PARTY_NOTICES](skills/content/video-talkcraft/THIRD_PARTY_NOTICES.md) |
| Orca、REA 及个人维护技能 | 清单记录的本地安装目录 | 保留源文件及其中的来源声明；未附独立许可的第三方内容不推定改为 MIT |

各视频技能的模板、音频、示例与运行时代码随技能保留，依赖包通过其原有 lockfile 管理。视频工具和媒体的许可按其自身声明适用。

## 归档调整

- 修复角色技能和说明文件中因分类移动而改变的相对引用，将旧角色路径和本库已收录技能的文字路径改为有效链接。
- 将团队共享方法的 frontmatter 名称改为 `team-wayfinder`，保留其内容与 Matt 版的独立性。
- 为视频剪辑师补充同仓库视频技能的相对链接，原安装路径说明仍然保留。
- 去除 video-shotcraft 三语 README 中 Star History 图片 URL 的 `sealed_token` 参数。
- Matt 的本地版本与 fork 有 4 处文件差异，以 `local-variants/*.patch` 保存；未覆盖 fork 中的上游文件。

完整的调整文件列表见 `catalog.json` 的 `adjustments`。新导入技能的 SHA-256 摘要覆盖按相对路径排序的所有文件：依次串联 UTF-8 路径、NUL 字节和文件内容的 SHA-256 二进制摘要，再计算总摘要。根清单和分类索引位于技能目录之外，不计入摘要。
