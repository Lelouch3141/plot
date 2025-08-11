import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv("csv/edges.csv")

# ===== ① まず元データをプロット =====
plt.figure(figsize=(10, 6))
plt.scatter(df['x'], df['y'], color='blue')
plt.plot(df['x'], df['y'], linestyle='--', color='gray', alpha=0.5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Original Data")
plt.grid(True)
plt.savefig("original_plot.png", dpi=300, bbox_inches='tight')
print("✅ original_plot.png を保存しました")

# ===== ② 2つだけのxに平均挿入＆シフト処理 =====
df = df.sort_values(by=["x", "y"]).reset_index(drop=True)
new_rows = []
shift_amounts = {}  # 各xのシフト量を記録

# groupbyで処理
for x_val, group in df.groupby("x"):
    if len(group) == 2:
        avg_y = group["y"].mean()
        insert_x = x_val + 1
        new_rows.append({"x": insert_x, "y": avg_y})

        # 以降のデータを+1シフトするようマーク
        shift_amounts[x_val] = 1

# ===== ③ データシフト処理 =====
# 累積シフト量を計算
shifted_df = df.copy()
cumulative_shift = 0
max_x = df['x'].max()

for x in range(int(df['x'].min()), int(max_x) + 1):
    if x in shift_amounts:
        cumulative_shift += shift_amounts[x]
    shifted_df.loc[shifted_df['x'] == x, 'x'] += cumulative_shift

# ===== ④ 平均点を追加 =====
final_df = pd.concat([shifted_df, pd.DataFrame(new_rows)], ignore_index=True)
final_df = final_df.sort_values(by=["x", "y"]).reset_index(drop=True)

# ===== ⑤ 保存とプロット =====
final_df.to_csv("modified_edges.csv", index=False)
print("✅ modified_edges.csv に保存しました")

plt.figure(figsize=(10, 6))
plt.scatter(final_df['x'], final_df['y'], color='red')
plt.plot(final_df['x'], final_df['y'], linestyle='--', color='gray', alpha=0.5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Modified Data")
plt.grid(True)
plt.savefig("modified_plot.png", dpi=300, bbox_inches='tight')
print("✅ modified_plot.png を保存しました")
