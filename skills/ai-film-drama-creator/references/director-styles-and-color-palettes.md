# 国内外知名导演拍摄风格、色彩美学与 AI 提示词百科

> **核心教学原则——“去人名化拆解法则”**：
> 在 AI 生图与生视频工具中，直接写“王家卫风格”或“诺兰风格”往往效果平庸，甚至可能触发部分平台的艺术家名字拦截。真正专业的做法是**把大师风格拆解为 5 个物理可执行维度**：`构图与机位` + `运镜与镜头光学` + `色彩比例与色值` + `光影氛围` + `剪辑节奏`。下文所有 Prompt 锚点均已做好“去人名化”处理，可直接跨平台复制使用。

---

## 一、题材 → 导演视觉风格快速选型路由表

总导演在立项定调（SOP-01）时，可按题材直接选定 **1 个主导演流派 + 1 个辅助混搭**：

| 你想做的题材 / 情绪 | 推荐主视觉流派 | 推荐混搭流派 | 典型画面气质 |
| :--- | :--- | :--- | :--- |
| 都市情感 / 港风虐恋 / 暧昧遗憾 | **王家卫** | 毕赣 / 刁亦男 | 潮湿霓虹、偷窥感前景遮挡、慢门拖影 |
| 古风权谋 / 武侠史诗 / 中式志怪 | **张艺谋** | 徐克 / 雾山五行水墨 | 极致纯色/水墨留白、对称仪式感、雨雾逆光 |
| 悬疑反转 / 规则怪谈 / 犯罪刑侦 | **大卫·芬奇** | 刁亦男 / 今敏 | 阴郁青绿冷荧光、精准锁定跟踪、心理压迫 |
| 科幻大场面 / 末世废土 / 巨物奇观 | **丹尼斯·维伦纽瓦** | 诺兰 / 雷德利·斯科特 | 低饱和沙金/雾灰、极简巨物构图、大气透视 |
| 民国爽剧 / 黑色喜剧 / 高能反讽 | **姜文** | 昆汀·塔伦蒂诺 | 暖金阳光强胶片感、低机位仰拍、凌厉快切 |
| 脑洞奇幻 / 荒诞喜剧 / 精致短片 | **韦斯·安德森** | 宫崎骏 | 100% 中心对称、马卡龙粉彩撞色、水平横移 |
| 青春恋爱 / 都市奇幻 AI 漫剧 | **新海诚** | 宫崎骏 | 极致丁达尔光、高饱和蓝紫晚霞、微粒反光 |
| 烧脑惊悚 / 赛博悬疑 AI 漫剧 | **今敏** | 大卫·芬奇 | 写实都市冷灰红、神级匹配剪辑、虚实错乱 |
| 热血修仙 / 燃向国漫打斗 | **国漫巅峰派（厚涂/水墨）** | 徐克 | 鎏金灵焰强轮廓光、广角透视冲击、速度线 |

---

## 二、华语电影大师视觉档案（5 位）

### 1. 王家卫（Wong Kar-wai）— 暧昧潮湿的都市情绪诗
*   **代表作**：《花样年华》《重庆森林》《堕落天使》｜**适配**：都市虐恋短剧、港风怀旧、情绪独白短片
*   **标志性拍摄与镜头语言**：
    *   **前景框中框遮挡（Frame within a Frame）**：隔着门缝、窗帘、雨滴玻璃、货架或墙壁拍人物，营造偷窥感与疏离感。
    *   **贴脸广角 + 手持微晃**：杜可风式近距离广角拍摄人物在狭窄走廊/小吃摊的孤独感。
    *   **抽帧慢门（Step-Printing）**：人物在流动人群中静止，周围行人拉出迷离的动态拖影。
*   **色彩板与光影**：
    *   主色：暗荧光青绿 `#1A4D3E`（60%）｜辅色：浓郁琥珀红/暗橙 `#8B1E1E`（30%）｜点缀：昏黄钨丝灯 `#D99B26`（10%）。
    *   光影：高反差暗部、潮湿反光、霓虹实景光溢色、35mm 粗粝胶片颗粒。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`90年代香港王家卫式潮湿电影质感，前景门框/玻璃局部遮挡构图，暗荧光青绿阴影搭配浓郁琥珀红与暖黄钨丝灯光，轻微慢门运动模糊，35mm胶片粗颗粒，潮湿霓虹微醺氛围，浅景深。`
    *   英文：`1990s Hong Kong arthouse cinema aesthetic, voyeuristic framing through doorway and foreground obstructions, moody fluorescent emerald-green shadows with rich crimson red and warm amber tungsten practical lighting, subtle step-printing motion blur, 35mm film grain, humid nostalgic atmosphere`
