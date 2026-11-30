# Import the Story
from story import once_upon_a_time
from kingdom import Citizen, Minister, Lion, Den


# TODO: Setup up three lions
lion1 = Lion("Leo")
lion2 = Lion("Nardo")
lion3 = Lion("Vinci")

lions = [lion1, lion2, lion3]

# TODO: Set up the den with lions as 'babylon_den'
babylon_den = Den(lions)

# TODO: Set up ministers two ministers
# 1. Haman as 'haman' - antagonist, prays to "the King"
# 2. Daniel as 'daniel' - protagonist, prays to the "God of Israel"
haman = Minister("Haman", "the King")
daniel = Minister("Daniel", "God of Israel")

# TODO: Set up citizens

# TODO: 1. Marduk-apla as 'unfortunate_citizen' - an unfortunate citizen, prays to "Enlil"
unfortunate_citizen = Citizen("Marduk-apla", "Enlil")

# Setup the story
citizens = [unfortunate_citizen, haman, daniel]
once_upon_a_time(citizens, babylon_den, haman)