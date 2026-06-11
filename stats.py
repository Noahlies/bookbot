def get_num_words(text):
	words = text.split()
	return len(words)

def get_num_characters(text):
	characters = {}

	for char in text:
		lowercase_char = char.lower()
		if lowercase_char in characters:
			characters[lowercase_char] += 1
		else:
			characters[lowercase_char] = 1
	return characters

def sort_on(char_count_tuple):
	return char_count_tuple[1]

def chars_dict_to_sorted_list(chars_dict):
	chars_list = []

	for char in chars_dict:
		count = chars_dict[char]
		chars_list.append((char, count))

	sorted_chars = sorted(chars_list, reverse=True, key=sort_on)
	return sorted_chars
