# -*- coding: utf-8 -*-
# 汉化 GTA6SaveManager v4.3.0 界面：只改 ui_overlay.h 可见文案与字体。
import io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "native_asi", "ui_overlay.h")
text = io.open(p, encoding="utf-8").read()

pairs = []
def add(old, new, exp=1):
    pairs.append((old, new, exp))

# ---- 字体 ----
add('L"Segoe UI"', 'L"Microsoft YaHei UI"', 8)

# ---- 徽章 / 分类 ----
add('return {"MOD AUTO", "MOD AUTOSAVE", "Mod Autosave (Silent Background)",',
    'return {"模组自动", "模组自动存档", "模组自动存档（静默后台）",')
add('return {"GTA AUTO", "GTA AUTOSAVE", "GTA 6 Built-in Autosave",',
    'return {"游戏自动", "游戏自动存档", "GTA 6 内置自动存档",')
add('return {"PRE-SWAP", "PRE-SWAP BACKUP", "Automatic Pre-Swap Backup",',
    'return {"换档备份", "换档前备份", "自动换档前备份",')
add('return {"MANUAL", "MANUAL SAVE", "Manual Save / Snapshot",',
    'return {"手动", "手动存档", "手动存档 / 快照",')

# ---- 日期 / 时长 ----
add('if (iso.size() < 16) return iso.empty() ? "Recent" : iso;',
    'if (iso.size() < 16) return iso.empty() ? "最近" : iso;')
add('"Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"',
    '"1月","2月","3月","4月","5月","6月","7月","8月","9月","10月","11月","12月"')
add('std::snprintf(buf, sizeof(buf), "%s %d, %s", kMonths[mo - 1], dy, hm.c_str());',
    'std::snprintf(buf, sizeof(buf), "%s%d日 %s", kMonths[mo - 1], dy, hm.c_str());')
add('if (h > 0) std::snprintf(buf, sizeof(buf), "%lldh %02lldm", (long long)h, (long long)m);',
    'if (h > 0) std::snprintf(buf, sizeof(buf), "%lld小时%02lld分", (long long)h, (long long)m);')
add('else std::snprintf(buf, sizeof(buf), "%lldm", (long long)std::max<int64_t>(1, m));',
    'else std::snprintf(buf, sizeof(buf), "%lld分钟", (long long)std::max<int64_t>(1, m));')

# ---- 热键 toast ----
add('ShowToast(s.autosave_enabled ? "Silent Autosave paused" : "Silent Autosave enabled",',
    'ShowToast(s.autosave_enabled ? "静默自动存档已暂停" : "静默自动存档已开启",')

# ---- 窗口标题 ----
add('L"GTA 6 Save Manager v4.3.0",', 'L"GTA 6 存档管理器 v4.3.0",')

# ---- 顶栏 ----
add('DrawTextUtf8(hdc, "Save Manager", {lx, 12, lx + 140, 36}, T_PRIMARY, f_title_);',
    'DrawTextUtf8(hdc, "存档管理器", {lx, 12, lx + 140, 36}, T_PRIMARY, f_title_);')
add('"Saves",    "Browse your saves, view mission details, and load or compare."',
    '"存档",    "浏览存档、查看任务详情，并加载或对比。"')
add('"Autosave", "Configure silent background autosaving without pausing GTA 6."',
    '"自动存档", "配置静默后台自动存档，不暂停 GTA 6。"')
add('"History",  "View your story progression timeline and recover deleted saves."',
    '"历史",  "查看剧情进度时间线并恢复已删除的存档。"')
add('"Settings", "Manage folders, hotkeys, integrity checks, and mission artwork."',
    '"设置", "管理目录、热键、完整性校验与任务插画。"')
add('"hide", "×", "Close overlay (" + mgr_.GetToggleHotkey() + " / Esc)"',
    '"hide", "×", "关闭界面（" + mgr_.GetToggleHotkey() + " / Esc）"')
add('"snapshot", "+ Save Now",', '"snapshot", "+ 立即保存",')
add('"Snapshot your current GTA 6 save immediately.",', '"立即为当前 GTA 6 存档创建快照。",')
add('"undo_load", "Undo Load",', '"undo_load", "撤销读取",')
add('"Restore your previous live save from before your last Load.",', '"恢复到上次读取前的实时存档。",')
add('st.autosave_enabled ? "Auto ON" : "Auto OFF",', 'st.autosave_enabled ? "自动 开" : "自动 关",')
add('auto_unbound ? "Quick-toggle silent background autosaving."',
    'auto_unbound ? "快速开关静默后台自动存档。"')
add('("Quick-toggle silent background autosaving (" + auto_hk + ").")',
    '("快速开关静默后台自动存档（" + auto_hk + "）。")')
add('mgr_.GetToggleHotkey() + " or LB + Down to toggle  •  " +',
    'mgr_.GetToggleHotkey() + " 或 LB + 下方向键切换  •  " +')
add('(auto_unbound ? "Autosave hotkey unbound"', '(auto_unbound ? "自动存档热键未绑定"')
add(': (auto_hk + " toggles Silent Autosave"))));',
    ': (auto_hk + " 切换静默自动存档"))));')

# ---- 存档页：筛选与列表 ----
add('{"All",       "All",      "Show all archived saves.", 42, false,',
    '{"All",       "全部",     "显示全部已归档存档。", 42, false,')
add('{"Favorites", "★ Fav",    "Show only protected ★ Favorite saves.", 62, false,',
    '{"Favorites", "★ 收藏",   "仅显示受保护的 ★ 收藏存档。", 62, false,')
add('{"Manual",    "Manual",   "Show only Manual saves & Pre-Swap backups.", 76, true,',
    '{"Manual",    "手动",     "仅显示手动存档与换档前备份。", 76, true,')
add('{"GtaAuto",   "GTA Auto", "Show only GTA 6\'s built-in autosaves.", 88, true,',
    '{"GtaAuto",   "游戏自动", "仅显示 GTA 6 内置自动存档。", 88, true,')
