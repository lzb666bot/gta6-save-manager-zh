# -*- coding: utf-8 -*-
# 汉化 GTA6SaveManager v4.3.0 显示层：save_manager.h 中 toast/状态栏/错误提示文案。
# 绝不动 category/notes/tag/INI/日志/键值等逻辑与持久化字符串。
import io, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
root = os.path.join(ROOT, "native_asi")
p = root + r"\save_manager.h"
text = io.open(p, encoding="utf-8").read()
pairs = []
def add(old, new, exp=1):
    pairs.append((old, new, exp))

# ToastLevelLabel（用于状态栏“弹窗提醒已设置为 X。”）
add('''        case ToastLevel::Off:     return "Off";
        case ToastLevel::Error:   return "Errors";
        case ToastLevel::Warning: return "Warnings";
        default:                  return "Info";''',
    '''        case ToastLevel::Off:     return "关闭";
        case ToastLevel::Error:   return "仅错误";
        case ToastLevel::Warning: return "警告";
        default:                  return "全部";''')

# SaveRootSource / 自动检测来源
add('return "Custom (Saved Setting)";', 'return "自定义（已保存设置）";')
add('std::string source = "Not Found";', 'std::string source = "未找到";')
add('std::string save_root_source_ = "Not Found";', 'std::string save_root_source_ = "未找到";')
add('source = "Env: " + Utf8FromWide(ev);', 'source = "环境变量: " + Utf8FromWide(ev);')
add('source = "Runner-Relative (" + InferRunnerName(base) + ")";',
    'source = "运行器相对路径（" + InferRunnerName(base) + "）";', 2)
add('source = "VODKA AppData";', 'source = "VODKA 应用数据";')
add('source = "LARP LocalAppData";', 'source = "LARP 本地应用数据";')

# 错误 / 状态消息
add('err = "Save is locked/favorited. Unlock it first before deleting.";',
    'err = "存档已锁定或收藏，请先取消保护再删除。";')
add('err = "Save not found.";', 'err = "未找到存档。";')
add('out_msg = "Archived save not found.";', 'out_msg = "未找到已归档存档。";')
add('out_msg = "Archived folder is missing on disk.";', 'out_msg = "归档目录在磁盘上缺失。";')
add('out_msg = "Blocked: SHA-256 mismatch! Archive may be corrupted.";',
    'out_msg = "已阻止：SHA-256 校验不一致！归档可能已损坏。";')
add('out_msg = "Live GTA 6 save directory not found.";', 'out_msg = "未找到 GTA 6 实时存档目录。";')
add('out_msg = "No live GTA 6 story save slot found to swap into.";',
    'out_msg = "未找到可替换的 GTA 6 剧情模式实时存档槽位。";')
add('out_msg = "Copy failed during staging: " + ec.message();',
    'out_msg = "暂存复制失败：" + ec.message();')
add('out_msg = "Staged checksum verification failed — live saves untouched.";',
    'out_msg = "暂存校验失败 —— 实时存档未被改动。";')
add('out_msg = "Atomic swap rename failed: " + ec.message();',
    'out_msg = "原子替换重命名失败：" + ec.message();')
add('out_msg = "Loaded " + rec.slot_label() + " (" + rec.display_name + ") into " +',
    'out_msg = "已加载 " + rec.slot_label() + "（" + rec.display_name + "）到 " +')
add('". Load this slot from GTA 6 pause menu!";', '"。请在 GTA 6 暂停菜单中加载此槽位！";')
add('out_msg = "No recent swap to undo.";', 'out_msg = "没有可撤销的最近替换。";')
add('out_msg = "Undo complete! Restored your pre-swap save state.";',
    'out_msg = "撤销完成！已恢复替换前的存档状态。";')
add('std::snprintf(buf, sizeof(buf), "Verified %d OK | %d Mismatch | %d Missing", ok_cnt, bad_cnt, miss_cnt);',
    'std::snprintf(buf, sizeof(buf), "校验完成：%d 正常 | %d 不一致 | %d 缺失", ok_cnt, bad_cnt, miss_cnt);')
add('''std::snprintf(buf, sizeof(buf), "Moved %d duplicate(s) to Restore Bin (%s freed)",
                      removed, FormatBytes(freed).c_str());''',
    '''std::snprintf(buf, sizeof(buf), "已将 %d 个重复存档移至回收站（释放 %s）",
                      removed, FormatBytes(freed).c_str());''')
add('return "Refreshed parsed metadata on " + std::to_string(updated) + " archived save(s).";',
    'return "已刷新 " + std::to_string(updated) + " 个已归档存档的解析信息。";')

# 自动存档状态（autosave_status_，保留 "Disabled" 作为逻辑哨兵）
add('autosave_status_ = (manual_snapshot ? "Requesting fresh save (" : "Requesting silent autosave (") +',
    'autosave_status_ = (manual_snapshot ? "正在请求新存档（" : "正在请求静默自动存档（") +')
