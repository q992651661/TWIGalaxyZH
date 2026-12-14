#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate TWZHTable.m (compile) + resources/zh-Hans.json (reference) from ZH dict."""
import json, os

ZH = {
    # ---------- 顶层菜单 ----------
    "Downloads": "下载",
    "Tweets": "推文",
    "Videos": "视频",
    "Chats": "聊天",
    "Stories": "故事",
    "Profile": "个人资料",
    "Privacy": "隐私",
    "Appearance": "外观",
    "Miscellaneous": "其他",
    "Language": "语言",
    "Translation": "翻译",
    "Liquid Glass": "液态玻璃",
    "Automation": "自动化",
    "About": "关于",
    "XPremium": "X Premium",
    "Privacy & XPremium": "隐私与 X Premium",
    "Privacy & Translation": "隐私与翻译",
    "Support densor": "支持 DeNsor",
    "Downloads & Displays": "下载与显示",
    "Credits": "贡献者",
    "Developer mode": "开发者模式",
    "Done": "完成",
    "Copy": "复制",
    "Copy All": "全部复制",
    "Copied!": "已复制！",
    "Cancel": "取消",
    "Test": "测试",
    "TESTING": "测试中",
    "Error": "错误",
    "Response": "返回结果",
    "English": "英语",
    "Class Not Found!": "未找到类！",

    # ---------- 顶层说明 ----------
    "Download media, avatars, and tweets as images in full quality.":
        "以原画质下载媒体、头像，并将推文保存为图片。",
    "Format view counts, timestamps, and filter verified content.":
        "自定义浏览量、时间显示格式，并筛选认证内容。",
    "Control zoom, playback, and interaction confirmations.":
        "控制缩放、播放以及互动确认。",
    "Manage follow and unfollow confirmations.":
        "管理关注与取消关注的确认提示。",
    "Read anonymously, hide typing indicators, and manage XChat.":
        "匿名阅读、隐藏“正在输入”状态，并管理 XChat。",
    "Lock chats, hide ads, and control what's visible in search.":
        "锁定聊天、隐藏广告，并控制搜索结果中显示的内容。",
    "Unlock video downloads and offline access.":
        "解锁视频下载与离线访问。",
    "Copy tools, quick share, and like/retweet automation.":
        "复制工具、快速分享以及点赞/转发自动化。",
    "Choose your language and view translation credits.":
        "选择语言并查看翻译贡献者。",
    "Select your preferred language": "选择你偏好的语言",
    "Language Changed": "语言已更改",
    "Requires an app restart to apply": "需要重启应用后生效",
    "Restart the app to apply changes.": "重启应用后生效。",
    "Restart the app to apply this change.": "重启应用后此更改生效。",
    "Tap to Play/Pause": "点击播放/暂停",
    "Tap a video to toggle playback": "点击视频切换播放状态",

    # ---------- 下载 ----------
    "Download Media": "下载媒体",
    "Download videos/photos in Full Quality": "以原画质下载视频/照片",
    "Download videos and photos in full quality": "以原画质下载视频和照片",
    "Download Avatar": "下载头像",
    "Download by long press on username": "长按用户名即可下载",
    "Download Photos in Comments": "下载评论中的照片",
    "Without watermark, Full quality": "无水印、原画质",
    "Download Stories": "下载故事",
    "Download Stories in Full Quality": "以原画质下载故事",
    "Download stickers in Comments": "下载评论中的贴纸",
    "Download Voice Messages": "下载语音消息",
    "Save voice notes as MP3/MP4": "将语音消息保存为 MP3/MP4",
    "Download Tweet as Image": "将推文保存为图片",
    "Save a tweet as an image": "把推文保存成一张图片",
    "Faster Image Downloads": "图片下载加速",
    "Long-press to save full quality": "长按保存原画质",
    "Upload Full HD": "上传全高清",
    "Upload video in full HD": "以全高清上传视频",

    # ---------- 个人资料 ----------
    "Profile Likes & Posts": "主页点赞与帖子数",
    "Show likes and post count on profiles": "在主页显示点赞数与帖子数",
    "Exact Follower Count": "精确粉丝数",
    "Show the real follower number": "显示真实粉丝数量",
    "Follow Confirmation": "关注确认",
    "Alert Confirmation Before Following": "关注前显示确认提示",
    "Unfollow Confirmation": "取消关注确认",
    "Customize your profile experience": "自定义主页体验",
    "Follow Status": "关注状态",
    "Green username if they follow you": "对方关注你时用户名显示为绿色",
    "Faster Profile Share": "快速分享主页",
    "Share taps instantly copy the link": "点击分享立即复制链接",
    "Visit Profiles Privately": "无痕访问主页",
    "View profiles without notifying the user": "查看主页时不通知对方",
    "Display the flag": "显示国旗",
    "Show flag instead of name": "用国旗代替姓名显示",
    "Display the username": "显示用户名",
    "Show username instead of name": "用用户名代替姓名显示",
    "Logs of Users": "访客记录",
    "See who viewed your profile": "查看谁访问了你的主页",
    "Display the users who visited your profile even if they blocked you":
        "显示访问过你主页的用户（即使对方屏蔽了你）",
    "No visitors cached yet": "暂无访客记录",
    "Unlimited Accounts": "无限账号",
    "Remove the limit on logged-in accounts": "解除已登录账号的数量限制",

    # ---------- 故事 ----------
    "Story Gradient": "故事渐变边框",
    "Enable Story Gradient": "启用故事渐变",
    "Enable gradient story borders": "启用故事渐变边框",
    "Gradient Styles": "渐变样式",
    "Choose your preferred story gradient style": "选择你喜欢的故事渐变样式",
    "Choose Gradient Style": "选择渐变样式",
    "Select a gradient style for your stories": "为你的故事选择渐变样式",
    "Story View Count": "故事浏览量",
    "Show the number of views on stories": "显示故事的观看次数",
    "Customize your story experience": "自定义故事体验",
    "Watch Stories Anonymously": "匿名观看故事",
    "Watch Stories without marking them": "观看故事不留下已读记录",
    "VibeTok (Default)": "VibeTok（默认）",
    "Green Gradient": "绿色渐变",
    "Blue Gradient": "蓝色渐变",
    "Pink Gradient": "粉色渐变",

    # ---------- 聊天 ----------
    "Read Chats Anonymously": "匿名阅读聊天",
    "Read chats without marking them as read": "阅读聊天时不显示已读",
    "Ghost Typing": "隐身输入",
    "Type without showing typing...": "输入时不显示“正在输入…”",
    "Video to Voice Message": "视频转语音消息",
    "Upload video as voice message": "将视频作为语音消息上传",
    "Undo Deleted Messages": "撤销删除消息",
    "Undo when you delete a message from you": "删除自己发送的消息后可撤销",
    "Keep Deleted Messages": "保留已删除消息",
    "Keep deleted messages in chat": "已删除的消息仍保留在聊天中",
    "Delete Message Confirmation": "删除消息确认",
    "Show confirmation before deleting": "删除前显示确认提示",
    "Customize your chat experience": "自定义聊天体验",
    "Control how messages behave": "控制消息的行为",
    "Lock Chats": "锁定聊天",
    "Authenticate to view chats": "查看聊天需进行身份验证",
    "Authenticate to unlock chats.": "进行身份验证以解锁聊天。",
    "Lock Favorites": "锁定收藏",
    "Authenticate to view favorites": "查看收藏需进行身份验证",
    "Lock and protect your app": "锁定并保护你的应用",
    "Show Edited Count": "显示编辑次数",
    "Display edit count in chats": "在聊天中显示编辑次数",
    "XChat": "XChat",
    "Enable XChat": "启用 XChat",
    "Show or hide XChat": "显示或隐藏 XChat",
    "XChat in DMs Tab": "私信页中的 XChat",
    "Open XChat directly from the DM tab": "从私信标签直接打开 XChat",

    # ---------- 视频 ----------
    "Keep Progress Bar Visible": "始终显示进度条",
    "Always show the video progress bar": "始终显示视频进度条",
    "Format Views": "格式化浏览量",
    "View count formatting": "浏览量显示格式",
    "Like Confirmation": "点赞确认",
    "Alert Confirmation before liking videos": "点赞视频前显示确认提示",
    "Repost Date": "转发日期",
    "Show full repost date": "显示完整的转发日期",
    "Customize your video experience": "自定义视频体验",
    "Smooth Zoom": "平滑缩放",
    "Makes zooming into images smoother": "让图片缩放更顺滑",
    "Disable Double-Tap": "禁用双击",
    "Turn off double-tap on videos": "关闭视频的双击操作",
    "Disable Long-Press": "禁用长按",
    "Turn off long-press on videos": "关闭视频的长按操作",
    "Background Playback": "后台播放",
    "Keep video playing in the background": "保持视频在后台播放",
    "Retweet Confirmation": "转发确认",
    "Alert Confirmation before retweeting": "转发前显示确认提示",
    "Save Confirmation": "保存确认",
    "Alert Confirmation before saving tweets": "保存推文前显示确认提示",
    "Reaction Confirmation": "互动确认",
    "Double-tap to confirm a like": "双击确认点赞",
    "Video": "视频",

    # ---------- 推文 ----------
    "Full Timestamp": "完整时间戳",
    "Show the complete date and time": "显示完整的日期和时间",
    "Verified Tweets Only": "仅显示认证推文",
    "Only show tweets from verified accounts": "仅显示认证账号发布的推文",
    "Fake Verified Badge": "模拟认证标识",
    "Show a verified badge on tweets": "在推文上显示认证标识",
    "Embed Media": "内嵌媒体",
    "Embed photos/videos inline": "直接在推文中显示照片/视频",
    "Text Filter": "文本过滤",
    "Only show tweets containing this exact text": "仅显示包含指定文字的推文",
    "Enable Text Filter": "启用文本过滤",
    "Only show tweets that contain the text below": "仅显示包含下方文字的推文",
    "Text : ": "文字：",
    "Text :": "文字：",
    "Engagement Filter": "互动过滤",
    "Hide tweets under the like count below": "隐藏点赞数低于以下数值的推文",
    "Enable Minimum Likes": "启用最低点赞数",
    "Only show tweets with at least this many likes": "仅显示点赞数达到该值的推文",
    "Minimum Like Count": "最低点赞数",
    "Media Filter": "媒体过滤",
    "Hide Photo Tweets": "隐藏图片推文",
    "Hide tweets that contain photos": "隐藏包含照片的推文",
    "Hide Video Tweets": "隐藏视频推文",
    "Hide tweets that contain playable video": "隐藏包含可播放视频的推文",
    "Username Blocklist": "用户名黑名单",
    "Comma-separated usernames, e.g. user1, user2": "以逗号分隔用户名，例如 user1, user2",
    "Enable Blocklist": "启用黑名单",
    "Hide tweets from the usernames below": "隐藏以下用户名发布的推文",
    "Blocked Usernames": "屏蔽的用户名",
    "Hide Retweets": "隐藏转发",
    "Show original tweets only": "仅显示原创推文",
    "Hide Replies": "隐藏回复",
    "Hide replies on tweets": "隐藏推文下的回复",
    "Hide Link Cards": "隐藏链接卡片",
    "Hide link preview cards": "隐藏链接预览卡片",
    "Hide Subscribe Button": "隐藏订阅按钮",
    "Hide the Subscribe button on tweets": "隐藏推文上的订阅按钮",
    "Hide Username": "隐藏用户名",
    "Hide the author's username": "隐藏推文作者的用户名",
    "Hide Tweet Date": "隐藏推文日期",
    "Hide the tweet timestamp": "隐藏推文的时间戳",
    "Show User ID Instead": "改为显示用户 ID",
    "Replace username with user ID": "用用户 ID 代替用户名",
    "Hide Users in Search": "在搜索结果中隐藏用户",
    "Focus results on topics": "只显示话题类结果",
    "Hide Topics in Search": "在搜索结果中隐藏话题",
    "Focus results on users": "只显示用户类结果",
    "Disable Recent Searches": "禁用最近搜索",
    "Don't show search history": "不显示搜索历史",
    "Hide Ads": "隐藏广告",
    "Hide annoying ads": "隐藏烦人的广告",
    "Auto Clear History": "自动清除历史",
    "Clear search history on app open": "打开应用时清除搜索历史",

    # ---------- 其他 / 工具 ----------
    "Copy any text": "复制任意文本",
    "Long press to copy text like comments": "长按即可复制评论等文本",
    "Open Links": "打开评论中的链接",
    "Long-press to open links in comments": "长按在评论中打开链接",
    "Fast Logout": "快速退出登录",
    "Log out instantly without confirmation": "无需确认，立即退出登录",
    "Additional features and tools": "附加功能与工具",
    "Copy Bio": "复制简介",
    "Long-press to copy a bio": "长按复制个人简介",
    "Copy Author Info": "复制作者信息",
    "Long-press author to copy name & ID": "长按作者复制名称与 ID",
    "Slideshow Actions": "幻灯片操作",
    "Save, copy info & share from 'more'": "在“更多”中保存、复制信息和分享",
    "Use with care": "请谨慎使用",
    "Auto-Like on Retweet": "转发时自动点赞",
    "Like a tweet when you retweet it": "转发推文时自动点赞",
    "Auto-Retweet on Like": "点赞时自动转发",
    "Retweet a tweet when you like it": "点赞推文时自动转发",
    "Auto-Unlike After Time": "定时取消点赞",
    "Unlike a tweet after N minutes": "N 分钟后自动取消点赞",
    "Customize the look and feel": "自定义外观与操作手感",
    "Change the color of your keyboard": "更改键盘颜色",
    "Enable oled mode": "启用 OLED 模式",
    "Make your keyboard dark mode": "让键盘使用深色",
    "Custom color": "自定义颜色",
    "Delete color": "删除颜色",

    # ---------- 液态玻璃 ----------
    "Enable Liquid Glass UI effects": "启用液态玻璃界面效果",
    "Buttons & Menus": "按钮与菜单",
    "Liquid Glass for buttons, menus, panels": "为按钮、菜单和面板启用液态玻璃",
    "Toasts & Notices": "提示条与通知",
    "Liquid Glass for toasts, banners, notices": "为提示条、横幅和通知启用液态玻璃",
    "Modals & Sheets": "弹窗与浮层",
    "Liquid Glass for modals , sheets, dialogs": "为弹窗、浮层和对话框启用液态玻璃",

    # ---------- 关于 ----------
    "iOS version": "iOS 版本",
    "Device": "设备",
    "X version": "X 版本",
    "Galaxy version": "Galaxy 版本",
    "IGOledTheme is a part of IGFormat project and is open source made by DeNsor , source code available on my github":
        "IGOledTheme 是 IGFormat 项目的开源组成部分，由 DeNsor 开发，源码可在其 GitHub 获取",
    "IGOledTheme Github": "IGOledTheme 源码（GitHub）",
    "IGFormat for instagram": "IGFormat（Instagram 增强）",

    # ---------- 邮箱检测 ----------
    "Email Checker": "邮箱检测",
    "Enter email to check availability": "输入邮箱以检测是否可用",
    "Enter email address": "输入邮箱地址",
    "Check": "检测",
    "Checking...": "检测中…",
    "Please wait while we check the email availability": "正在检测该邮箱是否可用，请稍候",
    "Please enter a valid email address": "请输入有效的邮箱地址",
    "Available!": "可用！",
    "Available": "可用",
    "Taken": "已被占用",
    "Email has already been taken.": "该邮箱已被占用。",
    "Email not taken: %@": "邮箱未被占用：%@",
    "Email taken: %@": "邮箱已被占用：%@",
    "Rate Limited": "已被限流",
    "Too many requests. Please wait %ld minutes before trying again.":
        "请求过多，请等待 %ld 分钟后再试。",
    "You've made too many requests. Please wait 2 minutes before trying again to avoid being blocked by the server.":
        "请求过于频繁，请等待 2 分钟后再试，以免被服务器封禁。",
    "No data received": "未收到数据",
    "JSON parsing error: %@": "JSON 解析错误：%@",
    "Error checking %@: %@": "检测 %@ 出错：%@",
    "%@ - %@": "%@ - %@",

    # ---------- 补充 ----------
    "Block Confirmation": "屏蔽确认",
    "Unlock XPremium": "解锁 X Premium",
    "Video downloads, offline access & more": "视频下载、离线访问等更多功能",
    "Meow": "喵",
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def objc_escape(s):
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


def main():
    table = {}
    extra_path = os.path.join(ROOT, 'resources', 'extra.json')
    if os.path.exists(extra_path):
        with open(extra_path, encoding='utf-8') as f:
            try:
                table.update(json.load(f))
            except Exception:
                pass
    table.update(ZH)                      # 本仓库译文优先
    items = sorted(table.items(), key=lambda kv: kv[0])

    os.makedirs(os.path.join(ROOT, 'resources'), exist_ok=True)
    with open(os.path.join(ROOT, 'resources', 'zh-Hans.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(items), f, ensure_ascii=False, indent=1, sort_keys=True)

    lines = ['// Auto-generated by tools/mk_table.py — do not edit by hand.',
             '// 中文汉化表：TWiGalaxy (com.den.twigalaxy) 设置面板',
             '#import <Foundation/Foundation.h>',
             '',
             'NSDictionary<NSString *, NSString *> *TWZHTable(void) {',
             '    static NSDictionary *t;',
             '    static dispatch_once_t once;',
             '    dispatch_once(&once, ^{',
             '        t = @{']
    for k, v in items:
        lines.append('            @"%s": @"%s",' % (objc_escape(k), objc_escape(v)))
    lines += ['        };', '    });', '    return t;', '}', '']
    with open(os.path.join(ROOT, 'TWZHTable.m'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print('entries:', len(items))


if __name__ == '__main__':
    main()
