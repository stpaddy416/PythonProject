with open('pets.txt') as file:
    file_data = file.read()
    updated_data = file_data.replace('cats','dogs')
    print(updated_data)








# 9. Replace Word in File
# Read a file and replace every occurrence of:
# cat
# with:
# dog
# Then print the updated contents.