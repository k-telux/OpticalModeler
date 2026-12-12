[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) &nbsp; · &nbsp; [v2.1.0](CHANGELOG.md)

<p>
<img src="assets/readme/wordmark.svg" width="100%" align="top" alt="OpticalModeler">
<img src="assets/readme/formal-optics-detail.jpg" width="100%" align="top" alt="由已保存的 Blender 模型通过相机渲染得到的中继镜组、镜架与光束。">
</p>

**把光路图和实验室照片变成可编辑的 Blender 光学平台。** OpticalModeler 帮助编程智能体沿光束检查实际孔径，顺着镜架追溯到桌面固定孔，并把仍需现场测量的参数单独列出。

[中文操作指南](i18n/zh-CN/SKILL.md) · [二维输入](examples/g1g2/input/fig_s17_componentlibrary_g1g2.png) · [三维结果](examples/g1g2/output/v18_nature_hero_graphite_final_4k_preview.jpg) · [标注俯视图](examples/g1g2/output/v18_nature_complete_top_annotated_final_4k_preview.jpg) · [六组中文案例](examples/v2.0/WALKTHROUGHS.zh-CN.md)

<sub>封面取自另一份已保存的正式模型，保留原有装配和光束几何。[图片来源](assets/readme/MANIFEST.json) · PARTIAL_SCOPED</sub>

## 从一次实验任务开始

准备一个能运行 Blender、能编辑文件的智能体，以及你的光路图、已有场景或获准使用的 CAD。Skill 提供建模和审核步骤，并附带一个 Python 脚本记录每项检查。使用兼容的安装器时运行以下命令。

```sh
npx skills add k-telux/OpticalModeler
```

也可以把[完整技能目录](skills/thorlabs-blender-optical-path)复制到智能体的技能文件夹。保留 `SKILL.md` 旁的 `references/` 和 `scripts/`。附上光路草图和镜架照片后，可以直接这样提问。

> 使用 `$thorlabs-blender-optical-path` 重建附件里的泵浦探测光路。光谱仪保持原位。分别追踪泵浦光和探测光到样品，再沿返回光追到探测器。标明估算的高度，交付可编辑的 .blend、俯视图、斜视图和一份我回实验室要测的参数清单。

**你应该拿到什么** · 模型和视图对应同一版装置。简短说明列出确认过的器件、候选替代件和未验证的接口。未知焦距会留在现场测量清单里。

## 按任务选择工作方式

| 目标 | 提供什么 | 重点检查 |
|---|---|---|
| [设计新实验](skills/thorlabs-blender-optical-path/references/fresh-design-and-rendering.md) | 光源、样品相互作用和探测端口 | 从空场景建立独立光路，覆盖所有分支 |
| [按照片重建](skills/thorlabs-blender-optical-path/references/photo-reconstruction-and-revisions.md) | 多角度照片、标注和指定基线 | 区分已装、推断和拟装器件 |
| [局部移动光路](examples/v2.0/WALKTHROUGHS.zh-CN.md) | 固定端点、允许的移动方向和标注图 | 组内间距、支撑、占地以及邻近硬件 |
| [只读审核模型](skills/thorlabs-blender-optical-path/references/evidence-contract.md) | 确切文件、工作状态和验收条件 | 每条结论能回到保存后的实测表面和首个交点 |
| [改善出图](skills/thorlabs-blender-optical-path/references/presentation-and-delivery.md) | 确认过的场景、视角和分辨率 | 在独立副本调光，保护原有光路和装配 |

## 光束方向对了，为什么还会打偏？

以一块厚 2 mm、入射角为 45° 的平板为例。如果把玻璃中面当成前表面反射膜，转过 90° 的反射光仍沿正确方向传播，却会横向偏移约 **1.41 mm**。重新打开保存的模型，检查实际膜面交点和下一处孔径，就能发现这个误差。

[查看推导、双出口快门和盲孔检查](skills/thorlabs-blender-optical-path/references/interface-checks.md) · [光机装配判据](skills/thorlabs-blender-optical-path/references/physical-gates.md)

```sh
python skills/thorlabs-blender-optical-path/scripts/reflection_check.py --demo
```

在仓库根目录用 Python 3.10+ 试算。示例接收孔半径为 1 mm，取中面反射时光轴会落在孔外约 **0.41 mm**。也可以[按这个格式输入自己的坐标](skills/thorlabs-blender-optical-path/references/interface-checks.md#try-one-reflection)。途中遮挡和有限光斑截断需要另查。

## 不装 Blender 也能试跑

在仓库根目录用 Python 3.10 或更高版本运行下面的只读示例。只需标准库，无须下载厂家模型。

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py validate --run-dir examples/end-to-end-workflow/n04-v1.0.1-replay
```

| 返回字段 | 实际含义 |
|---|---|
| `PASS_LEDGER_INTEGRITY` | 记录、文件哈希和已声明的检查项相互一致。 |
| `current_stage = representative_smoke` | 下一步需要用代表性装配验证真实接口。 |
| `aggregate_status = UNVERIFIED` · `final_or_release = false` | 公开证据到此为止，尚不足以判断整机是否合格。 |

创建自己的任务时，请选一个**尚不存在的私有目录**。下方命令只生成一份可编辑的检查计划和一个空目录。核对各阶段要查的文件和数值条件后再初始化。

```sh
python skills/thorlabs-blender-optical-path/scripts/workflow_ledger.py scaffold --run-dir ../bench-review --writer-id builder
```

[初始化、记录与撤销旧结论](skills/thorlabs-blender-optical-path/references/end-to-end-workflow.md) · [审核失败后的处理案例](examples/v2.0/WALKTHROUGHS.zh-CN.md)

<details>
<summary><strong>如何理解审阅结果</strong></summary>

`PASS` 表示声明范围内的适用检查均有当前证据。`PARTIAL_SCOPED` 仅覆盖列出的部分。`UNVERIFIED` 表示证据不足。`BLOCKED` 表示已知要求未满足。`READY_FOR_USER_REVIEW` 表示可以交给用户查看。实装型号、连接强度、光学性能和安全性仍需各自的证据。

[公开重建案例](examples/g1g2/README.md)保留压缩预览和历史判定。[多次运行记录](examples/end-to-end-workflow/qualification-v1.1.0/README.md)保留碰撞失败的结果。[干涉仪预览](examples/fresh-design/mzi-preview/README.md)解释为什么整图清晰度无法证明每条光路都连续。[早期独立测试](examples/forward-tests/README.md)按各自范围解读。

</details>

<details>
<summary><strong>验证和贡献</strong></summary>

在仓库根目录运行 `python scripts/validate_repository.py`，检查三种语言的入口、链接、示例哈希、历史判定和软件测试。用[项目模板](rules/OPTICAL_PATH_PROJECT_MEMORY_TEMPLATE.md)记录任务边界。请把实验室照片、设备身份对应表、厂家 CAD 和私有场景留在公开目录之外。中文案例经过匿名化和教学改写。

[英文技术基准](skills/thorlabs-blender-optical-path/SKILL.md) · [贡献指南](CONTRIBUTING.md) · [隐私](skills/thorlabs-blender-optical-path/references/publication-privacy.md) · [安全](SECURITY.md) · [日本語](i18n/ja/SKILL.md)

</details>

---

由 [telux](https://github.com/k-telux) 维护 · [MIT 许可](LICENSE) · [第三方声明](THIRD_PARTY_NOTICES.md)
