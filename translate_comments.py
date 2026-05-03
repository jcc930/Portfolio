
# 定义注释翻译对照表
translations = {
    'Last Published:': '最后发布时间:',
    'Social & Sharing': '社交和分享',
    'Hide Webflow badge': '隐藏Webflow徽章',
    'Typography': '排版',
    'Clear Defaults': '清除默认值',
    'Margin Trim': '边距修整',
    'Line Height Trim': '行高修整',
    'Line Clamp': '行数限制',
    'Child Contain': '子元素包含',
    'Hide': '隐藏',
    'Focus State': '焦点状态',
    'Global / Clickable Component': '全局/可点击组件',
    'Hide scrollbar for Chrome, Safari and Opera': '隐藏Chrome、Safari和Opera的滚动条',
    'Code for Firefox': 'Firefox代码',
    'Rich text styling': '富文本样式',
    'Logo marquee': 'Logo滚动',
    'When hovering the marquee container, pause all logos': '鼠标悬停在滚动容器上时暂停所有Logo',
    'Custom styling for slider dots': '滑块圆点自定义样式',
    'Target slide wrappers that are hidden (non-active slides)': '定位被隐藏的幻灯片（非活动幻灯片）',
    'Target active slides (no aria-hidden or aria-hidden="false")': '定位活动幻灯片（无aria-hidden或aria-hidden="false"）',
    'Only apply hover effect when the card contains a link': '仅当卡片包含链接时应用悬停效果',
    'Make sure the image has a smooth transition by default': '确保图片默认有平滑过渡效果',
    '--- TABS ---': '--- 选项卡 ---',
    'Removes ::before and ::after from Tabs that create empty spaces when using Grid/Flex (with gaps)': '从选项卡中移除::before和::after，这些伪元素在使用网格/弹性布局（带间距）时会产生空白',
    '--- TERMINAL ---': '--- 终端 ---',
    'Clean, minimal scrollbar styling for terminal_content': '为终端内容提供简洁的滚动条样式',
    'Thin vertical scrollbar': '细垂直滚动条',
    'Thin horizontal scrollbar': '细水平滚动条',
    'Invisible track': '隐藏轨道',
    'Creates space from the edge': '从边缘创建间距',
    'Subtle cream color': '微妙的奶油色',
    'Slightly rounded edges': '轻微圆角边缘',
    'Increased space on the right edge': '右边边缘间距增加',
    'Space on the left edge': '左边边缘间距',
    'Ensures background only applies to visible area': '确保背景仅应用于可见区域',
    'Brighter on hover - works in Chrome': '悬停时更亮 - 在Chrome中有效',
    'Maintain the same behavior on hover': '保持悬停时的相同行为',
    'Increased space from the bottom': '底部间距增加',
    'For the corner where both scrollbars meet': '用于两个滚动条交汇的角落',
    'Firefox': '火狐浏览器',
    'Remove padding on Result tab': '移除结果标签的内边距',
    '--- MODAL ---': '--- 模态框 ---',
    'Modal mods': '模态框修改',
    '--- Hide element if child CMS collection is empty ---': '--- 如果子CMS集合为空则隐藏元素 ---',
    'In Designer only hacks': '仅在设计器中使用的技巧',
    'On smaller screens': '在小屏幕上',
    'Disable scroll when mobile menu is open': '移动端菜单打开时禁用滚动',
    'On larger screens': '在大屏幕上',
    'show desktop nav & dropdown backdrop': '显示桌面导航和下拉菜单背景',
    'hide mobile nav & mobile menu backdrop': '隐藏移动端导航和移动端菜单背景',
    'nav height on larger than responsive nav': '比响应式导航更高的导航高度',
    'dropdown list: initial state': '下拉列表：初始状态',
    'removes display none to enable css transitions': '移除display:none以启用CSS过渡',
    'sets list to 0 height by default': '默认将列表高度设为0',
    'makes list content not focusable when closed': '关闭时使列表内容不可聚焦',
    'makes list content focusable when opened': '打开时使列表内容可聚焦',
    'Ensure dropdown content is properly contained': '确保下拉内容正确包含',
    'Required for grid-template-rows transition to work': '网格模板行过渡工作的必要条件',
    'set open state of dropdown list': '设置下拉列表的打开状态',
    'on desktop, delay dropdown opening if another dropdown is open': '在桌面端，如果另一个下拉菜单已打开，则延迟当前下拉菜单打开',
    'rotate arrow inside open dropdown': '旋转打开的下拉菜单中的箭头',
    'animate first hamburger line when opened': '打开时动画化第一个汉堡菜单线条',
    'animate second hamburger line when opened': '打开时动画化第二个汉堡菜单线条',
    'menu animations': '菜单动画',
    'menu open': '菜单打开',
    'menu close': '菜单关闭',
    'position overflow to top of screen': '定位溢出到屏幕顶部',
    'search focus underline': '搜索聚焦下划线',
    'open dropdown on mobile': '在移动端打开下拉菜单',
    'Rotate Nav Banner Arrow When External Link': '外部链接时旋转导航横幅箭头',
    'nav banner': '导航横幅',
    'Animating image on hover': '悬停时动画图片',
    'Change the color of nav link out icon when hovered': '悬停时更改导航链接外部图标颜色',
    'Update the styling of nav button dropdown on mobile': '更新移动端导航按钮下拉菜单样式',
    'Remove the desktop styling from button dropdown icon on mobile': '从移动端按钮下拉图标中移除桌面样式',
    'Remove the desktop styling from button dropdown icon wrapper on mobile': '从移动端按钮下拉图标包装器中移除桌面样式',
    'Unhide the actions wrapper to show the buttons on mobile': '取消隐藏动作包装器以在移动端显示按钮',
    'Set the dropdown menu to full width on mobile': '在移动端将下拉菜单设置为全宽度',
    'Remove extra margin from the dropdown on mobile': '从移动端下拉菜单中移除额外边距',
    'Hide the login button inside the cloud dropdown on mobile': '在移动端的云端下拉菜单中隐藏登录按钮',
    'Remove the underline from button dropdown text': '从按钮下拉文本中移除下划线',
    'Duraldar CTA animation - reduced motion adjustments': 'Duraldar CTA动画 - 减少动画调整'
}

# 读取文件
try:
    with open(r'e:\平面综合案例\2025作品集\portfolio\view-source_https___www.anthropic.com.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 替换所有注释
    for en, zh in translations.items():
        content = content.replace(en, zh)
    
    # 保存为新文件
    with open(r'e:\平面综合案例\2025作品集\portfolio\view-source_https___www.anthropic.com_中文化.html', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print('注释翻译完成！已保存为 view-source_https___www.anthropic.com_中文化.html')
except Exception as e:
    print(f'发生错误: {e}')