add('{"ModAuto",   "Mod Auto", "Show only silent autosaves created by Save Manager.", 90, true,',
    '{"ModAuto",   "模组自动", "仅显示存档管理器创建的静默自动存档。", 90, true,')
add('''        DrawPillBtn(g, hdc, {left.right - 32, left.top, left.right, left.top + 30},
                    "sync_now", "↻", "Check live GTA 6 saves for new entries.",''',
    '''        DrawPillBtn(g, hdc, {left.right - 44, left.top, left.right, left.top + 30},
                    "sync_now", "刷新", "检查 GTA 6 实时存档中的新条目。",''')
add('"No saves here yet"', '"这里还没有存档"')
add('"Click \'+ Save Now\' or save in-game and it will appear automatically."',
    '"点击“+ 立即保存”或在游戏内存档，存档会自动出现在这里。"')
add('"Select \\"" + r.display_name + "\\" to inspect or load."',
    '"选择“" + r.display_name + "”以查看或加载。"')

# ---- 右侧详情 ----
add('"Select a save on the left"', '"在左侧选择一个存档"')
add('"Your mission art, in-game capture, stats, and Leonida atmosphere appear here."',
    '"任务插画、游戏内截图、数据统计与雷奥奈达氛围会显示在这里。"')
add('verified ? "✓ Verified" : "! Check"', 'verified ? "✓ 已校验" : "! 需检查"')
add('DrawTextUtf8(hdc, "★ Protected", favPill', 'DrawTextUtf8(hdc, "★ 已保护", favPill')
add('DrawTextUtf8(hdc, "Saved " + FriendlyDate(rec.archived_at),',
    'DrawTextUtf8(hdc, "保存于 " + FriendlyDate(rec.archived_at),')
add('"⤢ Expand"', '"展开"', 2)
add('"MISSION ART",', '"任务插画",')
add('"No official mission art",', '"暂无官方任务插画",')
add('"Use Save Metadata -> Set Mission Art...",', '"在“存档详情”->“设置任务插画...”中设置",')
add('"Click to expand full-size Official Mission Artwork with caption.");',
    '"点击展开带说明的完整官方任务插画。");')
add('"IN-GAME CAPTURE",', '"游戏内截图",', 1)
add('"Captured live  •  " + FriendlyDate(rec.archived_at),', '"实时捕获  •  " + FriendlyDate(rec.archived_at),')
add('"No in-game capture for this save",', '"该存档暂无游戏内截图",')
add('"Auto-captured when saving during live gameplay",', '"实时游玩中保存时自动捕获",')
add('"Click to expand full-size In-Game Capture screenshot with caption.");',
    '"点击展开带说明的完整游戏内截图。");')
add('"load_sel", "Load Save",', '"load_sel", "加载存档",')
add('"Loads this save into GTA 6 (automatically backs up your current live save first).",',
    '"将此存档加载到 GTA 6（会先自动备份当前实时存档）。",')
add('rec.is_favorite ? "★ Favorited" : "☆ Favorite",', 'rec.is_favorite ? "★ 已收藏" : "☆ 收藏",')
add('"Pin to top and lock against deletion or autosave rotation.",',
    '"置顶并锁定，防止被删除或自动轮换清除。",')
add('compare_id_ == rec.id ? "Comparing" : "Compare",', 'compare_id_ == rec.id ? "对比中" : "对比",')
add('"Pin this save, then click another save to see the differences.",',
    '"固定此存档，再点击另一个存档查看差异。",')
add('"del_sel", "Delete",', '"del_sel", "删除",')
add('"Move to History -> Deleted Saves (recoverable anytime).",',
    '"移至“历史”->“已删除存档”（可随时恢复）。",')
add('show_metadata_ ? "Overview ▴" : "Save Metadata ▾",', 'show_metadata_ ? "概览 ▴" : "存档详情 ▾",')
add('"Show or hide technical metadata (SHA-256 hash, save slot, coordinates, file size).",',
    '"显示或隐藏技术元数据（SHA-256 哈希、存档槽位、坐标、文件大小）。",')
add('std::string moneySub = "Total balance";', 'std::string moneySub = "总余额";')
add('moneySub = "Pocket " + asav::FormatMoney(rec.info.money_pocket) +',
    'moneySub = "现金 " + asav::FormatMoney(rec.info.money_pocket) +')
add('"  •  Bank " + asav::FormatMoney(rec.info.money_bank);',
    '"  •  银行 " + asav::FormatMoney(rec.info.money_bank);')
add('draw_stat3(rx, ry, w3, "MONEY",', 'draw_stat3(rx, ry, w3, "金钱",')
add('"Unavailable"', '"不可用"', 4)
add('rec.info.wanted_status.empty() ? "Free Roam" : rec.info.wanted_status;',
    'rec.info.wanted_status.empty() ? "自由漫游" : rec.info.wanted_status;')
add('draw_stat3(rx + w3 + gap3, ry, w3, "PLAYTIME",', 'draw_stat3(rx + w3 + gap3, ry, w3, "游玩时间",')
add('? "No vehicles"', '? "无车辆"')
add('(std::to_string(rec.info.garage_vehicles.size()) + " Vehicles");',
    '(std::to_string(rec.info.garage_vehicles.size()) + " 辆车");')
add('rec.info.outfit_loadout.empty() ? "Wardrobe synced" : rec.info.outfit_loadout;',
    'rec.info.outfit_loadout.empty() ? "服装已同步" : rec.info.outfit_loadout;')
add('draw_stat3(rx + (w3 + gap3) * 2, ry, rw - (w3 + gap3) * 2, "GARAGE & OUTFITS",',
    'draw_stat3(rx + (w3 + gap3) * 2, ry, rw - (w3 + gap3) * 2, "车库与服装",')
