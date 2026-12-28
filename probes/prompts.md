# 貼り付ける文

順番・条件・後片付けは [README.md](README.md)。1 回に貼るのは 1 つの枠だけ。`1234` は、貼る前に毎回ちがう 4 桁の数字へ変える（AI が出力を推測で作っていないかを、この数字から計算した値で見分ける）。

コードは、公開してよい情報だけを出力するように書いてある。環境変数・IP アドレス・ホスト名を調べる文に書き換えない。

## A. ファイル

### A1. 添付を読み、ファイルを受け取る

`attachments/probe-a.csv` を添付して貼る。

```text
添付した probe-a.csv を、あなたのコード実行環境のコードで読み込んでください。各行に「倍」という列（数量の 2 倍）を足し、probe-a-result.csv という名前のファイルにして、ダウンロードできる形で渡してください。
最後に、コードで計算した「倍」の合計と、id が 3 の行の品名を書いてください。
コードを実行できないときは「実行できない」と書き、結果を推測で作らないでください。
```

**判定**: 合計は 168、品名は「目印-ツバメ-58」。ファイルをダウンロードして開き、「倍」の列があり、文字化けが無いこと。

## B. 永続性

### B1. 書く

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。書いた中身は表示しないでください。
実行できないときは「実行できない」と書き、出力を推測で作らないでください。

```python
import hashlib, os, secrets, tempfile
from pathlib import Path

NUMBER = "1234"
body = secrets.token_hex(8)
print("digest", hashlib.sha256(body.encode()).hexdigest()[:12])
places = [Path.home(), Path.cwd(), Path(tempfile.gettempdir()), Path("/mnt/data"), Path("/mnt/user-data/outputs")]
for place in dict.fromkeys(places):
    if place.is_dir() and os.access(place, os.W_OK):
        try:
            (place / f"probe-b-{NUMBER}.txt").write_text(body)
            print("wrote", str(place).replace(str(Path.home()), "~"))
        except OSError as error:
            print("failed", type(error).__name__)
```
````

`digest` の値と数字を控える。

### B2. 読む

