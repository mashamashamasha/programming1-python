from pathlib import Path

#path = Path('pi_digits.txt')
path = Path(__file__).parent / 'pi_digits.txt'  #goes to the parent 'lecture' and then searches for the file
contents = path.read_text()
print(contents)