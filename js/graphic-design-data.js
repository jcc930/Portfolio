/**
 * 平面设计 Use Case 详情数据源。详情页通过 ?slug= 选择条目。
 * 也可在 URL 中用 title / subtitle 等覆盖（与 design-direction-detail 一致，便于临时预览）。
 */
window.GRAPHIC_DESIGN_USECASES = [
  {
    slug: "brand-campaign-kv",
    description:
      "平面设计 Use Case：主视觉规范、上下文、交付与后续提示。",
    eyebrow: "Use case / 平面设计",
    title: "为品牌活动输出整套主视觉规范",
    subtitle:
      "参考 Claude Use Cases 页面的信息结构，把平面设计拆成「任务、上下文、交付结果、后续提示与排错建议」五步，便于评审、迭代和团队复用。",
    referenceUrl:
      "https://claude.com/resources/use-cases/kick-off-long-running-computer-tasks-from-the-claude-mobile-app",
    referenceText: "对照参考页面（Claude）",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "Graphic Design" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "提示词沉淀、多端尺寸" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "写清活动目标、受众、渠道与时间节点。任务描述越具体，主视觉方向越稳定，返工越少。",
      prompt:
        "「请为 2026 夏季品牌活动制作一套主视觉方案，包含 KV 海报、社媒封面和活动长图。风格需体现『专业、清爽、可信』，三天内交付可评审首稿与各渠道尺寸版本。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "将必备信息与加分信息分开：先满足必选项，再补充可选项，首版命中率会明显提高。",
      required: ["品牌色、字体、Logo 使用规范", "各渠道尺寸清单（海报、公众号、社媒等）", "核心卖点与必须出现的文案信息"],
      optional: ["历史优质案例与竞品参考", "禁用元素（色彩、图形、语气）", "投放数据反馈（点击、停留、转化）"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "交付物应同时服务设计与投放：含尺寸包、层级说明和可复用规范，团队可直接进入评审与上线。",
      resultLabel: "From Claude",
      resultIntro: "已完成主视觉输出，并同步多端版本与说明文档。",
      bullets: [
        "主视觉 KV：1 套（含深浅背景备选）",
        "社媒封面：多尺寸版本（公众号 / 小红书 / 抖音 / 视频封面）",
        "活动长图：1 版（含文案层级与阅读路径标注）",
        "复用规范：颜色、字号、间距、按钮样式一页清单"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "用后续提示把一次性交付变成可迭代流程：季节换新、数据驱动的 A/B、模板沉淀都能在同一框架下推进。",
      cards: [
        {
          title: "季节版扩展",
          text: "在保留版式语法的前提下，替换色彩与图形，快速延展下一季主题。",
          prompt: "「在当前方案上输出秋季主题版本，网格与层级不变，只更新主色与装饰元素。」"
        },
        {
          title: "数据驱动的 A/B",
          text: "根据点击率与停留，强化首屏主信息与视觉焦点。",
          prompt: "「根据上周投放数据，做 3 个更突出主卖点的 A/B 首屏变体。」"
        },
        {
          title: "模板包沉淀",
          text: "把本次成果固化为团队模板，缩短后续活动启动时间。",
          prompt: "「整理为可复用模板包：标题区、图文模块、按钮与视觉规范说明。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "先定系统，再做风格",
          text: "先锁定网格、间距与信息层级，再深入色彩与装饰，可显著减少整体推翻重来。"
        },
        {
          title: "初稿就要考虑裁切安全区",
          text: "横竖版与平台裁切规则在第一轮就验证，避免后期整版重排。"
        },
        {
          title: "把规范写成一页纸",
          text: "色板、字阶、间距与组件样式集中一页，评审与外包对齐成本最低。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "按这五步执行：定义任务 → 补全上下文 → 对齐交付物 → 用 follow-up 迭代 → 对照技巧排错。"
    }
  },
  {
    slug: "poster-multi-channel",
    description: "同一核心素材在多渠道下的版式改写与信息一致性。",
    eyebrow: "Use case / 平面设计",
    title: "按不同渠道改写同一海报视觉信息",
    subtitle:
      "基于同一套主信息与视觉资产，按灯箱、社媒竖版、官网横版等裁切与阅读距离调整层级，避免「缩一放」导致的信息密度失衡。",
    referenceUrl: "",
    referenceText: "",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "传播物料" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "一源多用、裁切安全区" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "列出要落地的渠道清单、观看距离与最短阅读时间，并标明各渠道首屏必须出现的核心信息。",
      prompt:
        "「已有主 KV 横版一稿，请在一周内输出：地铁灯箱横版、小红书竖版 3:4、官网首屏 16:9 与朋友圈 1:1，主文案一致，层级按渠道重写。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "渠道差异本质是信息优先级与字号系统差异，而不是简单改比例。",
      required: ["主 KV 源文件与字体授权范围", "各渠道最小字号与对比度要求", "法务免责与 Logo 组合规范"],
      optional: ["各点位实拍尺寸或 mock 照片", "上刊截稿与印刷/数字色域说明", "历史投放中表现较好的版式参考"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "每个渠道一版可上刊文件，并附「从主 KV 到该版」的层级对照说明，方便外包或二包修改。",
      resultLabel: "交付清单",
      resultIntro: "已按渠道完成改写，并通过可读性与安全区抽检。",
      bullets: [
        "主信息在每一版的首屏 3 秒内可读",
        "裁切线与出血标注完整，附各版关键元素距边最小值",
        "同一口号在各版位置可不同，但语义与语气一致",
        "导出命名规范：渠道_尺寸_版本号"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "在不动主素材的前提下，继续扩展节日皮肤或限时角标。",
      cards: [
        {
          title: "限时角标",
          text: "在社媒版上叠加倒计时或权益条，不破坏主视觉权重。",
          prompt: "「为小红书竖版增加顶部限时条，主标题区下移 8%，保持 CTA 拇指热区。」"
        },
        {
          title: "夜景灯箱",
          text: "提高暗底对比与远距可读，避免细线与小字。",
          prompt: "「基于横版主 KV 输出夜景灯箱版：背景压暗一档，主色饱和度+6%，副文案字重升一级。」"
        },
        {
          title: "多语言一版",
          text: "英文标题更长时的换行与对齐策略。",
          prompt: "「官网横版同时容纳中英标题，英文两行时与中文左对齐，保留 12px 行距。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "先做信息骨架表",
          text: "用表格列出每渠道：首屏元素、字号区间、CTA 位置，再开画布，减少来回改尺寸。"
        },
        {
          title: "禁止纯缩放主标题",
          text: "竖版往往需要重写断行与装饰占比，否则会出现「字巨大但信息空」的假象。"
        },
        {
          title: "统一检查导出预设",
          text: "印刷与屏幕黑、锐化与嵌入字体分开预设，避免同一文件多用途翻车。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "先锁主信息与层级语法，再按渠道改构图与字阶，最后用清单验收导出与命名。"
    }
  },
  {
    slug: "infographic-long",
    description: "长图信息层级、图标语义与移动端阅读节奏。",
    eyebrow: "Use case / 平面设计",
    title: "将复杂信息做成可读性更高的长图",
    subtitle:
      "把政策、教程或产品说明拆成可扫读模块：标题语法一致、图标语义单一、留白形成呼吸节，让移动端用户也能快速抓住重点。",
    referenceUrl: "",
    referenceText: "",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "信息图" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "层级模板、模块化栅格" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "说明受众背景知识、阅读场景（地铁滑动 / 收藏后精读）以及必须保留的法律或数字表述。",
      prompt:
        "「将 12 条产品条款与 6 个流程步骤整理为一屏一主题的竖版长图，单屏阅读不超过 15 秒，三天内出可评审线框 + 一屏高保真样张。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "长图易死在「全是大段字」或「图标装饰过多」，上下文里要把「必须逐字保留」与「可改写为图表」分开。",
      required: ["全文定稿或可改范围", "品牌色与插图风格边界", "最长边尺寸与文件体积上限"],
      optional: ["无障碍对比度目标", "是否需要打印版式", "多语言段落长度差异"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "交付物包含分屏标注的源文件、图标清单与导出切片，方便运营替换文案。",
      resultLabel: "交付清单",
      resultIntro: "长图已通过「扫读测试」：随机抽 5 人能在 90 秒内复述三个核心结论。",
      bullets: [
        "每屏有单一主结论，副信息降级为要点列表或脚注",
        "图标与文案一一对应，无重复隐喻",
        "关键数字用tabular数字或等宽处理，避免跳动",
        "附「文案替换区」图层说明与最大字符数"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "在长图框架稳定后，可拆成短社媒切片或互动 H5 分步。",
      cards: [
        {
          title: "切片社媒",
          text: "从长图中截取 6 张 4:5 卡片，每张只讲一个子话题。",
          prompt: "「在不改主色的前提下，为每段生成独立封面句，禁止重复同一标题文案。」"
        },
        {
          title: "深色模式版",
          text: "夜间阅读场景下的背景与线条权重。",
          prompt: "「输出深色背景版本：正文灰阶上调 8%，分割线改虚线或减细。」"
        },
        {
          title: "打印折页映射",
          text: "长图逻辑映射到 A4 折页页码与折线。",
          prompt: "「把当前 8 屏长图重组为四折页，标出每折外侧与内侧内容。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "先画故事线再填视觉",
          text: "用一句话概括每屏的「用户此刻问题 → 答案」，再决定用列表还是图示。"
        },
        {
          title: "控制图标风格数量",
          text: "线性、面性、插画混用超过两种就会显乱，统一为一种再加小色块编码即可。"
        },
        {
          title: "长图也要有关闭点",
          text: "在底部给明确 CTA 或「阅读完毕」标记，避免用户无限滑却找不到行动。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "先定分屏故事线与替换规则，再做视觉；上线前用真实文案跑一遍长度极限。"
    }
  },
  {
    slug: "social-cover-series",
    description: "栏目化社媒封面的模板化与风格统一。",
    eyebrow: "Use case / 平面设计",
    title: "快速产出社媒系列封面并保持风格统一",
    subtitle:
      "围绕栏目定位沉淀可复用封面模板：统一标题区、装饰语法与裁切安全区，批量出稿时仍能保持系列感与品牌识别。",
    referenceUrl: "",
    referenceText: "",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "社媒视觉" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "模板库、组件化标题区" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "说明栏目频率、标题字数上限、是否固定主持人或产品角标，以及各平台封面尺寸差异。",
      prompt:
        "「为周更栏目做 1 套母版 + 3 个子系列变体，标题最长 14 字，需兼容抖音与视频号封面安全区，先交付 Figma 组件与命名规范。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "系列感来自「有限变量」：主色、装饰元素库与标题栅格固定，只替换摄影或插画局部。",
      required: ["栏目一句话定位与禁忌词", "现有片头/片尾色与字体", "平台列表与各自安全区示意"],
      optional: ["历史封面点击率对比", "是否需深色/浅色双主题", "联名或赞助角标规则"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "交付 Figma 组件、导出预设与三期_dummy 封面，验证替换成本。",
      resultLabel: "交付清单",
      resultIntro: "运营可在 15 分钟内从母版产出一期新封面。",
      bullets: [
        "标题区与装饰层分离，文案为可绑定变量",
        "附「三期样例」展示最长标题与最短标题版式",
        "导出含 1x/2x 与 sRGB 说明",
        "附命名：日期_栏目_主题关键词"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "在母版稳定后扩展节日皮肤或数据看板式封面。",
      cards: [
        {
          title: "节日皮肤",
          text: "仅替换装饰层与背景渐变，不动标题栅格。",
          prompt: "「在母版上增加春节限定装饰，主色不变，红金占比不超过画面 18%。」"
        },
        {
          title: "数据看板式",
          text: "封面一角展示本期核心数字。",
          prompt: "「标题区下方增加一行数据条：本期时长 + 点赞目标，数字用等宽字体。」"
        },
        {
          title: "联名双 Logo",
          text: "双品牌时的间距与主次。",
          prompt: "「在右上角增加合作方单色 Logo，宽度不超过标题区高度的 40%。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "限制变量个数",
          text: "超过三个自由变量就很难「快而统一」，把创意集中在摄影或插画一个变量上。"
        },
        {
          title: "为标题预留极端长度",
          text: "用最坏情况（14 字全角）定栅格，再测 4 字短标题是否仍平衡。"
        },
        {
          title: "封面缩略图测试",
          text: "导出 96px 宽缩略图看是否仍可读，很多问题只在列表里才暴露。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "母版先行、变量收口，再用真实排期跑一周验证替换工时。"
    }
  },
  {
    slug: "exhibition-material-system",
    description: "展会折页、展板与易拉宝的信息对齐体系。",
    eyebrow: "Use case / 平面设计",
    title: "把产品卖点整理为展会现场物料体系",
    subtitle:
      "让现场讲解、折页阅读与扫码落地页表述一致：同一套卖点顺序与证据层级，减少「口头一套、物料一套」的损耗。",
    referenceUrl: "",
    referenceText: "",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "活动物料" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "信息对齐、现场动线" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "说明展位类型、预计停留时间、是否需要中英双语以及扫码后的落地页目标（留资 / 下载 / 预约）。",
      prompt:
        "「为 3m×3m 标准展位设计易拉宝 + A4 三折页 + 背景板主画面，观众平均停留 45 秒，需与扫码落地页首屏信息一致。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "现场物料的约束是距离与噪音：远距识别的标题、近距阅读的论据要分层。",
      required: ["核心三条卖点与证据（数据/认证/案例）", "现场灯光色温与材质（哑光/高光）", "二维码容错级别与最小印刷尺寸"],
      optional: ["讲解员话术大纲", "竞品展位常见表述", "礼品或互动区视觉衔接"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "同一套信息架构映射到不同载体，并附现场摆放建议与阅读顺序箭头。",
      resultLabel: "交付清单",
      resultIntro: "物料与落地页已通过「一句话测试」：三句内传达同一价值主张。",
      bullets: [
        "易拉宝：单一主标题 + 一图一证",
        "折页：展开面讲故事，折封面只放钩子与二维码",
        "背景板：重复主视觉与展位号，避免小字堆砌",
        "附「讲解-物料-落地页」对照表一页"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "展会后把高咨询话题沉淀为下一版物料重点。",
      cards: [
        {
          title: "会后折页增页",
          text: "把现场高频问题变成折页第四折或插页。",
          prompt: "「根据三天展会记录，把 TOP3 问题改成 Q&A 插页，风格与主折页一致。」"
        },
        {
          title: "区域展变体",
          text: "不同城市合规声明或案例替换。",
          prompt: "「输出华东版：替换案例为客户 A，并增加本地服务网点地图。」"
        },
        {
          title: "数字化展板",
          text: "横屏电视循环版与印刷版式差异。",
          prompt: "「将背景板主画面改为 16:9 动效分镜，每 8 秒一屏，无小字。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "先 walkthrough 动线",
          text: "在纸上画观众从过道到展位的视线，再决定最大字与主图位置。"
        },
        {
          title: "折页封面只做钩子",
          text: "别把整页参数堆在封面，观众没理由展开。"
        },
        {
          title: "印刷前打实样",
          text: "荧光灯光下看对比度，比屏幕校对更接近现场。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "一套信息架构多载体映射，用对照表锁口径，现场与线上不打架。"
    }
  },
  {
    slug: "ecommerce-detail-optimization",
    description: "电商详情页的卖点结构、视觉符号与转化模块节奏。",
    eyebrow: "Use case / 平面设计",
    title: "批量优化电商详情页视觉表达与排版",
    subtitle:
      "在不大改产品图的前提下，统一卖点模块顺序、参数表样式与信任背书区，让首屏信息效率与屏间节奏可度量、可迭代。",
    referenceUrl: "",
    referenceText: "",
    meta: [
      { label: "Author", value: "灵点设计" },
      { label: "Category", value: "电商设计" },
      { label: "Model", value: "结构化案例模板" },
      { label: "Features", value: "模块化详情、批量替换" },
      { label: "Share", value: "" }
    ],
    task: {
      heading: "描述任务",
      text: "说明平台（天猫/京东/拼多多等）、当前跳失屏、竞品对标链接以及是否需直播切片风格统一。",
      prompt:
        "「对 20 款 SKU 详情页做视觉规范化：首屏统一卖点三件套模板，参数区用同一表格样式，两周内完成组件库与首批 5 款上新。」"
    },
    context: {
      heading: "给设计流程补全上下文",
      text: "电商详情是「滑动型长页面」，上下文要包含每屏 KPI（停留/点击模块）与平台图片尺寸上限。",
      required: ["每 SKU 核心差异点与共用模块清单", "平台字体与敏感词规则", "现有拍摄素材分辨率与裁切许可"],
      optional: ["历史热力或点击数据", "大促皮肤替换日历", "达人分发渠道的竖版切片需求"]
    },
    result: {
      heading: "交付结果应该是什么样",
      text: "输出组件库 + 首批上架文件，并附屏与屏之间的「承接句」文案位规范。",
      resultLabel: "交付清单",
      resultIntro: "详情页首屏信息密度下降约 20%，主卖点识别时间缩短。",
      bullets: [
        "首屏：产品名 + 三条卖点图标 + 价格/促销条占位",
        "中段：场景图与参数表组件可复用",
        "信任背书：认证与评价模块固定位置",
        "附批量替换表：SKU、主色点缀、可选场景图"
      ]
    },
    followUps: {
      heading: "Follow up prompts",
      text: "用数据回流微调模块顺序与主图表达。",
      cards: [
        {
          title: "大促皮肤",
          text: "在不动结构层的前提下叠加角标与条带。",
          prompt: "「为双 11 增加顶部限时条与红包图标，不遮挡首屏产品主体。」"
        },
        {
          title: "对比屏强化",
          text: "与竞品或旧款对比的一屏模板。",
          prompt: "「新增『对比屏』组件：左旧右新，三行差异点，图标统一线宽。」"
        },
        {
          title: "竖版分发",
          text: "从详情长图切 9:16 短视频分镜封面。",
          prompt: "「从详情第 2、4、6 屏各导出一张竖版封面，保留同一标题字体。」"
        }
      ]
    },
    tips: {
      heading: "Tricks, tips, and troubleshooting",
      items: [
        {
          title: "先统一栅格再换皮",
          text: "宽度与分栏一致后，批量换色与插图成本最低。"
        },
        {
          title: "参数表不要用截图",
          text: "可编辑矢量或 HTML 表格便于改价与改规格。"
        },
        {
          title: "每屏一个主按钮意图",
          text: "避免一屏里「立即购买」与「领券」视觉权重打架。"
        }
      ]
    },
    endCta: {
      title: "准备用于你的下一个项目？",
      text: "组件化详情 + 数据驱动的模块顺序，是大批量 SKU 唯一可持续的做法。"
    }
  }
];