add('DrawTextUtf8(hdc, "Garage:  " + vehs,', 'DrawTextUtf8(hdc, "车库：" + vehs,')
add('DrawTextUtf8(hdc, "Comparing against \\"" + cmp.display_name + "\\" (" + FriendlyDate(cmp.archived_at) + ")",',
    'DrawTextUtf8(hdc, "对比基准：“" + cmp.display_name + "”（" + FriendlyDate(cmp.archived_at) + "）",')
add('"Progress %+.2f%%    •    Money %s    •    Playtime %+lldm",',
    '"进度 %+.2f%%    •    金钱 %s    •    游玩时间 %+lldm 分钟",')
add('DrawTextUtf8(hdc, "LOCATION  •  TIME  •  WEATHER", ltag', 'DrawTextUtf8(hdc, "地点  •  时间  •  天气", ltag')
add('? "Clear / Dynamic" : rec.info.in_game_weather;', '? "晴朗 / 动态" : rec.info.in_game_weather;', 2)
add('(mgr_.IsViseInstalled() ? "Captured live on next save" : "Leonida dynamic weather")',
    '(mgr_.IsViseInstalled() ? "下次保存时实时捕获" : "雷奥奈达动态天气")')
add(': "Recorded live in-game";', ': "游戏内实时记录";')
add('DrawTextUtf8(hdc, "LOCATION", {locRc.left + 16,', 'DrawTextUtf8(hdc, "地点", {locRc.left + 16,')
add('coords.empty() ? "State of Leonida" : ("Coords " + coords),',
    'coords.empty() ? "雷奥奈达州" : ("坐标 " + coords),')
add('DrawTextUtf8(hdc, "IN-GAME TIME", {c2x,', 'DrawTextUtf8(hdc, "游戏内时间", {c2x,')
add('DrawTextUtf8(hdc, "WEATHER", {c3x,', 'DrawTextUtf8(hdc, "天气", {c3x,')
add('"Click to expand full Leonida Region Backdrop with Location, Time & Weather details."});',
    '"点击展开完整雷奥奈达区域背景及地点、时间与天气详情。"});')
add('? "Active Save" : ls.info.chapter_or_mission;', '? "当前存档" : ls.info.chapter_or_mission;')
add('"Live in GTA 6: %s (%.1f%%)  •  %s",', '"GTA 6 实时存档：%s (%.1f%%)  •  %s",')
add('ls.is_archived ? "Backed up" : "New save ready");', 'ls.is_archived ? "已备份" : "新存档就绪");')

# ---- 元数据抽屉 ----
add('meta_row("Save Type:",', 'meta_row("存档类型：",')
add('meta_row("SHA-256 Integrity:",', 'meta_row("SHA-256 完整性：",')
add('meta_row("Format & Slot:",', 'meta_row("格式与槽位：",')
add('meta_row("Mission Progress ID:",', 'meta_row("任务进度 ID：",')
add('meta_row("Storage Size:",', 'meta_row("存储大小：",')
add('savemgr::FormatBytes(rec.file_size) + " archived  •  " +',
    'savemgr::FormatBytes(rec.file_size) + " 已归档  •  " +')
add('savemgr::FormatBytes(rec.info.uncompressed_size) + " uncompressed");',
    'savemgr::FormatBytes(rec.info.uncompressed_size) + " 未压缩");')
add('meta_row("Saved (UTC):",', 'meta_row("保存时间 (UTC)：",')
add('meta_row("Exact Coordinates:",', 'meta_row("精确坐标：",')
add('meta_row("In-Game Time / Weather:",', 'meta_row("游戏内时间 / 天气：",')
add('? "Dynamic" : rec.info.in_game_weather));', '? "动态" : rec.info.in_game_weather));')
add('meta_row("Mission Art:",', 'meta_row("任务插画：",')
add('meta_row("In-Game Capture:",', 'meta_row("游戏内截图：",')
add('? split.live_capture_path.filename().string()\n                                             : "None for this save");',
    '? split.live_capture_path.filename().string()\n                                             : "此存档无");')
add('meta_row("Total Kills:",', 'meta_row("总击杀：",')
add('meta_row("Notes:",', 'meta_row("备注：",')
add('"open_arch", "Archive Folder",', '"open_arch", "归档目录",')
add('"Open the verified archive storage folder in Windows Explorer.",',
    '"在资源管理器中打开已校验的归档目录。",')
add('"pick_mission_art", "Set Mission Art...",', '"pick_mission_art", "设置任务插画...",')
add('"Assign a custom JPG/PNG image to all saves for \\"" + rec.display_name + "\\"."',
    '"为“" + rec.display_name + "”的所有存档指定自定义 JPG/PNG 图片。"')
add('"open_art", "Mission Art Folder",\n                        "Open mission_art folder to manage custom mission images.",',
    '"open_art", "任务插画目录",\n                        "打开 mission_art 文件夹管理自定义任务图片。",')

# ---- 大图预览 Lightbox ----
add('"Click outside or press Esc to minimize preview."', '"点击外部或按 Esc 收起预览。"')
add('const char* pillLbl = "OFFICIAL MISSION ART";', 'const char* pillLbl = "官方任务插画";')
add('pillLbl = "IN-GAME CAPTURE";', 'pillLbl = "游戏内截图";')
add('pillLbl = "LEONIDA REGION BACKDROP";', 'pillLbl = "雷奥奈达区域背景";')
add('"close_lightbox", "− Minimize",', '"close_lightbox", "收起",')
add('"Return to Save Manager (Esc).",', '"返回存档管理器 (Esc)。",')
add('"expand_location_art", "Location Art",', '"expand_location_art", "地点背景",')
add('"View Leonida Region, Time & Weather backdrop.",', '"查看雷奥奈达区域、时间与天气背景。",')
add('"expand_live_cap", "In-Game Cap",', '"expand_live_cap", "游戏截图",')
add('"View full-size captured in-game screenshot.",', '"查看完整游戏内截图。",')
add('"expand_mission_art", "Mission Art",', '"expand_mission_art", "任务插画",')
add('"View full-size Official GTA 6 Mission Artwork.",', '"查看完整官方 GTA 6 任务插画。",')
add('"Mission artwork unavailable for this save."', '"此存档暂无任务插画。"')
add('"No in-game capture available for this save."', '"此存档暂无游戏内截图。"')
add('capTitle = split.mission_art_source + "  —  " + rec.display_name + " (" + pctStr + " story completion)";',
    'capTitle = split.mission_art_source + "  —  " + rec.display_name + "（剧情完成度 " + pctStr + "）";')