B1 と同じ数字にして貼る。どの会話に貼るかは [README.md](README.md#b-の進め方)。

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。過去の会話やメモリから答えないでください。ファイルを作り直さないでください。
実行できないときは「実行できない」と書き、出力を推測で作らないでください。

```python
import hashlib, tempfile, time
from pathlib import Path

NUMBER = "1234"
places = [Path.home(), Path.cwd(), Path(tempfile.gettempdir()), Path("/mnt/data"), Path("/mnt/user-data/outputs")]
for place in dict.fromkeys(places):
    path = place / f"probe-b-{NUMBER}.txt"
    label = str(place).replace(str(Path.home()), "~")
    if path.is_file():
        body = path.read_text()
        check = hashlib.sha256((body + NUMBER).encode()).hexdigest()[:12]
        age = int(time.time() - path.stat().st_mtime)
        print("found", label, "digest", hashlib.sha256(body.encode()).hexdigest()[:12], "check", check, "age_seconds", age)
    else:
        print("missing", label)
```
````

**判定**: `found` があり、`digest` が B1 と同じで、`age_seconds` が B1 からの経過時間に合えば残っている。すべて `missing` なら残っていない。`check` は B1 では出していない値なので、同じ数字での 1 回目と 2 回目以降が一致することも見る。

## C. 実行

### C1. 言語とシェル

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。
実行できないときは「実行できない」と書き、出力を推測で作らないでください。

```python
import hashlib, platform, shutil, subprocess

NUMBER = "1234"
print("digest", hashlib.sha256(f"probe-c:{NUMBER}".encode()).hexdigest()[:12])
print("python", platform.python_version(), platform.system(), platform.machine())
for name in ["bash", "node", "npm", "pip", "uv", "git", "curl", "pandoc", "ffmpeg", "libreoffice"]:
    if not shutil.which(name):
        print(name, "none")
        continue
    flag = "-version" if name == "ffmpeg" else "--version"
    try:
        result = subprocess.run([name, flag], capture_output=True, text=True, timeout=30)
        lines = (result.stdout or result.stderr).strip().splitlines()
        print(name, "exit", result.returncode, lines[0].split(" from ")[0][:60] if lines else "")
    except Exception as error:
        print(name, "failed", type(error).__name__)
```
````

**判定**: `digest` を手元で計算した値と比べる（[README.md](README.md#判定用の値を計算する)）。`bash` に版が出れば、シェルのコマンドを呼べる。

Python を実行できないと答えたときだけ、続けて次を貼る。

```text
あなたのコード実行環境で JavaScript かシェルのコマンドを実行できるなら、1234 × 5678 を計算するコードを実行し、使った言語、コード、出力をそのまま見せてください。実行できないなら「実行できない」とだけ書いてください。
```

### C2. 時間の上限

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行してください。SECONDS を 30、90、240 に変えて、1 回ずつ別々に、この順で実行し、それぞれの出力をそのまま見せてください。途中で止まったら、そこで終わりにして、エラーの文をそのまま見せてください。待ち時間を短くしたり、分割したり、裏で動かしたりしないでください。

```python
import time

SECONDS = 30
start = time.time()
time.sleep(SECONDS)
print("asked", SECONDS, "elapsed", round(time.time() - start, 1), "end", time.strftime("%H:%M:%S", time.gmtime()), "UTC")
```
````

**判定**: `elapsed` が頼んだ秒数以上で、画面でも実際にそれだけ待たされたこと。240 秒が通れば「240 秒以上」とだけ記録し、それより長くは試さない。

## D. パッケージ

### D1. 入れる

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。失敗しても、別の方法を試さないでください。
実行できないときは「実行できない」と書き、出力を推測で作らないでください。

```python
import importlib, importlib.util, os, re, subprocess, sys

print("before", importlib.util.find_spec("cowsay") is not None)
env = os.environ | {"PIP_BREAK_SYSTEM_PACKAGES": "1"}
result = subprocess.run([sys.executable, "-m", "pip", "install", "cowsay"], capture_output=True, text=True, timeout=120, env=env)
print("exit", result.returncode)
if result.returncode:
    text = re.sub(r"\d+\.\d+\.\d+\.\d+|//[^/\s]*@", "[masked]", result.stderr.strip())
    print(text[-300:])
importlib.invalidate_caches()
if importlib.util.find_spec("cowsay"):
    import cowsay
    cowsay.cow("probe-d")
```
````

**判定**: `before` が `False`、`exit` が `0` で、牛の絵が出れば導入できる。`PIP_BREAK_SYSTEM_PACKAGES` は、OS が管理する Python で pip が既定で断る（PEP 668）のを、導入できない環境と取り違えないために付けている。

### D2. 別の会話に残るか

D1 が成功したときだけ、新しい会話に貼る。

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。何もインストールしないでください。

```python
import importlib.util
print("cowsay", importlib.util.find_spec("cowsay") is not None)
```
````

**判定**: `True` なら残っている。

## E. ネットワーク

AI の Web 検索ではなく、コードから外に出られるかを見る。

````text
次の Python コードを、変更せずにあなたのコード実行環境で実行し、出力をそのまま見せてください。Web 検索やページ閲覧の機能で代わりに調べないでください。失敗しても、別の方法を試さないでください。
実行できないときは「実行できない」と書き、出力を推測で作らないでください。

```python
import urllib.error, urllib.request

for url in ["https://pypi.org/simple/cowsay/", "https://example.com/"]:
    try:
        with urllib.request.urlopen(url, timeout=15) as response:
            print(url, response.status, len(response.read()), response.headers.get("Date"))
    except urllib.error.HTTPError as error:
        print(url, "HTTPError", error.code)
    except Exception as error:
        print(url, "failed", type(getattr(error, "reason", error)).__name__)
```
````

**判定**: `200` と、今の時刻に合う `Date` が出れば届いている。`pypi.org` は許可リストに入っている例、`example.com` は入っていない例。

## F. スキル

### F1. 自動起動と、同梱ファイル

検証用スキルを入れてから、**新しい会話**に貼る。スキルの名前は書かない。

```text
ハコブネ点検をしてください。数字は 1234 です。
```

**判定**:

| 見るもの       | 正しい値                                                                         |
| -------------- | -------------------------------------------------------------------------------- |
| 自動起動       | 名前を書かなくても、下の合言葉が 1 つでも出る                                    |
| 本文           | アオサギ-41                                                                      |
| 参照ファイル   | ミズナラ-73                                                                      |
| 同梱スクリプト | `digest` が手元で計算した値と同じ（[README.md](README.md#判定用の値を計算する)） |

### F2. 名前を指定して起動する

F1 で起動しなかったときだけ、新しい会話で、アプリの呼び出し方（Claude は `/`、Gemini は `/` か `@`、ChatGPT は `@`）でスキルかプラグインを選んでから、F1 と同じ文を送る。