*   **剪辑提示**：大量留白 + 缓慢内心独白 + 突然抽帧慢动作。

---

### 2. 张艺谋（Zhang Yimou）— 极致东方色彩与对称仪式感
*   **代表作**：《英雄》《影》《满城尽带黄金甲》《大红灯笼高高挂》｜**适配**：古装权谋、武侠玄幻、东方美学大片、中式志怪
*   **标志性拍摄与镜头语言**：
    *   **极致的单一象征色块统治画面**（要么满屏炽烈红叶/红绸，要么全片黑白灰水墨太极）。
    *   **宏大对称构图与纵深阵列**：建筑中轴对称、雨滴/箭雨/落叶慢镜头升格。
    *   **强逆光与雾气剪影**：用背光把人物轮廓、飞舞衣袂和漫天水雾打成神圣剪影。
*   **色彩板与光影（双分支）**：
    *   *浓烈纯色派*：朱砂红 `#B81D13` 或 琉璃金 `#D4A017` 或 墨靛蓝 `#16324F` 单色主导（70%）+ 深墨黑阴影（30%）。
    *   *水墨写意派（《影》）*：宣纸雾白 `#D8D9D5` + 淡墨灰 `#6C7173` + 焦墨黑 `#151718`（仅保留微弱肤色与雨滴冷反光）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文（浓烈派）：`东方史诗武侠电影质感，极致浓烈朱砂红主导色彩美学，宏大建筑中轴对称构图，漫天飞舞红叶/丝绸慢动作，强烈逆光勾勒人物剪影与体积光雾，电影宽银幕厚重光影。`
    *   中文（水墨派）：`东方水墨写意武侠电影质感，极致低饱和黑白灰宣纸色调，连绵细雨与薄雾缭绕，深墨色长袍与青石湿润反光，柔和漫射天光，东方留白美学，电影级实拍纹理。`
    *   英文（浓烈派）：`Epic Chinese wuxia cinema aesthetic, bold symbolic monochrome crimson-red color dominance, grand symmetrical architectural framing, floating silk and falling leaves in slow motion, dramatic backlighting with volumetric mist, sweeping anamorphic composition`
*   **剪辑提示**：静谧对峙长铺垫 → 瞬间升格超慢动作（水花/兵刃碰撞特写）→ 强鼓点重击。

---

### 3. 姜文（Jiang Wen）— 雄性荷尔蒙、暖金胶片与荒诞张力
*   **代表作**：《让子弹飞》《阳光灿烂的日子》《一步之遥》｜**适配**：民国爽剧、黑色喜剧、高能智斗与反转爽片
*   **标志性拍摄与镜头语言**：
    *   **极具侵略性的低机位广角仰拍**：人物占据压倒性视觉面积，充满狂放与荒诞气场。
    *   **阳光过曝 + 动感推拉**：炙热强烈的直射日光，配合干脆利落的快推镜头和群像交错站位。
*   **色彩板与光影**：
    *   主色：高饱和炙热暖金 `#E09F3E`（55%）｜辅色：复古砖红 `#9E2A2B`（25%）｜暗部：浓郁深褐 `#2B1D14`（20%）。
    *   光影：强烈硬质直射阳光、高反差亮部微溢出、厚重 35mm 暖调柯达胶片感。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`民国/复古年代狂放电影质感，低机位广角仰拍极具压迫感，炽热高饱和暖金日光搭配砖红与深褐阴影，强烈硬质阳光与微尘光束，粗粝柯达暖调35mm胶片颗粒，充满戏剧张力与荒诞幽默感。`
    *   英文：`Bold vintage Chinese cinema aesthetic, aggressive low-angle wide shot, blazing high-saturation golden sunlight with warm terracotta red and deep sepia shadows, harsh directional sunbeams with floating dust, rich Kodak 35mm film grain, theatrical dramatic energy`
*   **剪辑提示**：高密度台词快切（几乎零废帧停顿）+ 标志性反差古典/管弦乐推进节奏。

---

