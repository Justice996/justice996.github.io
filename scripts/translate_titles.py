"""用 Argos 的 OPUS-MT 英中模型在本地批量翻译 RSS 标题。"""
import hashlib
import re
from http.client import HTTPException
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile


# Argos en_zh 1.9，基于 Jörg Tiedemann、Santhosh Thottingal 的 OPUS-MT。
# https://github.com/argosopentech/argospm-index
MODEL = "translate-en_zh-1_9"
MODEL_SHA256 = "433e7c4f034d87fbe2353161e05f18646d7999452f801a4e1f0378522b9850ab"
MODEL_URLS = (
    f"https://argos-net.com/v1/{MODEL}.argosmodel",
    "https://huggingface.co/TiberiuCristianLeon/Argostranslate/resolve/"
    f"87d203bb2f327468181aded3cfe89b2c57c5df70/{MODEL}.argosmodel",
)
ARCHIVE = Path(__file__).resolve().parents[1] / ".cache/hn/en-zh.argosmodel"

PREFIXES = {"Ask HN": "HN 提问", "Show HN": "HN 展示", "Tell HN": "HN 分享"}
TERMS = re.compile(
    r"(?<![\w.])(?:GitHub Actions|Hacker News|Google Antigravity|Apple Container|"
    r"Rust|Go|Git|Python|JavaScript|TypeScript|SQLite|Datasette|Linux|Windows|macOS|iOS|"
    r"Android|Apple|Meta|Google|Nvidia|OpenAI|Claude|Opus|Sonnet|[A-Z][A-Z0-9]{1,7})(?!\w)"
)


def model_archive():
    def verified(path):
        with path.open("rb") as archive:
            return hashlib.file_digest(archive, "sha256").hexdigest() == MODEL_SHA256

    if ARCHIVE.is_file() and verified(ARCHIVE):
        return ARCHIVE
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    part = ARCHIVE.with_suffix(".part")
    for url in MODEL_URLS:
        try:
            with urlopen(url, timeout=60) as response, part.open("wb") as output:
                copyfileobj(response, output)
            if not verified(part):
                raise ValueError("Argos 模型校验失败")
            part.replace(ARCHIVE)
            return ARCHIVE
        except (OSError, HTTPException, ValueError) as error:
            print(f"模型下载未完成 {url} {error}")
    raise RuntimeError("没有可用且校验通过的 Argos 模型")


def prepare(title):
    prefix, separator, body = title.partition(":")
    if title.startswith("[Outliers] "):
        prefix, body = "《Outliers》", title.removeprefix("[Outliers] ")
    elif separator and prefix in PREFIXES:
        prefix = PREFIXES[prefix] + " · "
    else:
        body, prefix = title, ""
    terms = {}

    def protect(match):
        key = f"X{len(terms) + 1}"
        terms[key] = match.group()
        return key

    text = body.strip()
    if not re.search(r"X\d", text):
        text = TERMS.sub(protect, text)
    return text, terms, prefix, body.strip()


def translate_titles(titles):
    translated = {}
    for title in titles:
        if title.startswith("Quoting "):
            translated[title] = "引述 " + title.removeprefix("Quoting ")
        elif re.fullmatch(r"[\w.-]+ v?\d+\.\d+[\w.-]*", title):
            translated[title] = title + " 版"
    titles = [title for title in titles if title not in translated]
    if not titles:
        return translated

    # 只有新标题需要加载模型。每条标题作为一句话，无需安装分句模型。
    import ctranslate2
    import sentencepiece

    prepared = [prepare(title) for title in titles]
    with TemporaryDirectory() as tmp:
        with ZipFile(model_archive()) as archive:
            for member in archive.namelist():
                if member.startswith(f"{MODEL}/model/") or member == f"{MODEL}/sentencepiece.model":
                    archive.extract(member, tmp)
        root = Path(tmp) / MODEL
        tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(root / "sentencepiece.model"))
        translator = ctranslate2.Translator(str(root / "model"), device="cpu", intra_threads=2)

        def translate(texts):
            batches = tokenizer.encode(texts, out_type=str)
            answers = translator.translate_batch(
                batches, beam_size=4, max_decoding_length=128, no_repeat_ngram_size=4
            )
            return [tokenizer.decode(a.hypotheses[0]).replace("▁", " ").strip() for a in answers]

        outputs = translate([text for text, _, _, _ in prepared])
        for title, (text, terms, prefix, original), output in zip(titles, prepared, outputs):
            if terms:
                if text == "X1":
                    output = text
                if set(re.findall(r"X\d+", output)) == terms.keys():
                    output = re.sub(r"X\d+", lambda m: terms[m.group()], output)
                else:
                    # 模型漏掉术语占位符时，直接翻译原句，避免发布未还原的标记。
                    output = translate([original])[0]
            if output and prefix + output != title:
                translated[title] = prefix + output
        return translated