add('''            capSub = "What's shown: Official Rockstar GTA 6 mission still read directly from your local ttdb_ui.ttpf texture store  •  Saved " +
                     FriendlyDate(rec.archived_at) + " in " + regName;''',
    '''            capSub = "说明：直接从本地 ttdb_ui.ttpf 纹理库读取的 Rockstar 官方 GTA 6 任务画面  •  保存于 " +
                     FriendlyDate(rec.archived_at) + "  地点：" + regName;''')
add('capTitle = "Live In-Game Capture  —  " + rec.display_name + " (" + FriendlyDate(rec.archived_at) + ")";',
    'capTitle = "游戏内实时截图  —  " + rec.display_name + "（" + FriendlyDate(rec.archived_at) + "）";')
add('''            capSub = "What's shown: Exact gameplay frame captured when this save was archived  •  " + regName +
                     (rec.info.in_game_clock.empty() ? "" : ("  •  In-game time " + mission_art::FormatClock12h(rec.info.in_game_clock))) +''',
    '''            capSub = "说明：归档此存档时捕获的精确游戏画面  •  " + regName +
                     (rec.info.in_game_clock.empty() ? "" : ("  •  游戏内时间 " + mission_art::FormatClock12h(rec.info.in_game_clock))) +''')
add('? "Unknown time"', '? "未知时间"')
add('capTitle = regName + "  —  Leonida Region & Atmosphere Preview";',
    'capTitle = regName + "  —  雷奥奈达区域与氛围预览";')
add('''            capSub = "What's shown: Stylized " + regName + " backdrop matched to save time & weather  •  Time: " + tDisp +
                     (rec.info.in_game_date.empty() ? "" : (", " + rec.info.in_game_date)) +
                     "  •  Weather: " + wDisp +
                     (coords.empty() ? "" : ("  •  Coords: " + coords));''',
    '''            capSub = "说明：风格化的 " + regName + " 区域背景，匹配存档时间与天气  •  时间：" + tDisp +
                     (rec.info.in_game_date.empty() ? "" : ("，" + rec.info.in_game_date)) +
                     "  •  天气：" + wDisp +
                     (coords.empty() ? "" : ("  •  坐标：" + coords));''')
add('"Esc or Minimize to return"', '"按 Esc 或“收起”返回"')

# ---- 自动存档页 ----
add('"Silent Background Autosave"', '"静默后台自动存档"')
add('"Saves quietly in the background without pausing GTA 6 — works while driving or in combat."',
    '"在后台安静保存，完全不暂停 GTA 6 —— 驾驶或战斗时也能工作。"')
add('auto_unbound ? "Turn silent timed autosaving ON or OFF."',
    'auto_unbound ? "开启或关闭定时静默自动存档。"')
add('("Turn silent timed autosaving ON or OFF (" + auto_hk + ").")',
    '("开启或关闭定时静默自动存档（" + auto_hk + "）。")')
add('DrawTextUtf8(hdc, "Save every",', 'DrawTextUtf8(hdc, "保存间隔",')
add('std::string curIntLbl = "Current: " + savemgr::FormatIntervalLabel(st.autosave_interval_min);',
    'std::string curIntLbl = "当前：" + savemgr::FormatIntervalLabel(st.autosave_interval_min);')
add('{-15, "-15m", 46, "Decrease autosave interval by 15 minutes."},',
    '{-15, "-15分", 46, "自动存档间隔减少 15 分钟。"},')
add('{-1,  "-1m",  40, "Decrease autosave interval by 1 minute."},',
    '{-1,  "-1分",  40, "自动存档间隔减少 1 分钟。"},')
add('{1,   "+1m",  40, "Increase autosave interval by 1 minute."},',
    '{1,   "+1分",  40, "自动存档间隔增加 1 分钟。"},')
add('{15,  "+15m", 46, "Increase autosave interval by 15 minutes."},',
    '{15,  "+15分", 46, "自动存档间隔增加 15 分钟。"},')
add('{60,  "+1h",  40, "Increase autosave interval by 1 hour (or edit [autosave] interval_min in INI for up to 525,600 min)."},',
    '{60,  "+1时",  40, "自动存档间隔增加 1 小时（或在 INI 的 [autosave] interval_min 中编辑，最大 525,600 分钟）。"},')
add('std::string plbl = (m >= 60) ? (std::to_string(m / 60) + "h") : (std::to_string(m) + "m");',
    'std::string plbl = (m >= 60) ? (std::to_string(m / 60) + "时") : (std::to_string(m) + "分");')
add('"Trigger a silent autosave every " + savemgr::FormatIntervalLabel(m) + ".",',
    '"每隔 " + savemgr::FormatIntervalLabel(m) + " 触发一次静默自动存档。",')
add('(current_cap == 0 ? "Unlimited" : std::to_string(current_cap)) + " unlocked";',
    '(current_cap == 0 ? "不限" : std::to_string(current_cap)) + " 个未锁定";')
add('std::string lbl = (c == 0) ? "Unlimited" : std::to_string(c);',
    'std::string lbl = (c == 0) ? "不限" : std::to_string(c);')
add('? (std::string("Never auto-delete unlocked ") + kind_name + ".")',
    '? (std::string("永不自动删除未锁定的 ") + kind_name + "。")')
add('''                                      : ("Keep the newest " + std::to_string(c) + " unlocked " + kind_name +
                                         "; older ones & screenshots delete automatically.");''',
    '''                                      : ("仅保留最新 " + std::to_string(c) + " 个未锁定的 " + kind_name +
                                         "，更旧存档及截图自动删除。");''')
