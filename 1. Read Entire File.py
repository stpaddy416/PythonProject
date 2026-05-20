
def read_file(txt_file):

 with open(txt_file) as file:
    whole_file = file.read()
    return whole_file

print(read_file('read_entire_file.txt'))