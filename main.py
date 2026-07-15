import sys
from bisect import bisect_left

WORDLIST_PATH = "wordlist.txt"


def load_words(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f if line.strip()]
    words.sort()
    return words


def find_words_by_prefix(words: list[str], prefix: str) -> list[str]:
    if not prefix:
        return []

    start = bisect_left(words, prefix)
    end = bisect_left(words, prefix + chr(0x10FFFF))
    matches = words[start:end]

    return sorted(matches, key=lambda word: (len(word), word))


def main() -> None:
    words = load_words(WORDLIST_PATH)
    print("단어 사전을 로드했습니다. 접두사를 입력하세요. 종료하려면 빈 줄을 입력하세요.")

    while True:
        prefix = input("접두사: ").strip()
        if not prefix:
            print("프로그램을 종료합니다.")
            break

        matches = find_words_by_prefix(words, prefix)
        if not matches:
            print("일치하는 단어가 없습니다.")
            continue

        print(f"{len(matches)}개 발견")
        for word in matches:
            print(word)


if __name__ == "__main__":
    main()