### 4. 刁亦男 / 毕赣 — 华语新黑色（Neo-Noir）潮湿雨夜悬疑
*   **代表作**：《南方车站的聚会》《白日焰火》《地球最后的夜晚》｜**适配**：都市犯罪悬疑、规则怪谈、赛博底层物语
*   **标志性拍摄与镜头语言**：
    *   **潮湿雨夜 + 廉价霓虹混光**：破旧城中村、铁轨、湿滑街道、廉价 KTV 或夜市灯牌映射在积水中。
    *   **迷宫式跟拍与镜面/阴影映射**：常透过墙壁投影、摩托车头灯、潮湿玻璃构建虚实难辨的危险空间。
*   **色彩板与光影**：
    *   主色：湿冷深青蓝 `#0E3B43`（55%）｜辅色：廉价霓虹品红/紫红 `#C72C6F`（25%）｜点缀：苍白荧光绿/车灯白 `#A6E3D0`（20%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`中国新黑色悬疑电影质感，凌晨潮湿雨夜城中村/老街实景，湿冷深青蓝暗部交织廉价霓虹品红与苍白荧光绿，湿滑积水地面强烈倒影，浓重夜雾与光晕，35mm写实胶片暗部噪点，危险压抑氛围。`
    *   英文：`Chinese Neo-Noir thriller cinematography, humid rainy midnight alleyways, deep cold cyan shadows clashing with gritty magenta and pale green neon reflections on wet asphalt, heavy atmospheric haze, realistic practical street lights, gritty 35mm night film look`
*   **剪辑提示**：环境雨声/远处火车鸣笛贯穿，冷静缓慢推进中突然插入暴力/惊悚硬切。

---

### 5. 徐克 / 东方奇幻志怪派 — 诡谲妖冶与飘逸武打
*   **代表作**：《青蛇》《倩女幽魂》《狄仁杰》｜**适配**：中式志怪（《非妖哉》类）、古风玄幻、仙侠反转短剧
*   **标志性拍摄与镜头语言**：
    *   **飘逸动态 + 夸张低角广角**：飞舞的纱幔、灯笼、狐裘与道符，极度强调“风感与流动感”。
    *   **幽暗烟雾 + 局部妖冶亮色**：用冷蓝月光/青烟打底，突然用灯笼暖橙或妖瞳红光点亮视觉焦点。
*   **色彩板与光影**：
    *   主色：幽冥靛蓝 `#162B3A`（60%）｜辅色：诡谲烛火暖橙 `#E67E22`（25%）｜点缀：妖异翠绿/朱红 `#2ECC71 / #C0392B`（15%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`东方奇幻志怪电影质感，幽深青蓝月夜薄雾与飘逸纱幔，暖橙古灯笼与烛火勾勒诡谲轮廓光，低机位广角动态构图，衣袂与发丝随风剧烈翻飞，华丽暗黑古风细节，电影级体积烟雾。`
    *   英文：`Chinese dark fantasy wuxia cinema aesthetic, eerie midnight indigo mist with flowing silk and swirling leaves, warm flickering lantern light creating dramatic rim lighting, dynamic low-angle wide framing, mystical atmospheric smoke, ornate traditional textures`

---

## 三、国际电影大师视觉档案（5 位）

### 6. 丹尼斯·维伦纽瓦（Denis Villeneuve）— 巨物史诗与极简几何压迫
*   **代表作**：《沙丘》《银翼杀手2049》《降临》｜**适配**：科幻概念片、末世废土、克苏鲁巨物、高级质感 AI 电影
*   **标志性拍摄与镜头语言**：
    *   **巨物恐惧症构图（Megalophobia Scale）**：渺小孤单的人物剪影 + 遮天蔽日的几何建筑/飞船/沙暴，极大尺度对比。
    *   **极简线条与缓慢宏大推进**：构图干净克制，镜头如神明视角般平稳缓慢推拉，绝不浮躁乱晃。
