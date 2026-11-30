from pathlib import Path 

path = Path(__file__).parent / 'pi_million_digits.txt'
content = path.read_text()
# We need to make a new string because of \n in the original string
pi_string = ''
lines = content.splitlines()
for line in lines: 
    pi_string += line.lstrip()
#print(content)

date = input('Enter your date of birth:')
if date in pi_string:
    print('Your birthday appears in the first million digits of pi!')
else:
    print('Your birthday does not appear in the first million digits of pi.')

