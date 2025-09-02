import pandas as pd
import os
import shutil
from datetime import datetime

# ==== 参数设定 ====
csv_path = r"E:\myj\zp\C22\C22_results.csv"  # 修改为你的csv路径
source_image_folder = r"E:\myj\zp\C22"  # 原始照片所在的相机文件夹
output_folder = r"E:\myj\DLSJ\C22"  # 输出结果的文件夹

# ==== 创建输出文件夹 ====
os.makedirs(output_folder, exist_ok=True)

# ==== 读取CSV ====
df = pd.read_csv(csv_path)

# 转换时间戳
df["datetime"] = pd.to_datetime(df["Capture Date"].astype(str) + " " + df["Capture Time"])

# 排序
df = df.sort_values(by=["Camera ID", "Species", "datetime"]).reset_index(drop=True)

# ==== 筛选独立事件 ====
independent_rows = []
last_time = {}

for idx, row in df.iterrows():
    cam = row["Camera ID"]
    species = row["Species"]
    key = (cam, species)
    current_time = row["datetime"]

    if key not in last_time or (current_time - last_time[key]).total_seconds() >= 1800:
        independent_rows.append(row)
        last_time[key] = current_time

# ==== 保存独立事件CSV（不含 interval_min） ====
ind_df = pd.DataFrame(independent_rows).copy()
ind_df.drop(columns=["datetime"], inplace=True)
output_csv = os.path.join(output_folder, "C01_independent_events.csv")
ind_df.to_csv(output_csv, index=False, encoding="utf-8-sig")

# ==== 拷贝照片 ====
for img_name in ind_df["Image ID"]:
    src_img_path = os.path.join(source_image_folder, img_name)
    if os.path.exists(src_img_path):
        shutil.copy(src_img_path, os.path.join(output_folder, img_name))
    else:
        print(f"Warning: Image not found: {src_img_path}")