from bisect import bisect_left

WORDLIST_PATH = "wordlist.txt"


def load_words(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f if line.strip()]
    words.sort()
    return words


def find_words(words: list[str], query: str) -> list[str]:
    if not query:
        return []

    parts = query.split()
    prefix = parts[0]
    include_terms = parts[1:]

    if not prefix:
        return []

    start = bisect_left(words, prefix)
    end = bisect_left(words, prefix + chr(0x10FFFF))
    matches = words[start:end]

    if include_terms:
        return sorted(
            matches,
            key=lambda word: (
                0 if not all(term in word for term in include_terms) else 1,
                sum(word.count(term) for term in include_terms),
                len(word),
                word,
            ),
        )

    return sorted(matches, key=lambda word: (len(word), word))


def main() -> None:
    words = load_words(WORDLIST_PATH)
    print("단어 사전을 로드했습니다. 검색어를 입력하세요. 종료하려면 빈 줄을 입력하세요.")

    while True:
        query = input("검색어: ").strip()
        if not query:
            print("프로그램을 종료합니다.")
            break

        matches = find_words(words, query)
        if not matches:
            print("일치하는 단어가 없습니다.")
            continue

        print(f"{len(matches)}개 발견")
        for word in matches:
            print(word)


if __name__ == "__main__":
    main()
