FROM python:3.9

# OpenCV の実行に必要な OS ライブラリをインストール
RUN apt-get update && apt-get install -y libgl1

# Python ライブラリをインストール
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
COPY ./app/ .

# 作業ディレクトリを設定
WORKDIR /app