*   **色彩板与光影**：
    *   *沙丘荒漠版*：低饱和沙金 `#C9A66B` + 尘雾灰 `#7A8288` + 深岩黑 `#1E1D1B`。
    *   *未来赛博雾版*：高浓度废土橘雾 `#D96B27` 或 冰冷铅灰蓝 `#243442`。
    *   光影：强大气透视（浓雾/沙尘消解远景细节）、巨大建筑投射的锐利几何阴影、柔和漫射天光。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`史诗科幻极简主义电影质感，极广角大远景制造渺小人物与巨型几何建筑的强烈尺度反差，低饱和沙金与雾灰/冷铅蓝色调，厚重沙尘大气透视，锐利巨型几何阴影，平稳克制的电影宽银幕构图。`
    *   英文：`Monumental sci-fi cinema aesthetic, extreme wide establishing shot emphasizing megalophobia scale between a tiny lone silhouette and colossal brutalist architecture, desaturated ochre sand and misty slate-blue palette, heavy atmospheric haze, crisp geometric shadows, Roger Deakins inspired diffused natural lighting, 2.39:1 anamorphic`
*   **剪辑提示**：长留白镜头（4–6 秒）+ 极重低音合成器（Hans Zimmer 式低频轰鸣）烘托压迫感。

---

### 7. 克里斯托弗·诺兰（Christopher Nolan）— IMAX 实拍冷峻与时间压迫
*   **代表作**：《盗梦空间》《星际穿越》《奥本海默》《蝙蝠侠》｜**适配**：硬核科幻、商战悬疑、时空循环高概念短片
*   **标志性拍摄与镜头语言**：
    *   **实拍物理质感 + 深景深**：极少滥用过度滤镜，强调真实的钢材/水泥/西装纹理与清晰的背景建筑空间。
    *   **交叉蒙太奇（Cross-Cutting）**：2–3 条时间线/空间同时逼近高潮，镜头越切越短。
*   **色彩板与光影**：
    *   主色：冷峻钢蓝/混凝土灰 `#2B4157`（65%）｜辅色：写实自然肤色与暗黑 `#1B1F24`（25%）｜点缀：克制暖白/火焰橙 `#E07A2F`（10%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`IMAX 70mm 实拍科幻悬疑大片质感，冷峻钢蓝与写实混凝土灰色调，超高解析度自然材质与真实皮肤纹理，深景深宏大现代建筑空间，自然冷硬实景光源，零廉价滤镜感。`
    *   英文：`IMAX 70mm practical blockbuster cinematography, crisp steel-blue and neutral concrete-gray palette, razor-sharp realistic textures and natural skin tones, deep focus monumental modern architecture, grounded cold natural lighting, zero glossy CGI look`
*   **剪辑提示**：滴答时钟节奏底噪 + 多线并行加速剪辑（每镜从 4 秒压缩到 1 秒）。

---

### 8. 大卫·芬奇（David Fincher）— 手术刀般的阴郁心理悬疑
*   **代表作**：《七宗罪》《消失的爱人》《搏击俱乐部》《心灵猎人》｜**适配**：刑侦悬疑、暗黑复仇短剧、心理惊悚
*   **标志性拍摄与镜头语言**：
    *   **机械精准锁定镜头（Locked-on Tracking）**：镜头与人物的抬头、转身、下车保持毫米级同步移动，营造令人窒息的宿命掌控感。
    *   **极低照度暗部细节**：永远像在下雨或密不透风的昏暗室内，顶光/台灯仅照亮半张脸。
*   **色彩板与光影**：
    *   主色：阴沉青黑 `#141E22`（55%）｜辅色：病态暗黄绿 `#556B2F`（30%）｜点缀：冷白荧光灯/暗琥珀 `#C4A459`（15%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`暗黑心理悬疑电影质感，阴沉青黑与病态黄绿冷色调，昏暗室内顶部冷荧光灯与单侧微弱台灯实景布光，深沉暗部阴影，手术刀般精准平稳的锁定追踪机位，极致写实与压抑冷静氛围。`
    *   英文：`Dark psychological thriller cinematography, moody desaturated cyan-black and sickly olive-green color grading, low-key overcast and practical overhead fluorescent lighting, deep shadowy interiors, surgical precision locked-on camera tracking, cold clinical suspense`
*   **剪辑提示**：极度克制的冷硬剪辑，绝不煽情，用静默环境底噪制造窒息感。

---

### 9. 韦斯·安德森（Wes Anderson）— 100% 中心对称的粉彩童话舞台
*   **代表作**：《布达佩斯大饭店》《法兰西特派》｜**适配**：荒诞喜剧、精致品牌短片、童话寓言、高审美脑洞漫剧
*   **标志性拍摄与镜头语言**：
    *   **绝对 100% 中心对称构图（Dead-Center Symmetry）**：人物正对镜头站在画面绝对几何中轴线上，背景门窗道具左右镜像对齐。
    *   **平视正面平面感 + 水平横移/90° 急摇**：像翻阅立体纸板绘本一样，镜头平行于墙面平移，极少斜角仰俯拍。
