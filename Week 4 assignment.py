# Week 4A Assignment
# Topic: File Handling and Exception Handling
# Developed by Vibrant Tech Solutions (VTS)

# This program will:
# 1️⃣ Ask the user for a filename to read
# 2️⃣ Read the file content
# 3️⃣ Modify the text (for example, make it uppercase)
# 4️⃣ Write the modified text into a new file
# 5️⃣ Handle possible errors (like file not found)


def read_and_modify_file():
    try:
        # Step 1: Ask the user to enter the filename they want to read
        filename = input("Enter the filename to read: ")

        # Step 2: Try to open the file in read mode ('r')
        with open(filename, 'r') as file:
            content = file.read()  # Read the whole file content
            print("\n✅ Original file content successfully read!")

        # Step 3: Modify the content (for example: make all text uppercase)
        modified_content = content.upper()

        # Step 4: Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"\n✅ Modified content has been written to '{new_filename}' successfully!")

    # Step 5: Handle common errors using exception handling
    except FileNotFoundError:
        print("\n❌ Error: The file you entered was not found. Please check the name and try again.")
    except PermissionError:
        print("\n❌ Error: Permission denied. You cannot read or write this file.")
    except Exception as e:
        print(f"\n⚠️ An unexpected error occurred: {e}")


# --- Program Execution ---
read_and_modify_file()