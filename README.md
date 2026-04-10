# AdwaitaLINESeed (仮)

GNOMEの等幅フォント「Adwaita Mono」のNerd Fontパッチ版と、LINEのコーポレートフォント「LINE Seed JP」を合成した、視認性に優れたプログラミング・ターミナル向け日本語等幅フォントです。

## 特徴

*   **欧文**: [Adwaita Mono Nerd Font](https://github.com/nazmulidris/adwaita-mono-nerd-font) を採用。シンプルで視認性が高いデザインに加え、開発に便利なアイコンエトセトラが含まれています。
*   **和文**: [LINE Seed JP](https://seed.line.me/index_jp.html) を採用。モダンで見やすい日本語フォント。
*   これらを合成し、プログラミングやターミナル作業に最適なバランスに調整しています。

## インストール方法

1.  GitHub の [Releases](../../releases) ページから最新のフォントファイル（`.zip`）をダウンロードします。
2.  ダウンロードしたZIPファイルを解凍し、中にある `.ttf` ファイルを取り出します。
3.  OSの標準的な手順でインストールします。
    *   **Windows**: `.ttf` ファイルを右クリックし、「インストール」または「すべてのユーザーに対してインストール」を選択します。
    *   **macOS**: `.ttf` ファイルをダブルクリックし、Font Book から「インストール」をクリックします。

## ビルド方法（開発者向け）

ソースコードから自分自身でフォントを生成（合成）する方法です。

### 動作環境・前提条件

*   Windows 環境 (バッチファイルを使用しています)
*   **FontForge** (Python スクリプトが実行可能な状態になっていること)
*   Python 3.x (仮想環境管理に `uv` を使用)

### ベースフォントの準備
リポジトリにはフォントファイルが含まれていません。ビルドを行う場合は、各自で以下のベースフォントをダウンロードし、リポジトリの同じ階層（ルートディレクトリ）に配置してください。

*   `AdwaitaMonoNerdFont-Regular.ttf`
*   `AdwaitaMonoNerdFont-Bold.ttf`
*   `LINESeedJP_TTF_Rg.ttf`
*   `LINESeedJP_TTF_Bd.ttf`

### 手順

提供されているバッチファイルを実行することでビルドが完了します。

```cmd
build.bat
```
※ FontForge のパスなどは環境に合わせて適宜修正してください。

## ライセンス

本プロジェクトは成果物とスクリプトで適用されるライセンスが異なります。

*   **合成・生成されたフォントファイル (`.ttf`)**: SIL Open Font License, Version 1.1 (OFL)
    ベースとなったAdwaita MonoおよびLINE Seed JPのライセンスを継承します。
*   **本リポジトリの生成スクリプト・コード群 (`.py`, `.bat` など)**: MIT License

## 謝辞・備考
*   本リポジトリのスクリプト解説、README等のドキュメント作成には生成AI (Gemini) の支援を受けています。