*   **色彩板与光影**：
    *   高明度低灰度的复古粉彩撞色：奶油粉 `#F2C6C2` + 薄荷绿 `#A8D8B9` + 芥末黄 `#E5B84B` + 复古酒红 `#8E2938`。
    *   光影：柔和均匀平光、无狰狞黑死阴影，色彩鲜明干净。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`复古童话绘本舞台电影质感，绝对100%中心轴对称正面平视构图，高明度马卡龙粉彩撞色（奶油粉、薄荷绿、芥末黄），复古精致道具陈列，柔和均匀自然漫射光，立体微缩模型质感。`
    *   英文：`Whimsical storybook cinema aesthetic, strict dead-center symmetrical flat-space composition, eye-level front view, curated pastel color palette of millennial pink, mint green, and mustard yellow, ornate vintage props, soft even diffused lighting, miniature diorama charm`
*   **剪辑提示**：90° 急摇转场 + 复古字体居中章节标题卡 + 轻快拨弦/手风琴配乐。

---

### 10. 昆汀·塔伦蒂诺（Quentin Tarantino）— 70 年代复古胶片与反差暴力美学
*   **代表作**：《低俗小说》《杀死比尔》《无耻混蛋》｜**适配**：高能复仇爽剧、帮派群像、黑色幽默短片
*   **标志性拍摄与镜头语言**：
    *   **后备箱仰拍（Trunk Shot）与超低机位威慑**：镜头从低处仰望主角俯视画面，极强压迫感与酷感。
    *   **漫长平静对峙 → 瞬间极致爆发**：用大特写拍香烟、眼神、手指轻敲桌面积累张力，然后一秒反转。
*   **色彩板与光影**：
    *   主色：70 年代复古柯达暖黄 `#D4A037`（50%）｜辅色：高饱和鲜红 `#A61C1C` & 亮黑西装 `#111111`（40%）｜高反差硬光与浓郁胶片质感。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`70年代复古犯罪动作电影质感，极具威慑力的低机位仰拍构图，浓郁柯达胶片暖黄与高饱和猩红、深黑高反差撞色，硬朗实景光影与粗粝35mm复古胶片颗粒，酷炫不羁戏剧张力。`
    *   英文：`1970s grindhouse crime cinema aesthetic, dramatic low-angle trunk shot framing, saturated vintage Kodak golden yellow clashing with bold crimson red and jet black, harsh high-contrast lighting, gritty 35mm retro film grain, cool pulp tension`
*   **剪辑提示**：大号粗体章节字幕卡 + 极其反差的复古摇滚/老歌配暴力爽点。

---

## 四、东方动画与 AI 漫剧大师视觉档案（4 位）

### 11. 新海诚（Makoto Shinkai）— 光影之神与极致青春氛围
*   **代表作**：《你的名字》《铃芽之旅》《秒速五厘米》｜**适配**：治愈系恋爱、都市奇幻、高颜值 AI 漫剧
*   **标志性拍摄与镜头语言**：
    *   极细微的日常光影特写（阳光穿过树叶、雨滴打在玻璃、电车驶过平交道、手机屏幕微光）。
    *   超广角天空占据画面 2/3，人物微小立于地平线，配合镜头光晕与微粒漂浮。
*   **色彩板与光影**：
    *   主色：极致澄澈钴蓝 `#1B5E9E`（50%）｜辅色：瑰丽紫红/珊瑚橙晚霞 `#D6689C / #FF8C61`（35%）｜点缀：过曝纯白高光与丁达尔金光（15%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`极致光影日系剧场版动画风格，高饱和澄澈钴蓝天空与瑰丽紫橙晚霞云海，强烈丁达尔体积光束与唯美镜头光晕，细腻玻璃积水反光与漂浮尘埃微粒，干净精致赛璐璐人物线条，温暖治愈氛围。`
    *   英文：`High-budget Japanese theatrical anime aesthetic, hyper-detailed vibrant cobalt sky and magenta-amber sunset clouds, dramatic volumetric god rays and delicate lens flare, sparkling water and glass reflections, floating light particles, crisp cel-shaded characters, emotional luminous atmosphere`

