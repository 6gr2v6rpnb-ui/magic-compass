# MAGIC COMPASS

東京ディズニーリゾート旅行のための、非公式・個人用の計画ツールです。
同行者の条件に合わせた攻略コースの比較、ホテルの評価と予約開始日の計算、旅行費用のシミュレーションができます。

> 東京ディズニーリゾートおよび関連企業とは関係ありません。予約・購入は必ず公式サイトで行ってください。

## 使い方

- GitHub Pages で公開した `index.html` をスマートフォンで開き、ブラウザの「ホーム画面に追加」でアプリとして使えます（PWA）。
- 入力したデータは、その端末のブラウザの中にだけ保存されます。サーバーには送りません。
- 別の端末に移すときは「設定 → バックアップをコピー／復元」を使います。

## 構成

| パス | 内容 |
|---|---|
| `src/app.html` | アプリの本体（HTML・CSS・JavaScript） |
| `data/attr.json` | アトラクション一覧（位置・標準待ち時間の初期値・DPA対象） |
| `data/snap.json` | 待ち時間の実測スナップショット（外部に接続できないときの代替） |
| `tools/build.py` | データを埋め込んで `index.html` を作る |
| `collector/collect.py` | 待ち時間の定点収集（標準ライブラリのみ） |
| `.github/workflows/collect.yml` | 収集を15分ごと（日本時間 8:07〜21:52）に実行し、`data` ブランチへ保存 |

## ビルド

```sh
python3 tools/build.py --public        # 公開用 index.html（初期データは一般的なサンプル）
python3 tools/build.py --private-out   # 個人用 private/index.html（Git管理外）
```

## データの出典

- 待ち時間・運営状況・DPA価格・位置：[ThemeParks.wiki](https://themeparks.wiki/) API
- 標準待ち時間・ホテル料金帯などの推定値は画面上で「推定」と表示しています。収集データが貯まったら実データの統計に置き換えます。

## 初期設定（リポジトリ管理者が1回だけ行う）

1. Settings → Pages → Source を「Deploy from a branch」、Branch を `main` / `/ (root)` にする。
2. Actions タブで `collect-wait-times` を開き、「Run workflow」で1回手動実行して `data` ブランチができることを確認する。
