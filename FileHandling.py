try:
    # Step 1: Write and Read the file
    with open("input.txt", "w") as file:
        file.write("Hello world! This is a test file.\nIt contains multiple lines of text.\nLet's count the words and convert to uppercase.\nThen write the processed text and the word count to a new file called output.txt.\nAnd print a success message once the new file is created.")

    with open("input.txt", "r") as file:
        text = file.read()
        # print(text)

    # Step 2: Count words
    word_count = len(text.split())

    # Step 3: Convert to uppercase
    uppercase_text = text.upper()

    # Step 4: Write results to output.txt
    with open("output.txt", "w") as file:
        file.write(uppercase_text + "\n\n")
        file.write("Word count: " + str(word_count))

    # Step 5: Print success message
    print("Processing complete! Output saved to output.txt")

except FileNotFoundError:
    print("Error: input.txt not found. Please create the file and try again.")
