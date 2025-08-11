import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv("csv/guitar_edges.csv")

# フィルタ処理（例：x=155から10刻み）
filtered_df = df[df['x'] % 1 == 0]  # 仮の例。必要に応じてフィルタ調整。

# 重複を除いたユニークなxの値を取得
unique_x_values = filtered_df['x'].unique()

# 個数を数える
count_unique_x = len(unique_x_values)

print(f"x=155から10刻みで存在するユニークなxの数: {count_unique_x}")

# プロット
plt.figure(figsize=(19.2, 10.8))
plt.scatter(filtered_df['x'], filtered_df['y'], color='blue')
plt.plot(filtered_df['x'], filtered_df['y'], linestyle='--', color='gray', alpha=0.5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("x=every 10 plot from 155")
plt.grid(True)

# 軸の範囲に合わせて5刻みの補助線
x_min, x_max = filtered_df['x'].min(), filtered_df['x'].max()
y_min, y_max = filtered_df['y'].min(), filtered_df['y'].max()

plt.xticks(np.arange(x_min, x_max + 1, 5))
plt.yticks(np.arange(y_min, y_max + 1, 5))
plt.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)

# y軸を反転
plt.gca().invert_yaxis()

# GUIは無理なので画像保存
plt.savefig("plot.png")
