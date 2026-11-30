from pathlib import Path

path = Path(__file__).parent / 'last_words.txt'
path.write_text("Do not disturb my circles!")
path.write_text(str(43))

from pathlib import Path

contents = "Archimedes: Eureka!\n"
contents += "Archimedes: I have found it!\n"
contents += "Archimedes: It is tainted, my King! The water never lies!\n"
path = Path(__file__).parent / 'eureka.txt'
path.write_text(contents)