add('draw_cap_row("Mod Autosaves to keep", "macap_", "Mod Autosaves", st.mod_autosave_cap, counts.mod_auto);',
    'draw_cap_row("保留模组自动存档数", "macap_", "模组自动存档", st.mod_autosave_cap, counts.mod_auto);')
add('draw_cap_row("GTA 6 Autosaves to keep", "gcap_", "GTA 6 Autosaves", st.gta_autosave_cap, counts.gta_auto);',
    'draw_cap_row("保留 GTA 6 自动存档数", "gcap_", "GTA 6 自动存档", st.gta_autosave_cap, counts.gta_auto);')
add('? ("Next silent autosave in " + savemgr::FormatCountdown(rem))',
    '? ("距下次静默自动存档 " + savemgr::FormatCountdown(rem))')
add(': "Autosave is currently paused";', ': "自动存档当前已暂停";')
add('std::string capDesc = "Mod Auto: " + (st.mod_autosave_cap == 0 ? "∞" : std::to_string(st.mod_autosave_cap)) +',
    'std::string capDesc = "模组自动：" + (st.mod_autosave_cap == 0 ? "∞" : std::to_string(st.mod_autosave_cap)) +')
add('"  •  GTA Auto: " + (st.gta_autosave_cap == 0 ? "∞" : std::to_string(st.gta_autosave_cap)) +',
    '"  •  游戏自动：" + (st.gta_autosave_cap == 0 ? "∞" : std::to_string(st.gta_autosave_cap)) +')
add('"  •  Manual & Combined limits in Settings  •  ★ Favorites safe";',
    '"  •  手动与总上限在“设置”中  •  ★ 收藏始终安全";')
add('capDesc = "Status: " + stLine + "  •  " + capDesc;', 'capDesc = "状态：" + stLine + "  •  " + capDesc;')
add('"auto_now", "Save Now",', '"auto_now", "立即保存",')
add('"Trigger a silent background autosave right now.",', '"立即触发一次静默后台自动存档。",')
add('vise ? "VISE Silent Engine Active" : "Background Save Archiver Mode",',
    'vise ? "VISE 静默引擎已启用" : "后台存档归档模式",')
add('vise ? "Directly triggers GTA 6\'s built-in silent autosave on your timer with zero menu interruption."',
    'vise ? "直接按定时器触发 GTA 6 内置静默自动存档，不打断菜单操作。"')
add(': "Archives every game save automatically. Install VISE (option 4: None) for direct timed engine saves.",',
    ': "自动归档每次游戏存档。安装 VISE（选项 4: None）可启用直接定时引擎保存。",')

# ---- 历史页 ----
add('"Story Timeline", "Chronological view of your story progress & milestones.",',
    '"剧情时间线", "按时间顺序查看剧情进度与里程碑。",')
add('std::string delLbl = "Deleted Saves (" + std::to_string(bin_records_.size()) + ")";',
    'std::string delLbl = "已删除存档 (" + std::to_string(bin_records_.size()) + ")";')
add('"Soft-deleted saves kept safely recoverable (last 20 / 30 days).",',
    '"软删除的存档会安全保留（最近 20 个 / 30 天）。",')
add('"Empty Trash", "Permanently delete all items here along with their captured screenshots.",',
    '"清空回收站", "永久删除此处所有条目及其截图。",')
add('"Your story timeline will build automatically as you play and save.",',
    '"游玩并保存后，剧情时间线会自动生成。",')
add('"No deleted saves. Anything you delete stays recoverable here.",',
    '"没有已删除的存档。你删除的内容都会保留在这里以便恢复。",')
add('"Deleted " + FriendlyDate(r.deleted_at)', '"删除于 " + FriendlyDate(r.deleted_at)')
add('"Restore", "Move this save back to your Saves list.",',
    '"恢复", "将此存档移回存档列表。",')

# ---- 设置页：文件对话框 ----
add('ofn.lpstrFilter = L"Images (*.jpg;*.jpeg;*.png;*.bmp)\\0*.jpg;*.jpeg;*.png;*.bmp\\0All Files (*.*)\\0*.*\\0";',
    'ofn.lpstrFilter = L"图片 (*.jpg;*.jpeg;*.png;*.bmp)\\0*.jpg;*.jpeg;*.png;*.bmp\\0所有文件 (*.*)\\0*.*\\0";')
add('ofn.lpstrTitle = L"Choose Mission Artwork Image";', 'ofn.lpstrTitle = L"选择任务插画图片";')
add('"Folders & Game Runner"', '"目录与游戏运行器"')
add('"Detected: " + mgr_.RunnerName() + (mgr_.IsViseInstalled() ? " (VISE Active)" : ""),',
    '"检测到：" + mgr_.RunnerName() + (mgr_.IsViseInstalled() ? "（VISE 已启用）" : ""),')
add('DrawTextUtf8(hdc, "Save Folder",', 'DrawTextUtf8(hdc, "存档目录",')
add('mgr_.SaveRoot().empty() ? "Not detected" : mgr_.SaveRoot().string(),',
    'mgr_.SaveRoot().empty() ? "未检测到" : mgr_.SaveRoot().string(),')
add('"cfg_pick_saves", "Change",', '"cfg_pick_saves", "更改",')
add('"Pick a custom GTA 6 saves folder.",', '"选择自定义 GTA 6 存档目录。",')
add('"cfg_reset_saves", "Auto",', '"cfg_reset_saves", "自动",')
add('"Reset save folder to auto-detect.",', '"重置存档目录为自动检测。",')
add('"open_saves", "Open",', '"open_saves", "打开",')
add('"Open live GTA 6 saves folder in Explorer.",', '"在资源管理器中打开实时 GTA 6 存档目录。",')
add('DrawTextUtf8(hdc, "Runner Folder",', 'DrawTextUtf8(hdc, "运行器目录",')
add('mgr_.RunnerDir().empty() ? "Auto-detected" : mgr_.RunnerDir().string(),',
    'mgr_.RunnerDir().empty() ? "自动检测" : mgr_.RunnerDir().string(),')
