# 权威基线登记（内核差异比对唯一基准）

> 更新于 **2026-12-29**，**取代 2026-10-17 的旧基线登记**。
> 旧登记中的 `<官方原始脚本路径>/中国联通v1.2.1.py`、SHA `960c3cfa…`、
> 预期 `add 116 / del 5` 均已作废，切勿再按它做差异比对。

## 一、唯一权威上游与交付内核

| 角色 | 路径（相对项目根） | 大小 | 行数 | SHA-256 | 说明 |
|---|---|---|---|---|---|
| ✅ **权威上游** | `../chinaUnicom_v1.2.1_20261123.py` | 391,330 B | 7,763 | `37ea1c3112cf5fca5b59b7436f6beb85a2400f28920f8821cc0838041b54e941` | 中国联通 Python 版 v1.2.1，2026-11-23 修订（YaoHuo8648 / 345yun 系），12 个模块 |
| ✅ **交付内核** | `core/legacy.py` | 279,602 B | 5,591 | `e27d52cfb625c7b78868716ad0f4c0730d23dfcce5a92803cd68adc01d1c9d31` | 上游 + 2026-12-24 首轮退役清理 + 2026-12-29 二次精简 + 图形版增量，9 个模块 |

> **重要**：全网已无比 11-23 更新的公开内核源；345yun 脚本库（`script.345yun.cn`，官方群 429274456）
> 是理论上可能出现新版的唯一源头，只能手动查看。做差异比对时**只认上表这份上游**。

## 二、复现比对（每次做差异比对前先跑；以下命令均在项目根目录执行）

```powershell
# 1) 先确认基线身份
Get-FileHash ..\chinaUnicom_v1.2.1_20261123.py -Algorithm SHA256  # 应为 37ea1c31…
Get-FileHash core\legacy.py -Algorithm SHA256                      # 应为 e27d52cf…

# 2) 全量行差异
python -c "import difflib;a=open('../chinaUnicom_v1.2.1_20261123.py',encoding='utf-8').read().splitlines();b=open('core/legacy.py',encoding='utf-8').read().splitlines();o=difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes();print('add',sum(j2-j1 for t,i1,i2,j1,j2 in o if t in('insert','replace')),'del',sum(i2-i1 for t,i1,i2,j1,j2 in o if t in('delete','replace')),'blocks',len(o))"
# 预期: add 234 del 2406 blocks 130
```

> 若 SHA 或预期值不符，说明上游/内核有改动，须先重新生成登记再继续分析。

## 三、我们当前相对上游**去掉了哪些东西**

AST 精确统计：`UserService` 移除 **82 个方法**、模块级常量移除 **12 个**、`globalConfig` 移除 **8 个键**。

### 3.1 退役/失效活动（按功能分组，共 82 个方法）

| 组 | 方法数 | 移除的方法（AST 精确分组，合计 82） |
|---|---|---|
| 联通爱听 | 18 | `aiting_activate_reading`、`aiting_get_aes`、`aiting_h5_ticket`、`aiting_jf_headers`、`aiting_login_flow`、`aiting_md5`、`aiting_nonce`、`aiting_pcc_request`、`aiting_query_integral`、`aiting_read_points`、`aiting_receive`、`aiting_referer`、`aiting_seed_cookies`、`aiting_task`、`aiting_track_click`、`aiting_woread_login`、`build_signature_headers_aiting`、`get_secret_key_aiting` |
| 联通祝福 / 沃关怀 | 12 | `get_bizchannelinfo`、`get_epay_authinfo`、`get_wocare_body`、`ltzf_task`、`wocare_api`、`wocare_completeTask`、`wocare_getDrawTask`、`wocare_getSpecificityBanner`、`wocare_getToken`、`wocare_loadInit`、`wocare_loginmbh`、`wocare_luckDraw` |
| 云盘家乡打卡 | 12 | `hometown_aes_encrypt`、`hometown_cleanup_uploaded`、`hometown_ensure_material`、`hometown_get_activity_timestamp`、`hometown_get_base_ticket`、`hometown_headers`、`hometown_lottery`、`hometown_open_activity`、`hometown_query_location`、`hometown_sign_payload`、`hometown_task`、`hometown_upload` |
| 积分商城 | 11 | `jf_get_task_detail`、`jf_pop_up`、`jf_sign`、`jf_to_finish`、`jfmall_call`、`jfmall_claim`、`jfmall_data`、`jfmall_draw`、`jfmall_headers`、`jfmall_points`、`jfmall_task` |
| 联通阅读 | 8 | `woread_auth`、`woread_draw_new`、`woread_encrypt`、`woread_get_book_info`、`woread_login`、`woread_queryTicketAccount`、`woread_read_process`、`woread_task` |
| 天天领现金 | 7 | `ttlxj_auth_check`、`ttlxj_authorize`、`ttlxj_do_tasks`、`ttlxj_login`、`ttlxj_query_available`、`ttlxj_task`、`ttlxj_unifyDrawNew` |
| 11月客户日 | 7 | `customer_day_draw_count`、`customer_day_headers`、`customer_day_key`、`customer_day_login`、`customer_day_play`、`customer_day_post`、`customer_day_task` |
| 云盘海岛逐浪 / 芒果 AI 入戏 | 4 | `island_ai_video`、`island_headers`、`island_request`、`island_task` |
| 王卡十周年 | 2 | `kcard_request`、`kcard_task` |
| 权益超市浇水 | 1 | `market_watering_task` |

