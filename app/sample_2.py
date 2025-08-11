import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv("csv/edges.csv")

# x=155から10刻み（今回は全部対象）
filtered_df = df[df['x'] % 1 == 0]

# 重複を除いたユニークなxの値を取得
unique_x_values = filtered_df['x'].unique()
count_unique_x = len(unique_x_values)
print(f"x=155から10刻みで存在するユニークなxの数: {count_unique_x}")

# 中間を削除する処理
filtered_df = filtered_df.sort_values(by=["x", "y"]).reset_index(drop=True)
output_rows = []

for x_val, group in filtered_df.groupby("x"):
    group = group.reset_index(drop=True)
    group["diff"] = group["y"].diff().fillna(0)

    start_idx = 0
    for i in range(1, len(group)):
        if group.loc[i, "diff"] != 1:
            if i - start_idx >= 2:
                output_rows.append(group.loc[start_idx].to_dict())
                output_rows.append(group.loc[i - 1].to_dict())
            else:
                output_rows.extend(group.loc[start_idx:i].to_dict("records"))
            start_idx = i
    if len(group) - start_idx >= 2:
        output_rows.append(group.loc[start_idx].to_dict())
        output_rows.append(group.loc[len(group) - 1].to_dict())
    else:
        output_rows.extend(group.loc[start_idx:].to_dict("records"))

# DataFrame 化（エラー対策済）
filtered_df = pd.DataFrame(output_rows)[["x", "y"]].drop_duplicates().sort_values(by=["x", "y"]).reset_index(drop=True)

# CSV出力
filtered_df.to_csv("filtered_plot.csv", index=False)
print("✅ filtered_plot.csv に保存しました")

# プロット
plt.figure(figsize=(19.2, 10.8))
plt.scatter(filtered_df['x'], filtered_df['y'], color='blue')
plt.plot(filtered_df['x'], filtered_df['y'], linestyle='--', color='gray', alpha=0.5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("x=every 10 plot from 155")
plt.grid(True)

x_min, x_max = filtered_df['x'].min(), filtered_df['x'].max()
y_min, y_max = filtered_df['y'].min(), filtered_df['y'].max()

plt.xticks(np.arange(x_min, x_max + 1, 5))
plt.yticks(np.arange(y_min, y_max + 1, 5))
plt.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
plt.gca().invert_yaxis()

plt.savefig("plot.png", dpi=300, bbox_inches='tight')
print("✅ plot.png を保存しました")
