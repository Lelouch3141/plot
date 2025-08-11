import cv2
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def extract_edges_and_save_csv(image_path, output_csv='edges.csv'):
    # 1. 画像読み込み（カラー）
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("画像が読み込めません。パスを確認してください。")

    # 2. グレースケール化
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. エッジ検出（Canny）
    edges = cv2.Canny(gray, threshold1=100, threshold2=200)

    # 4. エッジ座標の抽出（白いピクセルの座標）
    y_coords, x_coords = np.where(edges != 0)  # (y, x)順になるので注意

    # 5. CSVに保存
    df = pd.DataFrame({'x': x_coords, 'y': y_coords})
    df.to_csv(output_csv, index=False)

    # 6. エッジ画像をプロット
    plt.imshow(edges, cmap='gray')
    plt.title('Edge Detection')
    plt.axis('off')
    plt.show()

    return df


df = extract_edges_and_save_csv('img/takumi.png', 'edges.csv')