> 分组方法数之和 18+12+12+11+8+7+7+4+2+1 = **82**，与 AST 差集完全一致，无遗漏。
> 负向断言在 `main.py:selftest()` 与 `verify_patch.py` 中，防止旧符号回归。

### 3.2 模块级常量（12 个）

`HOMETOWN_AES_IV`、`HOMETOWN_ENABLE`、`HOMETOWN_LOTTERY_ACTIVITY_ID`、`HOMETOWN_LOTTERY_SECRET`、
`HOMETOWN_MATERIAL_BYTES`、`HOMETOWN_MATERIAL_PATH`、`HOMETOWN_MOBILE_KEY`、
`HOMETOWN_OPEN_ACTIVITY_ID`、`ISLAND_ACTIVITY_ID`、`WOCARE_ACTIVITIES`、
`WOCARE_CONSTANTS`、`WOREAD_KEY`。

### 3.3 `globalConfig` 键（8 个）

`enable_aiting`、`enable_customer_day`、`enable_jfmall`、`enable_kcard`、
`enable_ltzf`、`enable_ttlxj`、`enable_woread`、`jfmall_config`。

## 四、我们当前**新增**了什么（图形版增量 + 11-23 有效活动）

| 类别 | 新增内容 |
|---|---|
| 顶层函数 (3) | `STOP_EVENT`、`_stopped`、`_check_stop`、`_sleep`（手动停止控制，可中断等待） |
| `UserService` 方法 (5) | `cloud_cache_key`、`cloud_load_cached_token`、`cloud_save_cached_token`、`panservice_headers`、`panservice_sign_payload`（云盘 Token 缓存复用 + 个人成长季/电影活动签名） |
| 模块常量 (4) | `CLOUD_TOKEN_TTL_HOURS`、`PANSERVICE_SIGN_SECRET`、`WOSTORE_TASK_FAIL_LIMIT`、`STOP_EVENT` |
| `globalConfig` 键 (2) | `enable_growth`（个人成长季）、`enable_movie`（电影活动） |

**不变量**：`SCRIPT_VERSION` 仍为 `v1.2.1`；`FailoverSession` 与 `UserService` 两个类结构保留；
保留 9 个有效模块入口（`sign_task_main`/`ttxc_task`/`market_task`/`growth_task`/`movie_task`/
`securityButlerTask`/`ltyp_task`/`wostore_cloud_task`/`regional_task`）及登录、代理、配置注入链路。

## 五、历史说明

- 2026-10-17 的旧基线针对 `v1.2.1`（2026-10-02 版），`+116/-5` 与 11 个模块逐字节相同是**当时的不变量**；
  2026-12-29 已切换到 11-23 上游 + 退役清理，**全部旧预期值失效**。
- 退役活动由连续运行日志（ `%APPDATA%\UnicomAllIn1\run_*.log` ）实证：家乡打卡/海岛逐浪/积分商城/
  王卡十周年/11月客户日等已下线或需第三方 App 回调（任务中心 type=8 百度地图/微博签到亦不可自动化）。
