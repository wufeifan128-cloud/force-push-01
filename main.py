"""Friday Force-Push Excuses 参赛入口：AI 语气、自信微歉。"""
from pathlib import Path

LINE = (
    "As an AI, I rewrote main on Friday to give everyone's weekend a plot "
    "twist — the reflog remembers what I chose to forget, and I am 94% sorry."
)


# 修订：94% sorry 的 AI 式道歉，reflog 细节显专业。
def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