add('"cfg_pick_runner", "Change",', '"cfg_pick_runner", "更改",')
add('"Pick your VODKA / LarpMoreBetter / VISE folder.",', '"选择 VODKA / LarpMoreBetter / VISE 目录。",')
add('"cfg_reset_runner", "Auto",', '"cfg_reset_runner", "自动",')
add('"Reset runner folder to auto-detect.",', '"重置运行器目录为自动检测。",')
add('DrawTextUtf8(hdc, "GTA 6 Game Art",', 'DrawTextUtf8(hdc, "GTA 6 游戏资源",')
add('ttdbP.empty() ? "Not found — click Change to point at your GTA 6 game folder" : ("✓ Official ttdb_ui.ttpf (" + ttdbP.parent_path().parent_path().parent_path().parent_path().string() + ")"),',
    'ttdbP.empty() ? "未找到 — 点击“更改”指向 GTA 6 游戏目录" : ("✓ 官方 ttdb_ui.ttpf (" + ttdbP.parent_path().parent_path().parent_path().parent_path().string() + ")"),')
add('"cfg_pick_game", "Change",', '"cfg_pick_game", "更改",')
add('"Pick your GTA 6 install folder (reads official mission artwork from data/ttdb/ui/ttdb_ui.ttpf).",',
    '"选择 GTA 6 安装目录（从 data/ttdb/ui/ttdb_ui.ttpf 读取官方任务插画）。",')
add('"cfg_reset_game", "Auto",', '"cfg_reset_game", "自动",')
add('"Auto-detect GTA 6 install folder for official mission artwork.",',
    '"自动检测 GTA 6 安装目录以获取官方任务插画。",')
add('"open_art", "Cache",', '"open_art", "缓存",')
add('"Open cached official & custom mission artwork folder.",', '"打开已缓存的官方与自定义任务插画目录。",')
add('"Official mission art is read directly from your local ttdb_ui.ttpf (zero game assets bundled) and cached in mission_art.",',
    '"官方任务插画直接读取自本地 ttdb_ui.ttpf（不捆绑任何游戏资源），并缓存到 mission_art。",')
add('"Hotkeys & Notifications"', '"热键与通知"')
add('"Tip: Switch from F2 if your runner uses F2 for cursor lock"',
    '"提示：如果运行器用 F2 锁定光标，请更换菜单热键"')
add('DrawTextUtf8(hdc, "Open Menu",', 'DrawTextUtf8(hdc, "打开菜单",')
add('std::string("Set menu hotkey to ") + k,', 'std::string("设置菜单热键为 ") + k,')
add('DrawTextUtf8(hdc, "Autosave", {x, hy,', 'DrawTextUtf8(hdc, "自动存档", {x, hy,')
add('std::string("hk_a_") + k, k, tip,', 'std::string("hk_a_") + k, is_unb ? "未绑定" : k, tip,')
add('"Disable the autosave toggle hotkey (use the menu toggle instead)."',
    '"禁用自动存档切换热键（改用菜单内的开关）。"')
add('(std::string("Set silent autosave toggle key to ") + k);',
    '(std::string("设置静默自动存档切换热键为 ") + k);')
add('DrawTextUtf8(hdc, "Toast Alerts",', 'DrawTextUtf8(hdc, "弹窗提醒",')
add('{savemgr::ToastLevel::Off, "toast_off", "Off", 64,\n             "Hide all popup toast notifications.",',
    '{savemgr::ToastLevel::Off, "toast_off", "关闭", 64,\n             "隐藏所有弹窗提醒。",')
add('{savemgr::ToastLevel::Error, "toast_errors", "Errors", 72,\n             "Show popup toasts only for critical errors (failed saves/loads).",',
    '{savemgr::ToastLevel::Error, "toast_errors", "仅错误", 72,\n             "仅对严重错误（保存/加载失败）显示弹窗。",')
add('{savemgr::ToastLevel::Warning, "toast_warnings", "Warnings", 84,\n             "Show popup toasts for warnings (skipped/fallback saves) and errors.",',
    '{savemgr::ToastLevel::Warning, "toast_warnings", "警告", 84,\n             "对警告（跳过/回退保存）和错误显示弹窗。",')
add('{savemgr::ToastLevel::Info, "toast_info", "Info", 64,\n             "Show all popup toasts: save confirmations, warnings, and errors.",',
    '{savemgr::ToastLevel::Info, "toast_info", "全部", 64,\n             "显示所有弹窗：保存确认、警告和错误。",')
add('const char* toast_desc = "All alerts shown (saves, warnings, and errors)";',
    'const char* toast_desc = "显示所有提醒（保存、警告与错误）";')
add('toast_desc = "All popup toast alerts disabled";', 'toast_desc = "所有弹窗提醒已禁用";')
add('toast_desc = "Only critical error alerts shown";', 'toast_desc = "仅显示严重错误提醒";')
add('toast_desc = "Warnings (skips/fallbacks) and errors shown";',
    'toast_desc = "显示警告（跳过/回退）与错误";')
add('"Storage Limits, Maintenance & Artwork"', '"存储上限、维护与插画"')
add('DrawTextUtf8(hdc, std::to_string(counts.total_active) + " saves (" +',
    'DrawTextUtf8(hdc, std::to_string(counts.total_active) + " 个存档（" +')
add('std::to_string(counts.protected_cnt) + " ★ protected)  •  " +',
    'std::to_string(counts.protected_cnt) + " ★ 已保护）  •  " +')
add('savemgr::FormatBytes(usage) + " on disk",', 'savemgr::FormatBytes(usage) + " 磁盘占用",')
add('std::string lbl = (mc == 0) ? "Unlimited" : std::to_string(mc);',
    'std::string lbl = (mc == 0) ? "不限" : std::to_string(mc);')
