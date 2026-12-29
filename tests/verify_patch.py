# -*- coding: utf-8 -*-
"""校验 v1.2.1 精简内核的开关/符号契约 (内核 = core/legacy.py)

== 2026-12-24 首轮清理 + 2026-12-29 上游同步二次精简 ==
已按连续运行日志彻底删除退役活动代码 (联通祝福/天天领现金/联通爱听/联通阅读/
云盘家乡打卡/云盘海岛逐浪/积分商城/王卡十周年/11月客户日/权益超市浇水与会员中心),
本校验同时做负向断言, 防止旧符号回归。差异基线见 docs/_AUTHORITATIVE-BASELINE.md。

== 用法 ==
    python tests/verify_patch.py          # 离线符号契约校验, 不联网、不写文件 (61 项)
    python tests/verify_patch.py --live   # 额外实测「沃云手机」「云盘」两个模块
"""
import os
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 项目根 (tests/ 上一级)
sys.path.insert(0, BASE)
sys.path.insert(0, os.path.join(BASE, "lib"))
sys.stdout.reconfigure(encoding="utf-8")

COOKIE_FILE = os.path.join(BASE, "unicom_cookie_line.txt")

REQUIRED_MODULE = [
    "SCRIPT_VERSION", "globalConfig", "UserService",
    "STOP_EVENT", "_stopped", "_check_stop", "_sleep",
    # 沃云手机活动码 (替代已移除的 WOSTORE_RUN_TASKS 总开关)
    "WOSTORE_CLOUD_ACTIVITY_CODES",
    "WOSTORE_LOTTERY_ACTIVITY_CODES",
    "WOSTORE_CLOUD_ACTIVITY_CODE",
    "WOSTORE_POINTS_ACT_CODE",
    "WOSTORE_TASK_FAIL_LIMIT",
    "CLOUD_TOKEN_TTL_HOURS",
    "PANSERVICE_SIGN_SECRET",
]

REQUIRED_METHODS = [
    "wostore_cloud_task", "ltyp_task", "market_task", "sign_task_main",
    "ttxc_task", "securityButlerTask", "regional_task",
    "growth_task", "movie_task", "ttxc_energy_farm",
    "market_points_task", "sec_treasure_task",
    "ensure_login", "unicom_login", "execute_daily_tasks", "request",
]

# 历史旧符号 + 2026-12-24 已退役活动符号 —— 必须**不存在**
REMOVED = [
    "YPHD_ENABLE", "YPHD_MGTV_BASE", "YPHD_SECRET_KEY", "WOSTORE_RUN_TASKS",
    "WOCARE_CONSTANTS", "HOMETOWN_LOTTERY_SECRET", "HOMETOWN_ENABLE",
    "ISLAND_ACTIVITY_ID", "ISLAND_MGTV_BASE", "ISLAND_LOCAL_IMAGES",
    "ISLAND_PRIZE_CACHE_PATH", "RETIRED_ACTIVITIES", "AITING_BASE_URL",
    "WOREAD_KEY",
]
REMOVED_METHODS = [
    "ltzf_task", "ttlxj_task", "aiting_task", "woread_task",
    "island_task", "hometown_task", "jfmall_task", "kcard_task",
    "customer_day_task", "market_watering_task",
]


def isolate_writes(legacy):
    """把内核运行时写文件重定向到临时目录（这些是模块常量，不读环境变量）"""
    tmpdir = os.path.join(tempfile.gettempdir(), "unicom_verify_runtime")
    os.makedirs(tmpdir, exist_ok=True)
    out = []
    for attr, fname in (("UNICOM_TOKEN_CACHE_PATH", "unicom_token_cache.json"),):
        if hasattr(legacy, attr):
            setattr(legacy, attr, os.path.join(tmpdir, fname))
            out.append(attr)
    return out


def check_switches(legacy):
    ok, fail = [], []

    def want(cond, msg):
        (ok if cond else fail).append(msg)

    want(legacy.SCRIPT_VERSION == "v1.2.1",
         "SCRIPT_VERSION == v1.2.1 (实际 %s)" % legacy.SCRIPT_VERSION)

    gc = legacy.globalConfig
    want(set(gc.get("market_config", {}).keys()) == {"run_task", "run_draw", "run_claim"},
         "market_config == {run_task, run_draw, run_claim}")
    want(set(gc.get("sign_config", {}).keys()) == {"run_grab_coupon"},
         "sign_config == {run_grab_coupon}")
    want(set(gc.get("regional_config", {}).keys()) == {"run_ah_friday"},
         "regional_config == {run_ah_friday}")
    mods = [k for k in gc if k.startswith("enable_") and isinstance(gc[k], bool)]
    want(len(mods) == 10, "globalConfig 有 10 个 enable_* 布尔 (9 模块 + enable_notify), 实际 %d" % len(mods))

    for n in REQUIRED_MODULE:
        want(hasattr(legacy, n), "module.%s" % n)
    for n in REQUIRED_METHODS:
        want(hasattr(legacy.UserService, n), "UserService.%s" % n)

    for n in REMOVED:
        want(not hasattr(legacy, n), "module.%s 已移除" % n)
    for n in REMOVED_METHODS:
        want(not hasattr(legacy.UserService, n), "UserService.%s 已移除" % n)

    want(legacy.WOSTORE_LOTTERY_ACTIVITY_CODES == ["HD2026092100322"],
         "WOSTORE_LOTTERY_ACTIVITY_CODES == ['HD2026092100322'], 实际 %s"
         % (legacy.WOSTORE_LOTTERY_ACTIVITY_CODES,))
    want(bool(legacy.WOSTORE_CLOUD_ACTIVITY_CODES),
         "WOSTORE_CLOUD_ACTIVITY_CODES 非空: %s" % (legacy.WOSTORE_CLOUD_ACTIVITY_CODES,))
    return ok, fail


def load_token():
    if not os.path.exists(COOKIE_FILE):
        return None
    raw = open(COOKIE_FILE, encoding="utf-8").read().strip()
    if not raw:
        return None
    if '"' in raw:
        return raw.split('"')[1]
    return raw or None


def main():
    live = "--live" in sys.argv[1:]

    from core import legacy

    print("=== v1.2.1 精简内核开关/符号契约 (core/legacy.py) ===")
    ok, fail = check_switches(legacy)
    for m in ok:
        print("[OK]   " + m)
    for m in fail:
        print("[FAIL] " + m)
    print()
    print("开关校验: 通过 %d / 失败 %d" % (len(ok), len(fail)))
    if fail:
        return 1

    print("写文件已重定向到临时目录: %s" % ", ".join(isolate_writes(legacy)))

    if not live:
        print()
        print("离线模式结束（未联网）。加 --live 实测沃云手机 / 云盘两个模块。")
        return 0

    token = load_token()
    if not token:
        print()
        print("[SKIP] 未找到可用凭证 (%s 为空或缺失)，跳过联网实测。"
              % os.path.basename(COOKIE_FILE))
        return 0

    print()
    print("=== 联网实测 ===")
    u = legacy.UserService(1, token)
    print("login:", u.ensure_login())
    print()
    print("=== 实测 沃云手机 ===")
    u.wostore_cloud_task()
    print()
    print("=== 实测 云盘 ===")
    u.ltyp_task()
    print()
    print("DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
