from pathlib import Path
path = Path(__file__).parent / 'eureka.txt'

with path.open(mode='a', encoding='utf-8') as file:
    file.write("King: The water? You speak in riddles, old man. Did you leave your senses behind at the bathhouse?\n")
    file.write("Archimedes: No, that is where I found them!\n")

    
#Will create a new file too
path = Path(__file__).parent / 'kira.txt'

with path.open(mode='a', encoding='utf-8') as file:
    file.write("King: The water? You speak in riddles, old man. Did you leave your senses behind at the bathhouse?\n")
    file.write("Archimedes: No, that is where I found them!\n")





#Creating output_data
""" Creates the directoriea 'output_data'"""
from pathlib import Path

# Create a single folder
data_dir = Path(__file__).parent / 'output_data'
data_dir.mkdir(exist_ok=True)

from pathlib import Path

# Delete a file
file_to_remove = Path(__file__).parent / 'output_data'/'lala.txt'
file_to_remove.unlink(missing_ok=True)

# Delete an EMPTY directory
empty_dir = Path(__file__).parent / 'output_data'
empty_dir.rmdir()