from PIL import Image
from assetsTreatment import create_matrix_of_photo, transition_generator, combine_tiles_to_image
from dotenv import load_dotenv
import os

load_dotenv()
seasons = os.getenv('SEASONS', 'Summer')
assets = f'fisheringApp/static/fisheringApp/images/{seasons}.png'
tilesize = 16
matrix = create_matrix_of_photo(assets, tilesize)

clean_medium_dark = {
    'clean_water': matrix[5][6],
    'clean_medium_water1': matrix[5][5],
    'clean_medium_water2': matrix[16][11],
    'clean_medium_water3': matrix[6][5],
    'clean_medium_water4': matrix[6][6],
    'clean_medium_water5': matrix[5][7],
    'clean_medium_water6': matrix[6][7],
    'medium_water': matrix[7][6],
    'medium_dark_water1': matrix[7][5],
    'medium_dark_water3': matrix[8][5],
    'medium_dark_water4': matrix[8][6],
    'medium_dark_water5': matrix[7][7],
    'medium_dark_water6': matrix[8][7],
    'dark_water': matrix[9][7],
}

sand = {
    'water_sand': matrix[7][1],
    'sand_clean2': matrix[6][15],
    'sand_clean3': matrix[7][15],
    'sand_clean_corner': matrix[7][14],
    'sand_clean_up_corner': matrix[7][13],
    'sand_dried1': matrix[3][4],
    'sand_dried2': matrix[3][5],
}

clean_medium_dark['clean_medium_water1'] = clean_medium_dark['clean_medium_water1'].rotate(90, expand=True)
clean_medium_dark['clean_medium_water2'] = clean_medium_dark['clean_medium_water2'].rotate(90, expand=True)
clean_medium_dark['clean_medium_water3'] = clean_medium_dark['clean_medium_water3'].rotate(90, expand=True)
clean_medium_dark['clean_medium_water4'] = clean_medium_dark['clean_medium_water4'].rotate(180, expand=True)
clean_medium_dark['clean_medium_water5'] = clean_medium_dark['clean_medium_water5'].rotate(90, expand=True)
clean_medium_dark['clean_medium_water6'] = clean_medium_dark['clean_medium_water6'].rotate(180, expand=True)

clean_medium_dark['medium_dark_water1'] = clean_medium_dark['medium_dark_water1'].rotate(90, expand=True)
clean_medium_dark['medium_dark_water2'] = clean_medium_dark['medium_dark_water3'].rotate(180, expand=True)
clean_medium_dark['medium_dark_water3'] = clean_medium_dark['medium_dark_water3'].rotate(90, expand=True)
clean_medium_dark['medium_dark_water4'] = clean_medium_dark['medium_dark_water4'].rotate(180, expand=True)
clean_medium_dark['medium_dark_water5'] = clean_medium_dark['medium_dark_water5'].rotate(90, expand=True)
clean_medium_dark['medium_dark_water6'] = clean_medium_dark['medium_dark_water6'].rotate(180, expand=True)

sand['sand_clean1'] = sand['sand_clean3'].rotate(-90, expand=True)


# Create a block of tiles for the transition clean_medium_water

outpath = 'fisheringApp/static/fisheringApp/assets/clean_medium/1.png'
first_transition_clean = [
    [clean_medium_dark['clean_water']]*4,
    [clean_medium_dark['clean_medium_water2'], clean_medium_dark['clean_medium_water4'],
        clean_medium_dark['clean_medium_water4'], clean_medium_dark['clean_medium_water3']],
]
# transition_generator(first_transition_clean, tilesize, outpath)


outpath2 = 'fisheringApp/static/fisheringApp/assets/clean_medium/2.png'
second_transition_clean = [
    [clean_medium_dark['clean_medium_water4'], clean_medium_dark['clean_medium_water5'] 
        ,clean_medium_dark['clean_medium_water6'], clean_medium_dark['clean_medium_water4']],
    [clean_medium_dark['medium_water']]*4,
]
# transition_generator(second_transition_clean, tilesize, outpath2)

# Create a block of tiles for the transition medium_dark_water
outpath3 = 'fisheringApp/static/fisheringApp/assets/medium_dark/1.png'
first_transition_medium = [
    [clean_medium_dark['medium_water']]*4,
    [clean_medium_dark['medium_dark_water2'], clean_medium_dark['medium_dark_water4'],
        clean_medium_dark['medium_dark_water4'], clean_medium_dark['medium_dark_water3']],
]
# transition_generator(first_transition_medium, tilesize, outpath3)

outpath4 = 'fisheringApp/static/fisheringApp/assets/medium_dark/2.png'
second_transition_medium = [
    [clean_medium_dark['medium_dark_water4'], clean_medium_dark['medium_dark_water5'] 
        ,clean_medium_dark['medium_dark_water1'], clean_medium_dark['medium_dark_water4']],
    [clean_medium_dark['dark_water']]*4,
]
# transition_generator(second_transition_medium, tilesize, outpath4)

outpath5 = 'fisheringApp/static/fisheringApp/assets/sand_ocean/1.png'
first_transition_sand_ocean = [
    [sand['water_sand']]*4,
    [sand['sand_clean3'], sand['sand_clean2'], sand['sand_clean2'], sand['sand_clean3']],
]
# transition_generator(first_transition_sand_ocean, tilesize, outpath5)

outpath6 = 'fisheringApp/static/fisheringApp/assets/sand_ocean/2.png'
second_transition_sand_ocean = [
    [sand['water_sand'], sand['sand_clean1'], clean_medium_dark['clean_water'], clean_medium_dark['clean_water']],
    [sand['sand_clean_up_corner'], sand['sand_clean_corner'], clean_medium_dark['clean_water'], clean_medium_dark['clean_water']],
    [sand['sand_clean_corner'], clean_medium_dark['clean_water'], clean_medium_dark['clean_water'], clean_medium_dark['clean_water']],
]
# combine_tiles_to_image(second_transition_sand_ocean, tilesize, outpath6)

outpath7 = 'fisheringApp/static/fisheringApp/assets/sand_dried/1.png'
first_transition_sand_dried = [
    [sand['sand_dried1']]*4,
    [sand['water_sand']]*4,
]
# transition_generator(first_transition_sand_dried, tilesize, outpath7)

outpath8 = 'fisheringApp/static/fisheringApp/assets/sand_dried/2.png'
second_transition_sand_dried = [
    [sand['sand_dried2'], sand['water_sand']],
    [sand['water_sand'], sand['water_sand']],
]
combine_tiles_to_image(second_transition_sand_dried, tilesize, outpath8)
