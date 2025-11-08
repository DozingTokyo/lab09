num_books = 1
line_length = 128
lines_per_page = 64
char_window = []
line_window = {}
pages = {}
line_number = 0
page_number = 0

def clean_text(line):
    line = line.strip().replace('-', '')
    line += ' '
    return line

def process_char(c):
    global char_window
    char_window.append(c)
    if len(char_window) == line_length:
        add_line()

def add_line():
    global char_window, line_window, line_number
    line_number += 1
    process_page(''.join(char_window), line_number)
    char_window.clear()

def process_page(line, line_num):
    global line_window, pages, page_number
    line_window[line_num] = line
    if len(line_window) == lines_per_page:
        add_page()

def add_page():
    global line_window, pages, page_number
    page_number += 1
    pages[page_number] = line_window.copy()
    line_window.clear()

def read_book(file_path):
    global char_window, line_window
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        for line in file:
            cleaned = clean_text(line)
            if cleaned.strip():
                for c in cleaned:
                    process_char(c)
    if len(char_window) > 0:
        add_line()
    if len(line_window) > 0:
        add_page()

def process_books(*paths):
    for path in paths:
        print(f"Reading {path} ...")
        read_book(path)
    print(f"Processed {len(pages)} pages total.")

def generate_codebook():
    global pages
    codebook = {}
    for page_num, lines in pages.items():
        for line_num, line in lines.items():
            for pos, char in enumerate(line):
                codebook.setdefault(char, []).append(f"{page_num}-{line_num}-{pos}")
    return codebook

if __name__ == "__main__":
    books = ["books/The_Great_Gatsby.txt", "books/Tess_of_the_dUrbervilles.txt"]
    process_books(*books)
    cb = generate_codebook()
    print(f"Total characters mapped: {len(cb)}")
    print("Example entry for 'e':", cb.get('e', [])[:5])
