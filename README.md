<div align="center">

# 📱 中国联通 · 日常任务合集（图形版）

**把联通手机营业厅的日常任务做成能双击就跑的 Windows 程序。**

签到 · 抽奖 · 积分 · 抢兑 —— 多账号管理、可视开关、实时日志、Excel 导出，无需配置环境变量。

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/平台-Windows-0078D4?style=flat&logo=windows&logoColor=white)](https://github.com/xbwlgzs1/unicom-daily-tasks)
[![GUI](https://img.shields.io/badge/界面-Tkinter-FF6F00?style=flat&logo=python&logoColor=white)](https://github.com/xbwlgzs1/unicom-daily-tasks)
[![Kernel](https://img.shields.io/badge/内核-v1.2.1-0e75b6?style=flat)](https://github.com/xbwlgzs1/unicom-daily-tasks)
[![Repo Size](https://img.shields.io/github/repo-size/xbwlgzs1/unicom-daily-tasks?style=flat&logo=github)](https://github.com/xbwlgzs1/unicom-daily-tasks)
[![Last Commit](https://img.shields.io/github/last-commit/xbwlgzs1/unicom-daily-tasks?style=flat&logo=git)](https://github.com/xbwlgzs1/unicom-daily-tasks/commits/main)

</div>

---

> ## ⚠️ 免责声明（请务必阅读）
>
> **本项目仅供学习与技术研究使用。使用即表示你已知悉并自行承担以下全部风险：**
>
> 1. **会违反中国联通用户协议**。此类自动化操作可能触发风控，**可能导致账号被限制或封禁**。
> 2. **账号与数据风险自担**。作者不对账号封禁、数据泄露、设备故障、财产损失承担任何责任。
> 3. **源码非本项目原创**。`core/legacy.py` 取自第三方脚本库（`345yun`），其文件头自带声明：
>    脚本库不审核脚本内容，风险由使用者自担；`lib/unicom_login_server.py` 移植自开源项目
>    `canxin121/china-unicom-rs` 所逆向的官方 App 接口协议。**再分发前请自行确认合规性。**
> 4. **部分模块会改动联通侧真实配置**。安全管家会增删账号的黑名单 / 通讯录 / 拦截规则
>    （多为写死的测试数据，但请求真实提交）。
> 5. **抢兑模式风控特征明显**：9:58 / 17:58 并发抢券，请自行权衡风险。
>
> **请勿用于任何商业用途或大规模滥用。作者不提供任何形式的担保。**

---

## 📖 目录

- [✨ 功能特性](#-功能特性)
- [🏗️ 架构分级](#️-架构分级)
- [🚀 快速开始](#-快速开始)
- [🖥️ 界面结构](#️-界面结构)
- [⚙️ 账号配置](#️-账号配置)
- [📱 短信验证码登录](#-短信验证码登录)
- [🧪 自检与测试](#-自检与测试)
- [🔒 隐私与安全](#-隐私与安全)
- [📁 目录结构](#-目录结构)
- [📋 环境要求](#-环境要求)
- [⚖️ 许可](#️-许可)

---

## ✨ 功能特性

| 能力 | 说明 |
|---|---|
| 🖥️ **图形界面** | tkinter 六选项卡，无需命令行 |
| 👥 **多账号管理** | 一行一个账号，自动去重，备注名称 |
| 🔀 **功能开关** | 每个业务模块单独可视开关，不想跑的就关掉 |
| 📜 **实时日志** | 运行过程滚动输出，卡在哪一步一目了然 |
| 📊 **Excel 导出** | 运行结果与中奖记录导出为 `.xlsx` |
| ⏰ **定时运行** | 可设定时刻自动执行，配合抢兑场景 |
| 📱 **短信登录** | 界面内走真实短信验证码流程获取凭证 |

**内核保留的 9 个有效模块**（`core/legacy.py`，2026-11-23 上游 + 2026-12-29 优化版）：

`首页签到 / 任务中心 / 领奖` · `通通乡村` · `权益超市（任务/积分/抽奖）` ·
`个人成长季` · `电影活动` · `安全管家（含宝藏）` ·
`联通云盘（Token缓存+重复文件清理）` · `沃云手机（签到+积分签到）` ·
`区域专区（安徽/辽宁/新疆/河南/云南）`

> **2026-12-29 优化**：以 `chinaUnicom_v1.2.1_20261123.py` 为权威上游，纳入实测有效的
> 「个人成长季」「电影活动」与「安全管家宝藏」；跳过需第三方 App 回调的百度地图/微博签到
> （type=8）；沃云手机改为立即领取+统一补查并移除失效活动码 `Lottery_251201`。
> 相对上游共移除 **82 个方法 / 12 个常量 / 8 个 globalConfig 开关**，净减约 2170 行；
> 新增图形版停止控制与云盘 Token 缓存复用。完整差异基线见
> [`docs/_AUTHORITATIVE-BASELINE.md`](docs/_AUTHORITATIVE-BASELINE.md)。
>
> **已彻底删除的 9 个退役/失效活动**：联通祝福、天天领现金、联通爱听、联通阅读、
> 云盘家乡打卡、云盘海岛逐浪/芒果AI入戏、积分商城、王卡十周年、11月客户日，
> 以及权益超市浇水、会员中心积分任务。

---

## 🏗️ 架构分级

源码按职责分为 5 级，依赖方向严格自上而下（下层不反向依赖上层）：

| 级别 | 目录/文件 | 职责 | 约束 |
|---|---|---|---|
| **L0 入口层** | `main.py` | 启动 GUI / `--cli` / `--selftest`，日志总线引导 | 不写业务逻辑 |
| **L1 业务内核层** | `core/legacy.py`、`core/__init__.py` | 联通接口、登录、代理、9 个模块任务 | 不依赖 `tkinter`/GUI；相对权威上游的精简差异见 `docs/_AUTHORITATIVE-BASELINE.md` |
| **L2 装配层** | `app/`（`gui` / `settings` / `runner` / `scheduler` / `records` / `logstream` / `paths` / `sms_login`） | GUI、配置持久化、环境变量与 globalConfig 注入、定时、日志分流、记录抽取、结果汇总 | 只驱动内核，不改内核业务实现 |
| **L3 协议支撑层** | `lib/`（`unicom_login_server.py`、`notify.py`） | 短信验证码登录协议（官方 App 接口逆向）、pushplus 推送 | 独立可替换；`main.py` 已将 `lib/` 加入 `sys.path`，`打包EXE.bat` 追加 `--paths lib` |
| **L4 交付/验证/文档** | `中国联通日常任务.exe`、`启动程序.bat`、`打包EXE.bat`、`assets/`、`tests/`、`docs/`、`README.md` | 打包交付、离线自检与契约校验、合规与基线文档 | 不参与运行时导入 |

**数据流**：`gui/settings` → `runner.sync_env()/apply_config()` → `core/legacy.UserService`
→ `logstream.LogBus` → `records.extract_*()` → Excel 导出 / `notify.send()`。

---

## 🚀 快速开始

### 方式一：直接运行（推荐，无需装 Python）

双击 `启动程序.bat`，或直接双击 `中国联通日常任务.exe`。

> 若仓库里没有 exe（体积大，通常不提交），用方式二。

### 方式二：源码运行

```bash
pip install requests pycryptodome openpyxl
python main.py
```

需要 **Python 3.10+**（`tkinter` 随官方安装包自带）。
首次运行会自动在 `%APPDATA%\UnicomAllIn1\` 建立配置目录，无需手工准备。

### 重新打包 exe

```bash
python -m PyInstaller --noconfirm --onefile --windowed --name UnicomDaily \
  --icon assets/app.ico --paths . --paths lib \
  --hidden-import notify --hidden-import unicom_login_server main.py
```

> ⚠️ 若不清空 `dist/` 与 `build/work/`，PyInstaller 会复用缓存，**产出与旧构建逐字节相同的文件**
> （看起来构建成功，其实没重建）。
>
> ⚠️ `--hidden-import unicom_login_server` **必须加**。协议层是用变量动态 import 的，
> PyInstaller 静态分析看不见，漏了它会导致打包版点「短信登录」只弹「协议层不可用」。

---

## 🖥️ 界面结构

程序共有 **6 个选项卡**：

| 选项卡 | 作用 |
|---|---|
| **账号管理** | 增删账号、备注名称、短信验证码登录入口 |
| **功能开关** | 逐模块启用/禁用业务功能 |
| **运行日志** | 实时滚动输出运行过程 |
| **运行结果** | 本次执行结果汇总，可导出 Excel |
| **中奖记录** | 历史中奖记录留存与查询 |
| **设置** | 代理、推送、运行参数等 |

---

## ⚙️ 账号配置

「账号管理」页添加，每行一个，支持 `&` 或换行分隔：

| 格式 | 说明 |
|---|---|
| `token#appId` | ★ **推荐**，唯一稳定方式 |
| `token` | 仅 Token（appId 自动生成） |
| `18600000000` | 纯手机号，读本地 12h 缓存（前提：先用 Token 成功登录过） |
| `18600000000#密码` | ⚠️ 联通已要求密码登录叠加短信验证码，**纯密码无法自动完成** |

---

## 📱 短信验证码登录

「账号管理」页点 **📱 手机号验证码登录…**：

1. 填手机号 → 点「发送验证码」
2. 若联通要求安全验证 → **自动打开浏览器**，在网页里完成腾讯验证码
3. 收到 6 位短信码 → 回到程序填入 → 点「登录」
4. 成功后点按钮把 `token#appId` 导入账号列表（自动去重）

**限制与实测状态**：

- 腾讯验证码是网页 JS 组件，**必须在浏览器里完成**（程序内无法绘制），这是设计如此。
- **真机端到端已验证通过（2026-12-19）**：真实手机号收码 → 获取 `token`（608 位）
  与 `appId`（160 位）→ 自动导入账号列表 → 完整模式任务链跑通。
  后续若联通调整验证码策略，仍以浏览器完成验证为设计前提。

---

## 🧪 自检与测试

```bash
python main.py --selftest              # 离线自检，期望 通过 13 / 失败 0
python tests/verify_patch.py           # 内核符号契约，61 项
python tests/test_gui.py               # 界面冒烟，期望 通过 14 / 失败 0
python tests/test_sms_login.py         # 短信登录离线单测（mock 网络，不发短信），23 项
python tests/test_network.py           # 联网域名可达性自检，10 项
中国联通日常任务.exe --selftest         # 交付 exe 自检，退出码 0 即通过
```

---

## 🔒 隐私与安全

**本仓库不含任何真实凭证。** 以下文件已在 `.gitignore` 中排除，且当前仓库内确认不存在：

`unicom_sms_creds.json`（登录 token/appId/cookie）、`unicom_cookie_line.txt`、
`unicom_token_cache.json`、`session_cookies*.json`、`*_state.json`、
`unicom_qr*.png`、`accounts.json`、`settings.json`、`run_*.log`

使用者首次运行时会**自行生成**这些文件到自己的 `%APPDATA%\UnicomAllIn1\`。

仓库内会扫描到几个手机号（`18600000000` / `13800000000` / `13088330789` / `13105750575`），
**均为原脚本作者的测试样例，非真实个人号码**。详见 [`docs/SECURITY-NOTICE.md`](docs/SECURITY-NOTICE.md)。

---

## 📁 目录结构

```
# L0 入口层
├── main.py                  GUI / --cli / --selftest 入口
# L1 业务内核层
├── core/
│   ├── __init__.py          层级说明
│   └── legacy.py            中国联通 v1.2.1 精简内核（9 模块，5592 行）
# L2 装配层
├── app/
│   ├── __init__.py          层级说明
│   ├── gui.py               tkinter 六选项卡界面
│   ├── settings.py          默认值 / 配置持久化 / 账号存取 / 开关注入
│   ├── runner.py            环境注入 / 任务调度 / 抢兑并发 / 结果回收
│   ├── scheduler.py         定时时刻解析与触发
│   ├── records.py           中奖/资产抽取、去重、Excel 导出
│   ├── logstream.py         日志总线（stdout 重定向、账号归属、分级）
│   ├── paths.py             程序目录与数据目录分离
│   └── sms_login.py         短信登录界面装配
# L3 协议支撑层 (lib/ 已加入 sys.path)
├── lib/
│   ├── unicom_login_server.py   短信登录协议层（官方 App 接口，含本地网页验证码）
│   └── notify.py                pushplus 推送
# L4 交付 / 验证 / 文档
├── 中国联通日常任务.exe / 启动程序.bat / 打包EXE.bat
├── assets/                  图标与预览图
├── tests/
│   ├── verify_patch.py       内核符号契约校验（61 项）
│   ├── test_gui.py           GUI 冒烟（14 项）
│   ├── test_sms_login.py     短信登录装配层离线单测（23 项）
│   └── test_network.py       联网域名可达性自检（10 项）
├── docs/
│   ├── SECURITY-NOTICE.md       安全与来源说明（提交前请读）
│   ├── _AUTHORITATIVE-BASELINE.md  权威上游与精简差异基线（比对前必读）
│   └── _sms_login_notes.md         短信登录协议调研记录
├── README.md
└── .gitignore               凭证与产物排除规则
```

---

## 📋 环境要求

| 场景 | 要求 |
|---|---|
| 跑打包版 exe | 仅需 Windows |
| 跑源码 | Python 3.10+、`requests`、`pycryptodome`、`openpyxl` |
| 重新打包 | 上述依赖 + `pyinstaller` |

---

## ⚖️ 许可

本项目为个人学习用途整理，**不提供任何担保**。
内含的第三方脚本与逆向协议实现，其权利归原作者所有；
再分发前请自行确认合规性。
