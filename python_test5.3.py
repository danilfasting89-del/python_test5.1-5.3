import string


def make_hashtag(s: str) -> str:

    cleaned = ''.join(ch for ch in s if ch not in string.punctuation)

    words = cleaned.split()

    if not words:
        return ''

    capitalized_words = [word.capitalize() for word in words]

    hashtag = '#' + ''.join(capitalized_words)

    if len(hashtag) > 140:
        hashtag = hashtag[:140]

    return hashtag


if __name__ == "__main__":
    print(make_hashtag('Python Community'))
    print(make_hashtag('i like python community!'))
    print(make_hashtag('Should, I. subscribe? Yes!'))