add('QueueToastLocked("Requesting fresh save from GTA 6...", ToastLevel::Info);',
    'QueueToastLocked("正在向 GTA 6 请求新存档...", ToastLevel::Info);')
add('QueueToastLocked("Requesting silent autosave from GTA 6...", ToastLevel::Info);',
    'QueueToastLocked("正在向 GTA 6 请求静默自动存档...", ToastLevel::Info);')
add('autosave_status_ = n > 0 ? ("Saved silently at " + NowIsoUtc().substr(11))',
    'autosave_status_ = n > 0 ? ("已静默保存于 " + NowIsoUtc().substr(11))')
add(': ("No new save data at " + NowIsoUtc().substr(11));',
    ': ("无新存档数据 " + NowIsoUtc().substr(11));')
add('? "Manual Snapshot archived & SHA-256 verified"', '? "手动快照已归档并通过 SHA-256 校验"')
add(': "Silent Background Autosave archived & SHA-256 verified",',
    ': "静默后台自动存档已归档并通过 SHA-256 校验",')
add('QueueToastLocked("Mod Autosave saved & SHA-256 verified!", ToastLevel::Info);',
    'QueueToastLocked("模组自动存档已保存并通过 SHA-256 校验！", ToastLevel::Info);')
add('QueueToastLocked("Manual save archived & SHA-256 verified!", ToastLevel::Info);',
    'QueueToastLocked("手动存档已归档并通过 SHA-256 校验！", ToastLevel::Info);')
add('QueueToastLocked("Archived " + std::to_string(added) + " new GTA 6 save(s) [SHA-256 OK]",',
    'QueueToastLocked("已归档 " + std::to_string(added) + " 个新的 GTA 6 存档 [SHA-256 正常]",')
add('autosave_status_ = "GTA 6 skipped save (cooldown/paused) at " + NowIsoUtc().substr(11);',
    'autosave_status_ = "GTA 6 跳过了保存（冷却/暂停）于 " + NowIsoUtc().substr(11);')
add('QueueToastLocked("GTA 6 skipped autosave (paused, mission, or ~2m cooldown)",',
    'QueueToastLocked("GTA 6 跳过了自动存档（暂停、任务中或约 2 分钟冷却）",')
add('autosave_status_ = "GTA 6 busy/cooldown (" + NowIsoUtc().substr(11) + ")";',
    'autosave_status_ = "GTA 6 忙碌/冷却（" + NowIsoUtc().substr(11) + "）";')
add('autosave_status_ = "Snapshot archived from live save (" + NowIsoUtc().substr(11) + ")";',
    'autosave_status_ = "已从实时存档归档快照（" + NowIsoUtc().substr(11) + "）";')
add('QueueToastLocked("Snapshot archived from live save (GTA 6 busy/cooldown)",',
    'QueueToastLocked("已从实时存档归档快照（GTA 6 忙碌/冷却）",')
add('autosave_status_ = "No live save found (" + NowIsoUtc().substr(11) + ")";',
    'autosave_status_ = "未找到实时存档（" + NowIsoUtc().substr(11) + "）";')
add('QueueToastLocked("GTA 6 didn\'t write a new save & no live save found",',
    'QueueToastLocked("GTA 6 未写入新存档，且未找到实时存档",')
add('autosave_status_ = "Saved & verified (" + NowIsoUtc().substr(11) + ") • " + slot_desc;',
    'autosave_status_ = "已保存并校验（" + NowIsoUtc().substr(11) + "） • " + slot_desc;')
add('QueueToastLocked("Archive failed SHA-256 verification — live save untouched", ToastLevel::Error);',
    'QueueToastLocked("归档 SHA-256 校验失败 —— 实时存档未被改动", ToastLevel::Error);')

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
print("SM patch applied:", len(pairs), "pairs")

# 补上 ui_overlay.h 漏掉的一处
up = root + r"\ui_overlay.h"
utext = io.open(up, encoding="utf-8").read()
old = '"Open folder containing GTA6SaveManager.ini.",'
new = '"打开包含 GTA6SaveManager.ini 的文件夹。",'
assert utext.count(old) == 1, utext.count(old)
utext = utext.replace(old, new)
io.open(up, "w", encoding="utf-8", newline="\n").write(utext)
print("UI extra pair applied")

# 同步更新 test_native.cpp 中对 VerifyAllArchives 输出的断言（语义不变：0 个不一致）
tp = root + r"\test_native.cpp"
ttext = io.open(tp, encoding="utf-8").read()
old = 'assert(vres.find("0 Mismatch") != std::string::npos);'
new = 'assert(vres.find("0 不一致") != std::string::npos);'
assert ttext.count(old) == 1, ttext.count(old)
ttext = ttext.replace(old, new)
old = 'assert(dres.find("Moved") != std::string::npos);'
new = 'assert(dres.find("已将") != std::string::npos);'
assert ttext.count(old) == 1, ttext.count(old)
ttext = ttext.replace(old, new)
io.open(tp, "w", encoding="utf-8", newline="\n").write(ttext)
print("test assertion updated")
