def get_number_words(string):
    return len(string.split())


def get_char_count(string):
    chars = {}
    for word in string.lower().split():
        for char in word:
            if char not in chars.keys():
                chars[char] = 1
                continue
            chars[char] += 1
    return chars


def sort_char_counts(chars):
    sorted_list = []
    for key in chars:
        sorted_list.append({"char": key, "num": chars[key]})

    def sort_on(items):
        return items["num"]

    sorted_list.sort(reverse=True, key=sort_on)

    return sorted_list
