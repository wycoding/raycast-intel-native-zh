"""Site-specific labels from the fingerprinted Intel slice."""
import struct

from ui_adapters import ADAPTER_END, CATALOG_ADAPTER_END, apply_display_adapters


# Each pair contains the two immediate-loading instruction offsets. A pair can
# share the second instruction with another label when both use the same tag.
SMALL = (
    ('Cloud Sync', '云同步', (0x106635, 0x10663F)),
    ('Advanced', '高级', (0x106655, 0x10664B)),
    ('Appearance', '外观', (0xF5CBDB, 0xF5CBE9)),
    ('Light', '浅', (0xF6754E, 0xF67544)),
    ('Dark', '深', (0xF6757A, 0xF67570)),
    ('System', '系统', (0xF67564, 0xF6755A)),
    ('Default', '默认', (0xF67A1B, 0xF67A3F)),
    ('Compact', '紧凑', (0xF67A25, 0xF67A3F)),
    ('Add Alias', '添加别名', (0xF4BDF4, 0xF4BDFE)),
    ('Alias', '别名', (0xF474AF, 0xF474B9)),
    ('Hotkey', '快捷键', (0xF47559, 0xF47563)),
    ('Enabled', '启用', (0xF47603, 0xF4760D)),
    ('Extension', '扩展', (0xEEFC64, 0xEEFC6E)),
    ('Group', '分组', (0xEEF664, 0xEEF66E)),
    ('Record Hotkey', '录入快捷键', (0x2147CE9, 0x2147CDC, 0x22B979F, 0x22B9795)),
    ('Show Raycast on', '显示屏幕', (0xEE486A, 0xEE4874)),
    ('Primary screen', '主屏幕', (0xEE9C10, 0xEE9C02)),
    ('Square Brackets', '方括号', (0xEE722A, 0xEE7246)),
    ('Emoji Skin Tone', '表情肤色', (0xEDA2F1, 0xEDA2FB)),
    ('Import / Export', '导入／导出', (0xEDA48D, 0xEDA497)),
    ('Window Capture', '窗口截图', (0xEDCD25, 0xEDCD2F)),
    ('Hyper Key', 'Hyper 键', (0xEE8325, 0xEE832F)),
    ('Developer Tools', '开发者工具', (0xEDAC3E, 0xEDAC48)),
    ('Web Proxy', '网页代理', (0xEDFB4A, 0xEDFB54)),
    ('Certificates', '证书', (0xEE0209, 0xEE0238)),
    ('Import', '导入', (0xEEC73F, 0xEEC749)),
    ('Export', '导出', (0xEECA0F, 0xEECA19)),
    ('Visit Website', '访问网站', (0xEC0DFE, 0xEC0E08)),
    ('Send Feedback', '发送反馈', (0xEC0E50, 0xEC0E5A)),
    ('Get Started', '开始使用', (0xEC4137, 0xEC4141)),
    ('Sign Up', '注册', (0xEC4593, 0xEC459D)),
    ('Log In', '登录', (0xEC4603, 0xEC460D)),
    ('Custom Themes', '自定义主题', (0xED358C, 0xED359B)),
    ('Unlimited Notes', '无限笔记', (0xED38E4, 0xED38F3)),
    ('Organizations', '组织', (0xED4108, 0xED4116)),
    ('Shared Snippets', '共享片段', (0xED3C3A, 0xED3C48)),
    ('Developer', '开发者', (0xED4152, 0xED4160)),
    ('Developer API', '开发者 API', (0xED3E68, 0xED3E76)),
    ('Cloud Sync', '云同步', (0xF81731, 0xF8173B)),
    ('Synced', '已同步', (0xF7A8D4, 0xF7A8DE)),
    ('Not Synced', '不同步', (0xF7AB2B, 0xF7AB35)),
    ('Search History', '搜索历史', (0xF7A58D, 0xF7A59F)),
    ('Quicklinks', '快捷链接', (0xF7A682, 0xF7A694)),
    ('Script Commands', '脚本命令', (0xF7A9F1, 0xF7A9FF)),
    ('Themes', '主题', (0xF7A847, 0xF7A855)),
    ('No collection', '不收集', (0xE9233A, 0xE92348)),
    ('Unknown Status', '状态未知', (0xE96F1B, 0xE96F25)),
    ('Auto Models', '自动选模型', (0xEB993B, 0xEB9931)),
    ('Chat Branching', '对话分支', (0xEB998D, 0xEB9983)),
    ('Favorites', '收藏', (0xBA2C60, 0xBA2C6A)),
    ('Commands', '命令', (0xBA2EB6, 0xBA2EC3)),
    ('Immediately', '立即', (0xED658E, 0xED6580)),
    ('Search…', '搜索…', (0x1D64E54, 0x1D64E29, 0x1D7612F, 0x1D76104)),
    ('Search Files', '搜索文件', (0x106CF4, 0x106CFE)),
    ('Define Word', '查询单词', (0x106B54, 0x106B5E)),
    ('My Schedule', '我的日程', (0x103754, 0x10375E)),
    ('Walkthrough', '使用引导', (0xE63841, 0xE6384F, 0xE64F96, 0xE64FA4)),
    ('General', '常规', (0xF5F231, 0xF5F23F, 0xF5F519, 0xF5F527)),
    ('Extensions', '扩展', (0xF3789D, 0xF378AB, 0xF37AF1, 0xF37AFF)),
    ('Cloud Sync', '云同步', (0xF7CAA3, 0xF7CAB1, 0xF7CCFA, 0xF7CD08)),
    ('Account', '账户', (0xEC316D, 0xEC317B, 0xEC33A1, 0xEC33AF)),
    ('Organizations', '组织', (0xF76DC3, 0xF76DD1, 0xF76FD7, 0xF76FE5)),
    ('Advanced', '高级', (0xEEBD3B, 0xEEBD49, 0xEEBFE3, 0xEEBFF1)),
    ('About', '关于', (0xEC0237, 0xEC0245, 0xEC043E, 0xEC044C)),
    ('No Results', '无结果', (0xF48967, 0xF48971)),
    ('Actions', '操作', (0x6D180, 0x6D18A)),
    ('Store', '商店', (0x105874, 0x10587E)),
    ('Results', '结果', (0xBA1368, 0xBA1372)),
    ('Command', '命令', (0xB83EFC, 0xB83EF2, 0xB8413A, 0xB84130)),
    ('Quicklink', '快捷链接', (0xB84037, 0xB84041)),
    ('AI Command', 'AI 命令', (0xB8405A, 0xB84050)),
    ('Application', '应用', (0xB84098, 0xB8408E)),
    ('Applications', '应用程序', (0xB88F60, 0xB88F56)),
    ('File Search', '文件搜索', (0x12550D, 0x12551B)),
    ('Calculator', '计算器', (0x114694, 0x1146A2)),
    ('Calendar', '日历', (0x114AB4, 0x114AC2)),
    ('Browser', '浏览器', (0x1149D4, 0x1149E2)),
    ('Dictionary', '词典', (0x114EE4, 0x114EF2)),
    ('Navigation', '导航', (0x1154A4, 0x1154B2)),
    ('Screenshots', '截屏', (0x115AC4, 0x115AD2)),
    ('Search Contacts', '搜索联系人', (0x103DA4, 0x103DAE)),
    ('Search Snippets', '搜索片段', (0x10C5C4, 0x10C5CE)),
    ('Script Commands', '脚本命令', (0x1166D8, 0x1166E2)),
    ('Browser', '浏览', (0xB86081, 0xB860AD, 0xB86528, 0xB86554)),
    ('Quicklink', '快捷链接', (0xB8608D, 0xB86097, 0xB86534, 0xB8653E)),
    ('After ', '', (0xED64EF, 0xED6500)),
    (' seconds', ' 秒后', (0xED654F, 0xED6559)),
    ('No Results', '无结果', (0x22CC891, 0x22CC883)),
    ('Aliases', '别名', (0xF7A5DE, 0xF7A5ED)),
    ('Hotkeys', '热键', (0xF7A63A, 0xF7A5ED)),
    ('Snippets', '片段', (0xF7A6DB, 0xF7A6E9)),
    ('Settings', '设置', (0xF7D360, 0xF7D36A)),
    ('Try AI', '试用 AI', (0xE95577, 0xE95581)),
    ('Quick AI', '快速 AI', (0xE9E6EE, 0xE9E6F8)),
    ('AI Chat', 'AI 聊天', (0xEA24E4, 0xEA24EE)),
    ('AI Commands', 'AI 命令', (0xEA2873, 0xEA287D)),
    ('Manage Servers', '管理服务器', (0xEA2FAF, 0xEA2FB9)),
    ('Local Models', '本地模型', (0xEAB599, 0xEAB5A3)),
    ('Search', '搜索', (0xF58BE2, 0xF58BEC, 0x22CBE15, 0x22CBE1F)),
    ('Command', '命令', (0xB8486E, 0xB8487B, 0xB860A3, 0xB860AD, 0xB8654A, 0xB86554, 0xB8A3EB, 0xB8A3F9, 0xB8A72C, 0xB8A73A, 0xF98FB3, 0xF98FC1)),
    ('Calendar', '日历', (0x11847A3, 0x11847AD)),
    ('Calculator', '计算器', (0xB0564, 0xB056E, 0x118DBA4, 0x118DBAE)),
    ('Select File', '选择文件', (0x224F32A, 0x224F342)),
    ('Version ', '版本 ', (0xEC08E2, 0xEC08F0)),
    ('Command', '命令', (0xB841EF, 0xB84207, 0xB8ACFA, 0xB8AD08, 0xB8ADF9, 0xB8AE07, 0xB8B9F6, 0xB8BA04, 0x105D6EA, 0x105D702, 0x1082652, 0x108266A)),
    ('Remind me', '稍后提醒', (0xE65601, 0xE6560B)),
    ('No Results', '无结果', (0x204C58E, 0x204C575, 0xA64926, 0xA648FF)),
    ('Line Spacing', '行距', (0xEA753F, 0xEA7549)),
    ('Start New Chat', '新建对话', (0xEA6802, 0xEA680C)),
    ('Send Message', '发送消息', (0xEA7BED, 0xEA7BF7)),
    ('Custom API Keys', '自定义密钥', (0xEA343A, 0xEA3444)),
    ('API Key', 'API 密钥', (0xEA99A5, 0xEA99AF)),
    ('Provider', '提供商', (0xEAAEFC, 0xEAAF06)),
    ('Sync Models', '同步模型', (0xEA3CD1, 0xEA3CEA)),
    ('Experiments', '实验功能', (0xEA44E3, 0xEA44ED)),
    ('Tools', '工具', (0xEABD25, 0xEABD2F)),
    ('Window', '窗口', (0xEA7F76, 0xEA7F80)),
    ('Trigger', '触发方式', (0xEA550B, 0xEA5515)),
    ('Encrypted', '已加密', (0xE92412, 0xE92420)),
    ('Always on top', '窗口置顶', (0xEA7F8A, 0xEA7F94)),
    ('Open Command', '打开命令', (0x102844, 0x10284E, 0xE83855, 0xE8385F)),
    ('Create Snippet', '创建片段', (0x10C544, 0x10C54E)),
    ('System Settings', '系统设置', (0xEF1570, 0xEF1581)),
    ('Default', '默认', (0xED9EE5, 0xED9EFC)),
    ('After 5 minutes', '5 分钟后', (0x8AFCA3, 0x8AFC99)),
    ('Quicklinks', '快捷链接', (0xF6BB50, 0xF6BB5A, 0xF6B25A, 0xF6B264)),
    ('Save Quicklink', '保存链接', (0x67E34F, 0x67E359)),
    ('Quicklink name', '链接名称', (0x67E6B6, 0x67E6C0)),
    ('Open With', '打开方式', (0x67F6B5, 0x67F6BF)),
    ('Default', '默认', (0x680716, 0x680723)),
    ('Frequently Used', '常用', (0x2037763, 0x2037759, 0x203AAB9, 0x203AAAF)),
    ('Food & Drink', '食物与饮品', (0x20376F8, 0x20376EE, 0x203AA4E, 0x203AA44)),
    ('Activity', '活动', (0x2037779, 0x203776F, 0x203AACF, 0x203AAC5)),
    ('Travel & Places', '旅行与地点', (0x203778F, 0x2037785, 0x203AAE5, 0x203AADB)),
    ('Objects', '物品', (0x203774D, 0x20377BB, 0x203AAA3, 0x203AB11)),
    ('Symbols', '符号', (0x20377B1, 0x20377BB, 0x203AB07, 0x203AB11)),
    ('Flags', '旗帜', (0x203770E, 0x2037704, 0x203AA64, 0x203AA5A)),
    ('Browser', '浏览器', (0x673A4, 0x673AE)),
    ('Typing Practice', '打字练习', (0xD25A14, 0xD25A1E)),
    ('System', '系统', (0xCFC6D4, 0xCFC6DE)),
    ('Snippets', '文本片段', (0xE59554, 0xE5954A)),
    ('Contacts', '通讯录', (0x330C74, 0x330C7E)),
    ('Dictionary', '词典', (0x4CC374, 0x4CC37E)),
    ('Emoji & Symbols', '表情与符号', (0x4E1234, 0x4E123E)),
    ('Translator', '翻译器', (0xD0A8A4, 0xD0A8AE)),
    ('Calendar', '日历', (0x260354, 0x26035E)),
    ('Developer', '开发者', (0x46F0F4, 0x46F0FE)),
    ('Navigation', '导航', (0x61C7F4, 0x61C7FE)),
    ('Screenshots', '截图', (0xBE0CE4, 0xBE0CEE)),
    ('Script Commands', '脚本命令', (0x123AC44, 0x123AC4E, 0x122E9DB, 0x122E9EC)),
    ('Shortcuts', '快捷指令', (0xC21C05, 0xC21C16, 0xC2DC55, 0xC2DC63)),
    ('AI Commands', 'AI 命令', (0x8977B8, 0x8977C9, 0x89A4B4, 0x89A4BE)),
    ('Description', '说明', (0x89514C, 0x895156)),
    ('Description', '说明', (0xC225AE, 0xC225B8)),
    ('Quicklinks', '快捷链接', (0x11E598E, 0x11E599C, 0x11E5E9E, 0x11E5EAC, 0x11E62EB, 0x11E62F9)),
    ('Switch Windows', '切换窗口', (0x109004, 0x10900E)),
    ('Calendar Access', '日历权限', (0x2C95C4, 0x2C95CE)),
    ('Display Options', '显示选项', (0x2C3A3C, 0x2C3A46)),
    ('Primary Action', '主要操作', (0xBF0301, 0xBF030B)),
    ('Not logged in', '尚未登录', (0x5D58B3, 0x5D58A9, 0xF7790D, 0xF77925)),
)

