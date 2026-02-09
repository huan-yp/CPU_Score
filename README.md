# CPU 性能排行榜

[View it on Web](https://github.com/huan-yp/CPU_Score)

主流 CPU 单核/多核性能对标工具，基于 Geekbench 6 分数。

## 功能特性

✨ **双分数展示** — 同时显示单核和多核得分，支持切换排序  
🔍 **多维度筛选** — 按厂商（AMD/Intel）、设备类型（桌面/笔记本）、针脚规格、最低分数筛选  
📊 **可视化对比** — 彩色性能条形图，直观对標  
🆚 **快速对比模式** — 选中多个 CPU 对比，"仅展示已勾选"  
⚡ **高性能渲染** — 700+ CPU 流畅交互体验  

## 数据来源

- **多核成绩**：Geekbench 6 Multi-Core  
- **单核成绩**：Geekbench 6 Single-Core  
- **过滤条件**：  
  - 单核最低分 800 分  
  - 排除工作站 CPU（Threadripper、Xeon、EPYC 等）  
  - 当前共 716 条有效数据

## 技术架构

### 数据处理流程
```
raw_all.txt (多核HTML)  ┐
                        ├→ regex.py → filtered_data.json
raw_single.txt(单核HTML)┘                    ↓
                                        template.html + 数据注入
                                                    ↓
                                                index.html
```

### 核心文件

- **regex.py** — 数据提取脚本，从源 HTML 解析得分，合并双分数数据
- **template.html** — 页面模板（含完整 JS 逻辑）
- **filtered_data.json** — 清理后的 716 条 CPU 数据
- **index.html** — 最终生成的网页（数据内联）

## CPU 分类规则

### 笔记本识别
检测后缀如 U/H/HX/HK/HS/HQ/P，以及 M/MX、G7/G4/G1、NG7、AMD Ryzen AI/Z1 等，自动标记为"移动/BGA"接口。

### 接口分类（从高到低优先级）
| 接口 | 覆盖范围 | 示例 |
|------|---------|------|
| AM5 | Ryzen 7xxx/8xxx/9xxx/2xx/3xx | Ryzen 9 9950X、7945 PRO |
| AM4 | Ryzen 1xxx~5xxx、Athlon | Ryzen 9 5900X、5850 PRO |
| HEDT (X299/X99) | Core i7/i9 X 系列 | Core i9-10980XE、i7-5960X |
| LGA1700 | 12~14代 Intel | Core i9-14900KS、Ultra |
| LGA1200 | 10~11代 Intel | Core i9-11900K |
| LGA1151v2 | 8~9代 Intel | Core i9-9900K、i7-8700K |
| LGA1151 | 6~7代 Intel | Core i7-7700K、i5-6600K |
| LGA1150 | 4~5代 Intel | Core i7-4790K、i5-4690K |
| Mobile/BGA | 笔记本 | Core i7-1185G7、Ryzen AI 390 |

## 快速开始

### 1. 查看网页
直接在浏览器打开 `index.html`，无需服务器支持。

### 2. 更新数据
当 raw_all.txt 或 raw_single.txt 进行了更新时，运行数据提取脚本：

```bash
# 进入项目目录
cd CPU

# 运行 Python 脚本（需要 Python 3.6+）
python regex.py
```

脚本会自动：
- 从 raw_all.txt 和 raw_single.txt 提取数据
- 应用过滤条件（最低单核分 800、排除工作站型号）
- 生成 filtered_data.json（中间数据）
- 将数据注入 template.html 生成 index.html

### 3. 自定义数据处理
编辑 `regex.py` 中的常量：
```python
MIN_SINGLE_SCORE = 800  # 单核最低分阈值
WORKSTATION_CPU_PATTERN = r'...   # 排除的工作站 CPU 正则
```

## 渲染优化

针对 700+ CPU 的大型列表优化：
- ✓ 数据预归一化（缓存小写名称、格式化分数）
- ✓ `requestAnimationFrame` 批量更新调度
- ✓ HTML 拼接用数组 join 替代 `innerHTML +=`
- ✓ 事件委托（checkbox 事件监听 tbody 而非每行）

结果：页面滚动和筛选流畅无卡顿。

## 浏览器支持

- Chrome / Edge 90+
- Firefox 88+
- Safari 14+
- 任何支持 ES6 的现代浏览器

## 文件说明

| 文件 | 说明 |
|------|------|
| raw_all.txt | 原始多核成绩 HTML（Geekbench 导出） |
| raw_single.txt | 原始单核成绩 HTML（Geekbench 导出） |
| regex.py | 提取、清理、合并数据的 Python 脚本 |
| template.html | 页面模板，包含完整 CSS/JS，等待数据注入 |
| filtered_data.json | 716 条清理后的 CPU 数据（JSON 格式）|
| index.html | 最终网页（5000+ 行，数据内联） |
| README.md | 本文档 |

## 数据更新步骤

1. **获取新数据**：  
   - 访问 [Geekbench 6 CPU 排行](https://browser.geekbench.com/processor-benchmarks)  
   - 分别导出"多核"和"单核"为 HTML 或复制表格

2. **替换源文件**：  
   - 将新 HTML 覆盖 `raw_all.txt` 和 `raw_single.txt`

3. **运行提取脚本**：  
   ```bash
   python regex.py
   ```

4. **验证结果**：  
   - 检查 `filtered_data.json` 条数和分数合理性  
   - 在浏览器测试 `index.html`

5. **提交上传**：  
   ```bash
   git add -A
   git commit -m "Update: 更新至 2025-XX-XX 数据"
   git push origin main
   ```

## 版本历史

### v1.0 (2025-02-10)
- ✅ 初始版本上线（716 条 CPU 数据）
- ✅ 双分数展示 + 排序切换
- ✅ 多维度筛选（厂商、设备、针脚）
- ✅ 高性能渲染优化（700+ CPU 流畅）
- ✅ "仅展示已勾选"对比模式
- ✅ 完整的接口分类（8 种规格）

## 许可证

MIT

---

**更新日期**：2025-02-10  
**数据条数**：716 条  
**覆盖 CPU 类型**：AMD Ryzen、Intel Core (全代)、历史型号
