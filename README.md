# insta_clone

Django 5.2 LTS を用いた Instagram 風の Web アプリケーションです。
個人開発・学習用として、**認証・認可（IDOR対策）・画像アップロード検証・環境変数分離**などのセキュリティ基礎を意識して構築しています。

## 技術スタック

| カテゴリ | 技術 |
| :--- | :--- |
| Language / Framework | Python 3.x / Django 5.2 LTS |
| Image Processing | Pillow |
| Environment Config | python-dotenv |
| Database | SQLite（開発環境） |
| Editor / VCS | Cursor / Git / GitHub |

## 主な機能（開発予定を含む）

- **認証・プロフィール（`accounts`）**: カスタムユーザーモデル（`AbstractUser` 継承）、新規登録・ログイン・ログアウト、プロフィール表示/編集
- **投稿・コメント（`posts`）**: 画像・キャプション投稿の作成・一覧・詳細・編集・削除、コメント機能
- **ソーシャル機能（`social`）**: いいね、フォロー/アンフォロー、フォロー中ユーザーのタイムライン

## ディレクトリ構成

```text
insta_clone/
├── config/          # プロジェクト設定（settings.py, urls.py, wsgi.py 等）
├── accounts/        # ユーザー認証・カスタムユーザー・プロフィール
├── posts/           # 投稿（画像・キャプション）・コメント
├── social/          # いいね・フォロー・タイムライン
├── templates/       # HTML テンプレート
├── .env.example     # 環境変数の見本（Git管理対象）
├── .gitignore       # Git管理から除外するファイル定義
├── manage.py
└── requirements.txt
