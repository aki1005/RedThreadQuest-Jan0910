# 红线挑战二周年咖啡厅 · 홍실 퀘스트 2주년 카페

Red Thread Quest 2nd Anniversary Cafe 线下活动信息网站，2027.01.09 – 01.10。
配色：奶白 `#FFFBF0`、鹅黄 `#FBE9A6`、淡蓝 `#D3E8F5`（强调色 `#5B93BD`）。

## 结构

- `index.html`：语言选择页（中文 / 한국어）。
- `zh/`：中文版，`ko/`：韩文版。每个语言各 6 个独立页面：
  - `index.html` 首页（倒计时、活动指南入口、最新公告）
  - `info.html` 活动信息（地点、交通、时间）
  - `sessions.html` 场次（按日期切换）
  - `booking.html` 预约方式
  - `goods.html` 活动制品与宣传图
  - `guide.html` 入场须知与常见问题
- `assets/style.css`、`assets/script.js`：两种语言共用的样式和脚本。
- `images/goods/`：制品图片；`images/posters/`：宣传图（`cover.jpg` 作为分享封面）。
- `tools/build.py`：生成 `zh/` 和 `ko/` 页面的脚本。

## 修改内容

`zh/` 和 `ko/` 里的页面是由 `tools/build.py` 生成的，**不要直接改它们**。
所有文字都在 `tools/build.py` 中以 `L("中文", "한국어")` 的形式成对书写，改完后运行：

```bash
python3 tools/build.py
```

搜索 `【` 可以找到所有待填写的占位文字。制品、宣传图、场次、公告都在脚本里有对应的列表，图片放进 `images/` 后在列表中填文件名即可。

## 本地预览

```bash
python3 -m http.server 8123
```

然后打开 http://localhost:8123 。