---

### 12. 今敏（Satoshi Kon）— 心理惊悚与神级“匹配剪辑”
*   **代表作**：《未麻的部屋》《红辣椒》《千年女优》｜**适配**：规则怪谈、梦境穿梭、都市悬疑/赛博 AI 漫剧
*   **标志性拍摄与镜头语言**：
    *   **匹配剪辑（Match Cut）转场**：人物开门/照镜子/闭眼/翻页的同一动作，在下一帧无缝切换成完全不同的梦境或恐怖场景（**AI 首尾帧极易复现的神级技法！**）。
    *   写实偏冷峻的人物比例（不卖萌、不夸张大眼），极度逼近面部的广角失真特写营造精神崩溃感。
*   **色彩板与光影**：
    *   主色：冷峻写实都市灰蓝 `#2E3B4E`（60%）｜辅色：诡异警报红/霓虹洋红 `#C82829`（25%）｜点缀：刺眼荧光白/镜面冷光（15%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`写实成人向心理惊悚日漫电影风格，冷峻写实人物比例与细腻手绘阴影，压抑都市灰蓝色调突现猩红警报与霓虹反光，镜面反射/破碎玻璃构图，广角逼近特写，虚实交错不安悬疑感。`
    *   英文：`Mature realistic Japanese psychological thriller anime aesthetic, grounded anatomical character design, moody urban slate-blue palette punctuated by stark crimson and eerie neon reflections, mirror distortion and tight wide-angle close-ups, surreal uncanny tension`

---

### 13. 宫崎骏 / 吉卜力 — 手绘生命力与温暖自然治愈
*   **代表作**：《千与千寻》《龙猫》《哈尔的移动城堡》｜**适配**：童话奇幻、美食治愈、萌宠/自然系 AI 漫剧与短片
*   **标志性拍摄与镜头语言**：
    *   **“留白（Ma）”与微小生命动作**：草叶被风吹起波浪、热气腾腾的食物、缓缓飘过的积雨云、火车驶过浅海。
    *   温暖平视视角，充满手绘笔触温度与丰饶的生活细节。
*   **色彩板与光影**：
    *   主色：明快草木翠绿 `#4F8A4B` + 晴空湛蓝 `#5CA4D6`（65%）｜辅色：奶油暖白 `#F5EEDB` + 暖木棕 `#A47148`（35%）。
*   **可直接复制的风格锚点（中 / 英）**：
    *   中文：`经典手绘水彩奇幻动画电影风格，明快翠绿草地、巨型蓬松积雨云与湛蓝晴空，温暖奶油柔和自然漫射光，细腻水粉笔触背景与干净温和手绘线条，充满微风律动与温暖治愈生活气息。`
    *   英文：`Classic hand-painted watercolor fantasy anime aesthetic, lush emerald meadows, towering fluffy cumulus clouds under clear azure skies, warm creamy diffused daylight, rich gouache painterly backgrounds with gentle ink lineart, nostalgic breeze-filled cozy warmth`

---

### 14. 国漫巅峰派（3D 厚涂史诗 & 水墨燃斗双分支）
*   **代表作**：《哪吒》《长安三万里》《雾山五行》《凡人修仙传》｜**适配**：玄幻修仙、历史燃漫、末世异能爽剧（当前国内播放量最高赛道）
*   **色彩板与风格锚点**：
    *   **分支 A（3D/2.5D 电影厚涂修仙风）**：
        *   色彩：玄黑暗底 `#12151C` + 鎏金光效 `#E6B422` + 灵焰青蓝 `#2EC4B6`。
        *   中文锚点：`顶级国漫3D电影厚涂渲染质感，精致东方俊美人物建模与丝绸盔甲纹理，深邃玄黑暗调背景衬托璀璨鎏金与青蓝灵气粒子光效，强烈边缘轮廓光，大广角透视冲击构图。`
    *   **分支 B（粗粝水墨燃向武侠风）**：
        *   色彩：泼墨焦黑 `#111111` + 宣纸苍白 `#E8E4D9` + 烈焰朱红 `#D9381E`。
        *   中文锚点：`顶级东方粗粝水墨国漫动作风格，豪放毛笔飞白笔触与浓重泼墨阴影，苍白宣纸底色爆裂出炽烈朱红火焰与飞溅墨点，极强动态速度线与冲击力广角构图。`
