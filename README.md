# sora-lambda-python-sample

## 準備

### devcontainerのinstall

[インストール参考資料](https://blog.kinto-technologies.com/posts/2022-12-10-VSCodeDevContainer/)

### gitの設定
ホスト側のgit情報をもとにdevcontainer内でgitを使う設定になっています。

```
git config --global user.name xxxx
git config --global user.email xxxx@xxxx.com
```

## 動作確認

### devcontainerの起動

1. vscode上で「ctrl + shift + P」を入力
2. 「Dev Containers: Rebuild and Reopen in Container 」を選択
3. 開発用途に応じたdevcontainerを選択

### パッケージマネージャ "uv" について

[https://note.alhinc.jp/n/n8456e2967ce7#51f8c4a8-b949-40cd-b05f-e0c0af351dd8](https://note.alhinc.jp/n/n8456e2967ce7#51f8c4a8-b949-40cd-b05f-e0c0af351dd8)

## 開発下での実行方法

```
python -c "import lambda_function; lambda_function.lambda_handler(None, None)"
```

## クローンしたこのツールを自分の環境下で使う場合

devcontainerを立ち上げた後、以下コマンドを実行し、gitリポジトリを初期化してください

```
rm -rf .git && git init
```

## AWS Lambdaへのデプロイについて

メンターまでお問い合わせください。