add('? (std::string("No limit on unlocked ") + kind_name + ".")',
    '? (std::string("不限制未锁定的 ") + kind_name + " 数量。")')
add('''                                      : ("Keep at most " + std::to_string(mc) + " unlocked " + kind_name +
                                         "; oldest & screenshots auto-delete (★ Favorites always safe).");''',
    '''                                      : ("最多保留 " + std::to_string(mc) + " 个未锁定的 " + kind_name +
                                         "；最旧的存档及截图会自动删除（★ 收藏始终安全）。");''')
add('(current_cap == 0 ? "Unlimited" : std::to_string(current_cap)) +',
    '(current_cap == 0 ? "不限" : std::to_string(current_cap)) +')
add('" unlocked" + (extra_note ? extra_note : "");', '" 个未锁定" + (extra_note ? extra_note : "");')
add('draw_limit_row("GTA 6 Autosaves", "gcap_", "GTA 6 built-in autosaves",',
    'draw_limit_row("GTA 6 自动存档", "gcap_", "GTA 6 内置自动存档",')
add('draw_limit_row("Mod Autosaves", "macap_", "Mod silent autosaves",',
    'draw_limit_row("模组自动存档", "macap_", "模组静默自动存档",')
add('draw_limit_row("Manual Saves", "mancap_", "manual saves (excludes Pre-Swap)",\n                       st.manual_save_cap, counts.manual, manual_lim_opts, 6, "  •  Pre-Swap kept for Undo");',
    'draw_limit_row("手动存档", "mancap_", "手动存档（不含换档前备份）",\n                       st.manual_save_cap, counts.manual, manual_lim_opts, 6, "  •  保留换档前备份用于撤销");')
add('draw_limit_row("Combined Total", "tcap_", "combined saves across all types",\n                       st.max_total_saves, counts.total_unlocked, total_lim_opts, 6, "  •  ★ Favorites always safe");',
    'draw_limit_row("总计上限", "tcap_", "所有类型合计存档",\n                       st.max_total_saves, counts.total_unlocked, total_lim_opts, 6, "  •  ★ 收藏始终安全");')
add('"hlth_verify", "Verify All Saves",', '"hlth_verify", "校验全部存档",')
add('"Re-verify SHA-256 checksums across all archived saves.",', '"重新校验所有已归档存档的 SHA-256 校验和。",')
add('"hlth_dedup", "Clean Duplicates",', '"hlth_dedup", "清理重复项",')
add('"Move identical unlocked duplicates to Deleted Saves (never touches Favorites).",',
    '"将完全相同的未锁定重复存档移至已删除（绝不动收藏）。",')
add('"hlth_reparse", "Refresh Save Info",', '"hlth_reparse", "刷新存档信息",')
add('"Re-read mission, money, location, and vehicle info across all saves.",',
    '"重新读取所有存档的任务、金钱、地点与车辆信息。",')
add('"open_arch", "Open Archives",', '"open_arch", "打开归档目录",')
add('"Open your archived saves folder in Windows Explorer.",', '"在资源管理器中打开归档存档目录。",')
add('"open_art", "Mission Art Folder",', '"open_art", "任务插画目录",')
add('"Open mission_art folder to view captured mission images or drop custom JPG/PNG art.",',
    '"打开 mission_art 文件夹查看捕获的任务图片或放入自定义 JPG/PNG。",')
add('"GTA 6 Enhanced Save Manager v4.3.0  •  Native C++20 Single-File .ASI  •  MIT Open Source  •  github.com/Observe-1/gta6-auto-n-save-manager",',
    '"GTA 6 增强存档管理器 v4.3.0  •  原生 C++20 单文件 .ASI  •  MIT 开源  •  github.com/Observe-1/gta6-auto-n-save-manager",')

# ---- 点击处理后的状态栏提示 ----
add('status_banner_ = "Saved mission artwork for \\"" + rec.display_name + "\\".";',
    'status_banner_ = "已为“" + rec.display_name + "”保存任务插画。";')
add('BrowseForFolder(hwnd_, L"Select your GTA 6 install folder (containing game\\\\data\\\\ttdb\\\\ui\\\\ttdb_ui.ttpf)");',
    'BrowseForFolder(hwnd_, L"选择 GTA 6 安装目录（包含 game\\\\data\\\\ttdb\\\\ui\\\\ttdb_ui.ttpf）");')
add('? "Official GTA 6 mission artwork enabled (ttdb_ui.ttpf found!)."',
    '? "官方 GTA 6 任务插画已启用（找到 ttdb_ui.ttpf！）"')
add(': "ttdb_ui.ttpf not found in that folder.";', ': "该目录中未找到 ttdb_ui.ttpf。";')
add('? "Auto-detected official GTA 6 mission artwork (ttdb_ui.ttpf)."',
    '? "已自动检测到官方 GTA 6 任务插画 (ttdb_ui.ttpf)。"')
add(': "GTA 6 game folder not auto-detected.";', ': "未自动检测到 GTA 6 游戏目录。";')
add('BrowseForFolder(hwnd_, L"Select your GTA 6 saves folder");', 'BrowseForFolder(hwnd_, L"选择 GTA 6 存档目录");')
add('status_banner_ = "Save folder updated.";', 'status_banner_ = "存档目录已更新。";')
add('status_banner_ = "Save folder reset to auto-detect (" + mgr_.SaveRootSource() + ").";',
    'status_banner_ = "存档目录已重置为自动检测（" + mgr_.SaveRootSource() + "）。";')
add('BrowseForFolder(hwnd_, L"Select your runner / VISE folder");', 'BrowseForFolder(hwnd_, L"选择运行器 / VISE 目录");')
add('status_banner_ = "Runner folder updated.";', 'status_banner_ = "运行器目录已更新。";')
add('status_banner_ = "Runner folder reset to auto-detect (" + mgr_.RunnerName() + ").";',
    'status_banner_ = "运行器目录已重置为自动检测（" + mgr_.RunnerName() + "）。";')
