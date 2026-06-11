import sys

from stats import get_num_words, get_num_characters, chars_dict_to_sorted_list

def get_book_text(filepath):
	with open(filepath) as f:
		file_contents = f.read()
	return file_contents

def print_report(book_path, num_words, sorted_chars):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	print("----------- Word Count ----------")
	print(f"Found {num_words} total words")
	print("--------- Character Count -------")

	for char_count in sorted_chars:
		char = char_count[0]
		count = char_count[1]

		if not char.isalpha():
			continue
		print(f"{char}: {count}")

		print("============= END ===============")


def main():
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)


	book_path = sys.argv[1]
	book_text = get_book_text(book_path)


	num_words = get_num_words(book_text)
	chars_dict = get_num_characters(book_text)
	sorted_chars = chars_dict_to_sorted_list(chars_dict)

	print_report(book_path, num_words, sorted_chars)


main()
