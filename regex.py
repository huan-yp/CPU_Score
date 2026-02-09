import json
import os
import re

print("开始处理 CPU 数据...")

RAW_MULTI = "raw_all.txt"
RAW_SINGLE = "raw_single.txt"
MIN_SINGLE_SCORE = 800
WORKSTATION_CPU_PATTERN = re.compile(
    r"\b(Threadripper|Xeon|EPYC|Opteron|Itanium)\b",
    re.IGNORECASE,
)

# 正则匹配 CPU 名称和分数（限定为 td，避免表头干扰）
PATTERN = r'<td class="name">\s*(.*?)\s*</td>.*?class="score">\s*(\d+)'

def extract_scores(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        html_content = file.read()

    matches = re.findall(PATTERN, html_content, re.S)
    score_map = {}

    for match in matches:
        raw_name = match[0]
        score = int(match[1])

        # 移除 HTML 标签和多余空白
        clean_name = re.sub(r"<.*?>", " ", raw_name)
        clean_name = re.sub(r"\s+", " ", clean_name).strip()

        # 修正偶发的尾部标记（如 9985WX s）
        clean_name = re.sub(r"\s+s$", "", clean_name)

        # 去重：保留最高分
        if clean_name in score_map:
            if score > score_map[clean_name]:
                score_map[clean_name] = score
        else:
            score_map[clean_name] = score

    return score_map

multi_scores = extract_scores(RAW_MULTI)
single_scores = extract_scores(RAW_SINGLE)

all_names = sorted(set(multi_scores.keys()) | set(single_scores.keys()))

filtered_data = []
for name in all_names:
    single_score = single_scores.get(name)
    if single_score is None or single_score < MIN_SINGLE_SCORE:
        continue
    if WORKSTATION_CPU_PATTERN.search(name):
        continue
    filtered_data.append({
        "name": name,
        "single": single_score,
        "multi": multi_scores.get(name)
    })

# 默认按多核降序排序
filtered_data.sort(key=lambda item: item["multi"] or 0, reverse=True)

with open("filtered_data.json", "w", encoding="utf-8") as json_file:
    json.dump(filtered_data, json_file, ensure_ascii=False, indent=4)
print(f"已保存 filtered_data.json，共 {len(filtered_data)} 条")

# 生成 index.html
template_path = "template.html"
output_path = "index.html"

if os.path.exists(template_path):
    with open(template_path, "r", encoding="utf-8") as file:
        html_source = file.read()

    json_str = json.dumps(filtered_data, ensure_ascii=False, indent=4)
    new_js_assignment = f"const cpuData = {json_str};"

    regex_pattern = r"const\s+cpuData\s*=\s*\[.*?\];"
    if re.search(regex_pattern, html_source, re.DOTALL):
        new_html = re.sub(regex_pattern, new_js_assignment, html_source, flags=re.DOTALL)
        with open(output_path, "w", encoding="utf-8") as file:
            file.write(new_html)
        print(f"成功！已从 {template_path} 生成 {output_path}")
    else:
        print("错误：在模板中找不到 cpuData 占位符")
else:
    print("错误：找不到 template.html")