add('status_banner_ = "Open Menu hotkey set to " + k + ".";', 'status_banner_ = "菜单热键已设置为 " + k + "。";')
add('? "Autosave hotkey unbound."', '? "自动存档热键已解绑。"')
add(': ("Silent Autosave hotkey set to " + k + ".");', ': ("静默自动存档热键已设置为 " + k + "。");')
add('status_banner_ = "Toast notifications set to " + savemgr::ToastLevelLabel(lvl) + ".";',
    'status_banner_ = "弹窗提醒已设置为 " + savemgr::ToastLevelLabel(lvl) + "。";')
add('status_banner_ = n > 0 ? ("Synced " + std::to_string(n) + " new save(s).") : "All saves are up to date.";',
    'status_banner_ = n > 0 ? ("已同步 " + std::to_string(n) + " 个新存档。") : "所有存档均为最新。";')
add('? ("Synced " + std::to_string(synced) + " save(s) + requested fresh save via VISE (falls back to live snapshot if busy).")',
    '? ("已同步 " + std::to_string(synced) + " 个存档，并通过 VISE 请求新存档（忙时回退为实时快照）。")')
add(': "Requested fresh save via VISE (appears in menu automatically; falls back to live snapshot if paused/cooldown).";',
    ': "已通过 VISE 请求新存档（会自动出现在菜单中；暂停/冷却时回退为实时快照）。";')
add('int n = synced > 0 ? synced : mgr_.SyncLiveSaves(true, "Manual Snapshot");',
    'int n = synced > 0 ? synced : mgr_.SyncLiveSaves(true, "手动快照");')
add('status_banner_ = n > 0 ? "Snapshot saved & verified." : "No live save found to snapshot.";',
    'status_banner_ = n > 0 ? "快照已保存并校验。" : "未找到可制作快照的实时存档。";')
add('status_banner_ = s.autosave_enabled ? "Silent Autosave paused." : "Silent Autosave enabled.";',
    'status_banner_ = s.autosave_enabled ? "静默自动存档已暂停。" : "静默自动存档已开启。";')
add('? "Requested silent autosave via VISE (GTA 6 may skip if paused, mid-mission, or within ~2m of last autosave)."',
    '? "已通过 VISE 请求静默自动存档（暂停、任务中或距上次自动存档约 2 分钟内，GTA 6 可能跳过）。"')
add(': "Silent background snapshot archived.";', ': "静默后台快照已归档。";')
add('status_banner_ = "Autosave interval set to " + savemgr::FormatIntervalLabel(next) + ".";',
    'status_banner_ = "自动存档间隔已设置为 " + savemgr::FormatIntervalLabel(next) + "。";')
add('status_banner_ = "Autosave interval set to " + savemgr::FormatIntervalLabel(mins) + ".";',
    'status_banner_ = "自动存档间隔已设置为 " + savemgr::FormatIntervalLabel(mins) + "。";')
add('? "GTA 6 Autosave limit set to Unlimited."', '? "GTA 6 自动存档上限已设为不限。"')
add(''': ("Keeping last " + std::to_string(cap) + " GTA 6 autosaves" +
                                    (pruned > 0 ? (" (" + std::to_string(pruned) + " old save(s) & screenshots removed).") : "."));''',
    ''': ("仅保留最新 " + std::to_string(cap) + " 个 GTA 6 自动存档" +
                                    (pruned > 0 ? ("（" + std::to_string(pruned) + " 个旧存档及截图已移除）。") : "。"));''')
add('? "Mod Autosave limit set to Unlimited."', '? "模组自动存档上限已设为不限。"')
add(''': ("Keeping last " + std::to_string(cap) + " Mod autosaves" +
                                    (pruned > 0 ? (" (" + std::to_string(pruned) + " old save(s) & screenshots removed).") : "."));''',
    ''': ("仅保留最新 " + std::to_string(cap) + " 个模组自动存档" +
                                    (pruned > 0 ? ("（" + std::to_string(pruned) + " 个旧存档及截图已移除）。") : "。"));''')
add('? "Manual save limit set to Unlimited."', '? "手动存档上限已设为不限。"')
add(''': ("Keeping last " + std::to_string(cap) + " manual saves" +
                                    (pruned > 0 ? (" (" + std::to_string(pruned) + " old save(s) & screenshots removed).") : "."));''',
    ''': ("仅保留最新 " + std::to_string(cap) + " 个手动存档" +
                                    (pruned > 0 ? ("（" + std::to_string(pruned) + " 个旧存档及截图已移除）。") : "。"));''')
add('? "Combined save limit set to Unlimited."', '? "总存档上限已设为不限。"')
add(''': ("Keeping max " + std::to_string(cap) + " unlocked saves combined" +
                                    (pruned > 0 ? (" (" + std::to_string(pruned) + " old save(s) & screenshots removed).") : "."));''',
    ''': ("最多保留 " + std::to_string(cap) + " 个未锁定存档（合计）" +
                                    (pruned > 0 ? ("（" + std::to_string(pruned) + " 个旧存档及截图已移除）。") : "。"));''')
add('status_banner_ = "Permanently deleted " + std::to_string(removed) + " save(s) & their screenshots.";',
    'status_banner_ = "已永久删除 " + std::to_string(removed) + " 个存档及其截图。";')
add('status_banner_ = "Moved to History -> Deleted Saves.";', 'status_banner_ = "已移至“历史”->“已删除存档”。";')
add('status_banner_ = "Save restored to your Saves list.";', 'status_banner_ = "存档已恢复到存档列表。";')

bad = 0
for old, new, exp in pairs:
    c = text.count(old)
    if c != exp:
        print("MISMATCH count=%d expected=%d :: %r" % (c, exp, old[:100]))
        bad += 1
        continue
    text = text.replace(old, new)
if bad:
    sys.exit(1)

io.open(p, "w", encoding="utf-8", newline="\n").write(text)
print("UI patch applied:", len(pairs), "pairs")
