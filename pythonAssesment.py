import re

# Read the article
def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File Not Found.")
        return ""
        
# Count Specific Word
def count_specific_word(text, search_word):
    if not text:
        return 0
    
    words = text.lower().split()
    count = 0

    for word in words:
        if word.strip(".,!?\"'") == search_word.lower():
            count += 1

    return count

# Most common word
def identify_most_common_word(text):
    if not text:
        return None

    words = re.findall(r'\b\w+\b', text.lower())
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = max(word_count, key=word_count.get)
    return most_common

# Average word length
def calculate_average_word_length(text):
    if not text:
        return 0

    words =  re.findall(r'\b\w+\b', text)

    total_length = 0
    count = 0

    i = 0
    while i < len(words):
        total_length += len(words[i])
        count += 1
        i += 1

    return total_length / count if count > 0 else 0

# count paragraphs
def count_paragraphs(text):
    if not text:
        return 1

    paragraphs = text.strip().split("\n\n")
    return len(paragraphs)

# Count sentences
def count_sentences(text):
    if not text:
        return 1

    sentences = re.split(r'[.!?]+', text)

    # Remove empty strings
    sentences = [s for s in sentences if s.strip()]

    return len(sentences)

# main program
def main():
    filename = "article.txt"                      

    text = read_file(filename)

    if not text:
        print("No content to analyze.")
        return

    search_word = input("Enter a word to search: ")

    print("\n--- ANALYSIS RESULT---")

    print("Word count: ", count_specific_word(text, search_word))
    print("Most common word: ", identify_most_common_word(text))
    print("Average word length: ", calculate_average_word_length(text))
    print("Paragraph count: ", count_paragraphs(text))
    print("Sentence count: ", count_sentences(text))
    
if __name__ == "__main__":
    main()    