# Each reference names the original literal, the exact RIP-relative LEA opcode,
# and the count words. Some counts use an 8-bit immediate or displacement
# from a shared count word. The optional last field identifies that displacement.
LARGE = (
    ('Launch Raycast at login', '登录时启动 Raycast', 0xF5B90F, 0x2B34840, '488d1d', ((0xF5B962, 20, 0xF5B96D),)),
    ('Show Raycast in menu bar', '在菜单栏显示 Raycast', 0xF5C099, 0x2B34670, '488d05', ((0xF5C14C, 24, None),)),
    ('Show favorites in compact mode', '在紧凑模式显示收藏', 0xF5CF95, 0x2B34650, '4c8d25', ((0xF5CFE1, 26, 0xF5CFEC),)),
    ('How to replace Spotlight with Raycast manually', '如何手动将聚焦替换为 Raycast', 0xF605DE, 0x2B34710, '488d05', ((0xF6061A, 46, None),)),
    ('How to replace Spotlight with Raycast manually', '如何手动将聚焦替换为 Raycast', 0xF6091A, 0x2B34710, '488d35', ((0xF608B6, 46, None),)),
    ('Screen containing mouse', '鼠标所在屏幕', 0xEE9BE8, 0x2B320D0, '488d05', ((0xEE9BDC, 23, None),)),
    ('Screen with active window', '活动窗口所在屏幕', 0xEE9BB2, 0x2B320B0, '488d05', ((0xEE9BCC, 23, 0xEE9BD7),)),
    ('Pop to Root Search', '返回主搜索', 0xED5B20, 0x2B32040, '4c8d2d', ((0xED5B5D, 16, 0xED5B68),)),
    ('Escape Key Behavior', 'Escape 键行为', 0xEE528B, 0x2B31F20, '488d1d', ((0xEE52D4, 30, 0xEE52DF),)),
    ('Navigate back or close window', '返回或关闭窗口', 0xEE4E14, 0x2B32020, '4c8d25', ((0xEE4DF8, 30, 0xEE4E07),)),
    ('Auto-switch Input Source', '自动切换输入法', 0xEE57D6, 0x2B31E80, '4c8d2d', ((0xEE5821, 27, 0xEE582C),)),
    ('Navigation Bindings', '方向键绑定', 0xEE6C37, 0x2B31DF0, '4c8d2d', ((0xEE6C86, 19, None),)),
    ('Page Navigation Keys', '翻页键', 0xEE76A8, 0x2B31D20, '4c8d2d', ((0xEE76F4, 20, None),)),
    ('Root Search Sensitivity', '主搜索灵敏度', 0xED69C2, 0x2B31C20, '4c8d2d', ((0xED69FE, 23, None),)),
    ('Favicon Provider', '网站图标提供方', 0xED904C, 0x2B318B0, '488d05', ((0xED90C8, 16, None),)),
    ('Capture the Raycast window to share it or add a screenshot of your extension to the Store.', '截取 Raycast 窗口以分享，或为商店里的扩展添加截图。', 0xEDCCD5, 0x2B31690, '4c8d3d', ((0xEDCCF0, 28, 0xEDCCFB),)),
    ('Custom Wallpaper', '自定义壁纸', 0xEDEDA8, 0x2B31540, '4c8d2d', ((0xEDEDBE, 16, None),)),
    ("If you change your system's proxy settings or Keychain certificates later, you need to restart Raycast.", '修改系统代理设置或钥匙串证书后，需重启 Raycast。', 0xEDF70F, 0x2B310C0, '4c8d25', ((0xEDF72A, 16, 0xEDF739),)),
    ('Acknowledgements', '致谢', 0xEC0EB2, 0x2B2F830, '488d35', ((0xEC0ECF, 16, None),)),
    ('Set up your organization', '设置你的组织', 0xF6818C, 0x2B34CF0, '488d05', ((0xF681A2, 24, None),)),
    ('Create an organization, and invite your teammates to share extensions and commands in a private Store, create and manage quicklinks, and snippets across your workspace.', '创建组织，邀请队友在私有商店共享扩展及命令，并在工作区内创建和管理快捷链接与片段。', 0xF68317, 0x2B34C40, '488d05', ((0xF6832D, 168, None),)),
    ('Create Organization', '创建组织', 0xF68417, 0x2AD1560, '488d05', ((0xF6846C, 19, None),)),
    ('AI Chats, Presets & Commands', 'AI 聊天、预设和命令', 0xF7A7CC, 0x2AE9250, '4c8d3d', ((0xF7A802, 16, 0xF7A80D),)),
    ('Clipboard History', '剪贴板历史', 0xF7A972, 0x2AD1520, '488d1d', ((0xF7A9B0, 17, None),)),
    ('Extensions and Settings', '扩展与设置', 0xF7A769, 0x2B358B0, '4c8d25', ((0xF7A790, 16, 0xF7A7A3),)),
    ('Credentials and Passwords', '凭据和密码', 0xF7AA23, 0x2B35800, '488d05', ((0xF7AA76, 17, 0xF7AAAE),)),
    ('Get access to Cloud Sync + Many more features', '使用云同步等更多功能', 0xF8335B, 0x2B35BE0, '488d05', ((0xF83364, 45, None),)),
    ('Scheduled Exports', '定时导出', 0xED36CF, 0x2B30540, '488d05', ((0xED36F3, 17, None),)),
    ('Unlimited Clipboard History', '无限剪贴板历史', 0xED3631, 0x2B30490, '488d05', ((0xED364B, 17, 0xED3656),)),
    ('You need to log in or create an account to view your organizations, manage your custom extensions, and upgrade to Pro.', '登录或创建账户后，即可查看组织、管理自定义扩展和升级到 Pro。', 0xEC4311, 0x2B2FBF0, '488d05', ((0xEC4327, 118, None),)),
    ('Custom instructions for common tasks such as improving your writing or code', '为润色文章或改进代码等常见任务设定自定义指令', 0xEA2839, 0x2B2E730, '4c8d25', ((0xEA2867, 23, 0xEA2872),)),
    ('Connect external tools and data sources using the Model Context Protocol (MCP)', '使用模型上下文协议（MCP）连接外部工具和数据源', 0xEA2ED5, 0x2AF5E90, '4c8d2d', ((0xEA2F03, 18, 0xEA2F12),)),
    ('Dedicated chat window for longer conversations with AI', '在专用窗口中与 AI 展开较长的对话', 0xEA24A9, 0x2B2D570, '4c8d3d', ((0xEA24D8, 17, 0xEA24E3),)),
    ('Browser Extension', '浏览器扩展', 0xEA411D, 0x2B2D9A0, '488d1d', ((0xEA4155, 17, None),)),
    ('Bring context from your browser tab into Raycast AI', '将浏览器标签页的内容作为上下文带入 Raycast AI', 0xEA4131, 0x2ADC380, '4c8d3d', ((0xEA4155, 17, 0xEA4160),)),
    ('Bring context from your browser tab into Raycast AI', '将浏览器标签页的内容作为上下文带入 Raycast AI', 0x247A34, 0x2ADC380, '488d05', ((0x247A4A, 51, None),)),
    # The original length also feeds the option ID via lea +4.
    ('Text Recognition', 'OCR 文字识别', 0xBF036A, 0x2AE0ED0, '488d0d', ((0xBF0376, 16, None),)),
    ('Storage Duration', '保留时长', 0xBF03D7, 0x2B17FA0, '488d0d', ((0xBF0401, 16, None),)),
    ('Default Primary Action', '默认主要操作', 0xEA6155, 0x2B2E980, '488d0d', ((0xEA623E, 22, None),)),
    ('Discover Raycast AI', '了解 Raycast AI', 0xEBADA0, 0x2B2D450, '488d05', ((0xEBAE09, 19, None),)),
    ('Get instant AI responses directly from the root search', '直接在主搜索窗口获取 AI 回答', 0xE9E6B3, 0x2B2EAE0, '4c8d3d', ((0xE9E6E2, 18, 0xE9E6ED),)),
    ('Install Browser Extension', '安装浏览器扩展', 0xEAC9AD, 0x2AD3AD0, '488d05', ((0xEACA14, 25, None),)),
    ('Model Context Protocol', '模型上下文协议', 0xEA2EC1, 0x2B2E450, '4c8d25', ((0xEA2F03, 18, 0xEA2F0E),)),
    ('New AI features in development. Your feedback will help us improve these experiments.', '这些 AI 功能正在开发，你的反馈能帮助我们改进。', 0xEA44A6, 0x2B2D660, '4c8d25', ((0xEA44D7, 27, 0xEA44E2),)),
    ('New Chat Settings', '新对话设置', 0xEA68E9, 0x2B02450, '4c8d25', ((0xEA698C, 17, None),)),
    ('Open AI Help Manual', '打开 AI 帮助手册', 0xEBA53A, 0x2B2D4A0, '488d05', ((0xEBA550, 19, None),)),
    ('Paste Response to Active App', '将回答粘贴到当前应用', 0xEA5CE2, 0x2B2E920, '4c8d2d', ((0xEA5DA6, 22, 0xEA5DB1),)),
    ('Reset Tool Confirmations', '重置工具确认', 0xEABE44, 0x2B2E5C0, '488d0d', ((0xEABECC, 22, 0xEABED7),)),
    ('Open Walkthrough', '打开使用引导', 0xE6514E, 0x2B2AE10, '488d05', ((0xE65434, 16, None),)),
    ('Clipboard History', '剪贴板历史', 0x1038F4, 0x2AD1520, '488d05', ((0x10390A, 17, None),)),
    ('Calculator History', '计算历史', 0xA6674, 0x2AD0400, '488d05', ((0xA668A, 18, None),)),
    ('Start supercharging your productivity', '探索提高效率的方法', 0xE633D4, 0x2B2AEA0, '488d05', ((0xE633EA, 37, None),)),
    ('Start supercharging your productivity', '探索提高效率的方法', 0xE63796, 0x2B2AEA0, '488d05', ((0xE6390D, 22, 0xE6391C),)),
    ('Update to Raycast v2 to try Pro for free', '更新到 Raycast v2 免费试用 Pro', 0xF84A24, 0x2B35D50, '488d05', ((0xF84A0C, 19, 0xF84A17),)),
    ('Close window and pop to root', '关闭窗口并返回主搜索', 0xEE4E1B, 0x2B31F00, '488d05', ((0xEE4DF8, 30, 0xEE4E03),)),
    ('Custom Window Management Commands', '自定义窗口管理命令', 0xF7A879, 0x2AE9370, '4c8d25', ((0xF7A8B3, 16, 0xF7A8BE),)),
    ('Welcome to Raycast', '欢迎使用 Raycast', 0xBA28F2, 0x2B16AD0, '488d05', ()),
    ('Unlock Custom Themes', '解锁自定义主题', 0xF84A43, 0x2B35D10, '4c8d25', ()),
    ('Install Browser Extension', '安装浏览器扩展', 0x1033E4, 0x2AD3AD0, '488d05', ((0x1033FA, 25, None),)),
    ('Search Emoji & Symbols', '搜索表情和符号', 0x106C24, 0x2AD1DB0, '488d05', ((0x106C3A, 22, None),)),
    ('Start Typing Practice', '开始打字练习', 0x10DA24, 0x2AD1DF0, '488d05', ((0x10DA3A, 21, None),)),
    ('Search Menu Items', '搜索菜单项', 0x109D74, 0x2AD1BF0, '488d05', ((0x109D8A, 17, None),)),
    ('Enable cloud sync to keep ', '在 Apple 设备间同步', 0xF7D33A, 0x2B35AA0, '488d35', ((0xF7D350, 26, None),)),
    (' and data synchronized across your Apple devices.', '和数据。', 0xF7D38F, 0x2B35AC0, '488d35', ((0xF7D350, 26, 0xF7D39C),)),
    (' as alternative to ', '代替', 0xED736A, 0x2B31B60, '488d35', ((0xED7376, 24, 0xED7381),)),
    (' as alternative to ', '代替', 0xED80D2, 0x2B31B60, '488d35', ((0xED80E8, 18, 0xED80F3),)),
    ('Section Sign (§)', '节号（§）', 0xED7B3E, 0x2B31BE0, '488d05', ((0xED7B54, 17, None),)),
    ('Replace occurrences of ⌃⌥⇧⌘ with ✦', '用 ✦ 显示 ⌃⌥⇧⌘', 0xEE28B3, 0x2B30980, '4c8d3d', ((0xEE291A, 44, None),)),
    ('Search for actions', '搜索操作', 0x10854A7, 0x2B12F70, '488d05', ((0x10854BD, 18, None),)),
    ('Search for actions', '搜索操作', 0xB34DA7, 0x2B12F70, '488d05', ((0xB34DBD, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9C88F, 0x2B12F70, '488d05', ((0xF9C8A5, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9CB08, 0x2B12F70, '488d05', ((0xF9CB1E, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9CDF6, 0x2B12F70, '488d05', ((0xF9CE0C, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9CF9E, 0x2B12F70, '488d05', ((0xF9CFB4, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D0F4, 0x2B12F70, '488d05', ((0xF9D10A, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D19F, 0x2B12F70, '488d05', ((0xF9D1B5, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D2CA, 0x2B12F70, '488d05', ((0xF9D2E0, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D64F, 0x2B12F70, '488d05', ((0xF9D665, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D72F, 0x2B12F70, '488d05', ((0xF9D745, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D7EF, 0x2B12F70, '488d05', ((0xF9D805, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D8AF, 0x2B12F70, '488d05', ((0xF9D8C5, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9D97F, 0x2B12F70, '488d05', ((0xF9D995, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9DA4C, 0x2B12F70, '488d05', ((0xF9DA62, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9DB14, 0x2B12F70, '488d05', ((0xF9DB2A, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9DBBF, 0x2B12F70, '488d05', ((0xF9DBD5, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9DD3E, 0x2B12F70, '488d05', ((0xF9DD54, 18, None),)),
    ('Search for actions', '搜索操作', 0xF9E65A, 0x2B12F70, '488d05', ((0xF9E670, 18, None),)),
    ('Custom Window Management Commands', '自定义窗口管理命令', 0xED3831, 0x2AE9370, '488d05', ((0xED37C2, 17, 0xED3856),)),
    ('Private Extensions', '私有扩展', 0xED3ABB, 0x2B2FF70, '488d05', ((0xED3AA8, 16, 0xED3AD6),)),
    ('Shared Quicklinks', '共享快捷链接', 0xED3B84, 0x2B2B960, '488d05', ((0xED3AA8, 16, 0xED3BA9),)),
    ('Pro Features for All Members', '全员可用 Pro 功能', 0xED3CC5, 0x2B30190, '488d05', ((0xED3AA8, 16, 0xED3CEA),)),
    ('Custom Extensions', '自定义扩展', 0xED3F2E, 0x2B2FED0, '488d05', ((0xED3E94, 16, 0xED3F58),)),
    ('Try Raycast Pro in v2', '在 v2 试用 Raycast Pro', 0xF830BA, 0x2B35C90, '488d05', ((0xF83060, 45, 0xF830AF),)),
    ('Upgrade for unlimited messages', '升级以不限次数发送消息', 0xF83185, 0x2B35C10, '4c8d3d', ((0xF8319B, 45, 0xF831A6),)),
    ('Update to Raycast v2 to start a free trial', '更新到 Raycast v2 开始免费试用', 0xF832CB, 0x2B35C60, '488d05', ((0xF832B1, 45, 0xF832BC),)),
    ('macOS Standard (^N, ^P, ^F, ^B)', 'macOS 标准 (^N, ^P, ^F, ^B)', 0xED5801, 0x2B307F0, '488d05', ((0xED581B, 25, 0xED5826),)),
    ('Vim Style (^J, ^K ^L, ^H)', 'Vim 风格 (^J, ^K ^L, ^H)', 0xED5888, 0x2B307D0, '488d05', ((0xED587C, 25, None),)),
    ('Mark all tasks as complete', '将所有任务标为完成', 0xE656A0, 0x2B2ABF0, '488d05', ((0xE6581C, 16, 0xE65899),)),
    ('Dismiss Walkthrough', '关闭使用引导', 0xE65972, 0x2B2AC30, '488d0d', ((0xE65AC4, 16, 0xE65B49),)),
    ('Alternative Escape', '备用退出键', 0xED75D4, 0x2B31BA0, '488d1d', ()),
    ('Search for actions', '搜索操作', 0xB31B61, 0x2B12F70, '488d35', ()),
    ('Create Quicklink', '创建快捷链接', 0x10A654, 0x2AD1700, '488d05', ((0x10A66A, 16, None),)),
    ('Escape closes window', '用 Escape 关闭窗口', 0xEA815F, 0x2B02580, '4c8d2d', ((0xEA819B, 20, None),)),
    ('Show Ask AI hint in root search', '在主搜索中显示询问 AI 的提示', 0xEA5A0D, 0x2B2E9F0, '488d05', ((0xEA5A9F, 31, None),)),
    ('Ollama app is not installed', '尚未安装 Ollama', 0xEABB01, 0x2B2DCB0, '4c8d3d', ((0xEABB0D, 21, 0xEABB18),)),
    ('You have no recent calculations', '暂无近期计算记录', 0xA6EA6, 0x2AD0250, '4c8d25', ((0xA6ED7, 26, 0xA6F06),)),
    ('Do math, convert units, or search your past calculations', '计算、换算单位或搜索计算历史', 0xA67C4, 0x2AD0320, '488d35', ((0xA67DA, 26, 0xA67E5),)),
    ('Try "9 am SF", "17m",  or "25% of $500 in GBP"', '试试 “9 am SF”“17m” 或 “25% of $500 in GBP”', 0xA6EBA, 0x2AD0270, '488d1d', ((0xA6ED7, 26, 0xA6F0A),)),
    ('Smileys & People', '表情与人物', 0x2037724, 0x2B7EF70, '488d0d', ((0x203771C, 16, None),)),
    ('Smileys & People', '表情与人物', 0x203AA7A, 0x2B7EF70, '488d0d', ((0x203AA72, 16, None),)),
    ('Animals & Nature', '动物与自然', 0x2037737, 0x2B7EF50, '488d0d', ((0x203772F, 16, None),)),
    ('Animals & Nature', '动物与自然', 0x203AA8D, 0x2B7EF50, '488d0d', ((0x203AA85, 16, None),)),
    ('Search Emoji & Symbols', '搜索表情和符号', 0x203F5F2, 0x2AD1DB0, '488d05', ((0x203F614, 22, None),)),
)


def apply_ui_strings(data, replace, small_string):
    edits = {}

    def edit(offset, original, translated):
        pair = (original, translated)
        if edits.setdefault(offset, pair) != pair:
            raise ValueError(f"界面译文重叠：{offset:#x}")

    def edit_immediate(offset, original, translated):
        # x86-64 MOV immediate to register, with a full-width or zero-extending
        # operand. The selected instruction must fit both halves byte-for-byte.
        first, second = data[offset:offset + 2]
        if first in (0x48, 0x49) and 0xB8 <= second <= 0xBF:
            size = 8
            prefix = data[offset:offset + 2]
        else:
            prefix = data[offset:offset + (2 if first == 0x41 else 1)]
            if not 0xB8 <= prefix[-1] <= 0xBF or any(original[4:] + translated[4:]):
                raise ValueError(f"Swift 小字符串指令不匹配：{offset:#x}")
            size = 4
        prefix = bytes(prefix)
        edit(offset, prefix + original[:size], prefix + translated[:size])

    for english, chinese, offsets in SMALL:
        old, new = small_string(english), small_string(chinese)
        for offset, half in zip(offsets, (0, 8) * (len(offsets) // 2)):
            edit_immediate(offset, old[half:half + 8], new[half:half + 8])

    # Change any directly used lengths first, then account for them when
    # deriving other strings' lengths from the same register.
    direct_counts = {
        offset: len(chinese.encode("utf-8"))
        for _, chinese, _, _, _, counts in LARGE
        for offset, _, displacement in counts
        if displacement is None
    }
    # File-backed alignment in __TEXT and __DATA_CONST. The first
    # range begins after the display adapters and ends before the old pool.
    ranges = [
        (ADAPTER_END, 0x2D9AF00),
        (0x2EDDB88, 0x2EDE000),
        (0x2D9AF10, 0x2D9AF40),
        (0x2D9AF56, 0x2D9AF60),
        (0x2D9AF60, 0x2D9B000),
        (CATALOG_ADAPTER_END, 0x3090),
    ]
    destinations = {}

    def store_literal(utf8):
        if utf8 not in destinations:
            value = utf8 + b"\0"
            available = [
                (end - start, index) for index, (start, end) in enumerate(ranges)
                if end - start >= len(value)
            ]
            if not available:
                raise ValueError("Swift 字符串超过 Intel 对齐区")
            _, index = min(available)
            cursor, limit = ranges[index]
            destinations[utf8] = cursor
            edit(cursor, bytes(len(value)), value)
            ranges[index] = (cursor + len(value), limit)
        return destinations[utf8]

    apply_display_adapters(edit, small_string, store_literal)
    # Place the longer captions first so short captions can fill the gaps.
    literals = {chinese.encode("utf-8") for _, chinese, *_ in LARGE}
    for literal in sorted(literals, key=lambda value: (-len(value), value)):
        store_literal(literal)

    for english, chinese, reference, literal, opcode, counts in LARGE:
        source = english.encode("utf-8") + b"\0"
        if data[literal:literal + len(source)] != source:
            raise ValueError(f"Swift 字符串原文不匹配：{literal:#x}")
        utf8 = chinese.encode("utf-8")
        destination = store_literal(utf8)
        bias = 32 + reference + 7
        prefix = bytes.fromhex(opcode)
        edit(
            reference,
            prefix + struct.pack("<i", literal - bias),
            prefix + struct.pack("<i", destination - bias),
        )
        for offset, original, displacement in counts:
            count = direct_counts.get(offset, original)
            edit(
                offset,
                struct.pack("<Q", (0xD if source.isascii() else 0x1) << 60 | original),
                struct.pack("<Q", 0x5000000000000000 | count),
            )
            if displacement is not None:
                edit(
                    displacement,
                    struct.pack("b", len(source) - 1 - original),
                    struct.pack("b", len(utf8) - count),
                )

    for offset, (original, translated) in edits.items():
        replace(offset, original, translated)
