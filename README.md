LLM にテキストベースでドット絵を描かせるためのツール。
requirements.txt に記載のパッケージを pip 等でインストールすること。

# 利用方法
json 形式で記載されたテキストを与えると png 形式で画像を出力する。
以下のように実行する。
```bash
python .\dast.py .\sample_red_cross.json .\red_cross.png
```
引数の意味は以下
```bash
python .\dast.py <入力 json ファイルのパス> <出力画像のパス>
```

# json ファイルのフォーマット
以下のようなフォーマットで記載する。
```json
{
    "size":{
        "width": 3,
        "height": 3
    },
    "palette":[
        {
            "r": 0,
            "g": 0,
            "b": 0
        },
        {
            "r": 255,
            "g": 0,
            "b": 0
        }
    ],
    "dots":[
        {
            "x": 0,
            "y": 0,
            "colorId": 1
        },
        {
            "x": 2,
            "y": 0,
            "colorId": 1
        },
        {
            "x":1,
            "y":1,
            "colorId": 1
        },
        {
            "x":0,
            "y":2,
            "colorId": 1
        },
        {
            "x":2,
            "y":2,
            "colorId": 1
        }
    ],
    "pixelPerDot": 100,
    "backgroundTransparent": true
}
```
|パラメータ|意味|
|---------|----|
|size | 出力されるドット絵のドット数。画像の解像度ではない。上記のサンプルの場合は3ドットx3ドットの画像になる|
|palette|色情報のリスト。必ず1色以上持つ必要がある。先頭の色が背景色として使用される。|
|dots|各ドットの色。 colorId は palette 中の色のインデックス (0始まり) を示している。指定されていないドットの色は背景色になる。|
|pixelPerDot (optional) | 出力される画像の中で 1 ドットが何ピクセルで描かれるか。上のサンプルの場合、3x3の各ドットが100x100ピクセルで描かれるので、出力画像のサイズは 300x300 になる。指定がない場合は1ドット=1ピクセルになる。 |
|backgroundTransparent (optional)| true の場合、背景色を指定したところは透明になる。デフォルトは false|

上記サンプルを入力したら以下が出力される。

![red_cross](./red_cross.png)