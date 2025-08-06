from PIL import Image
from assetsTreatment import create_matrix_of_photo, combine_tiles_to_image, repeat_tiles
from dotenv import load_dotenv
import os

load_dotenv()
seasons = os.getenv('SEASONS', 'Fall')
assets = f'fisheringApp/static/fisheringApp/images/{seasons}.png'
tilesize = 16
matrix = create_matrix_of_photo(assets, tilesize)
tiles = {
    'dark_water': matrix[9][7],
    'sand': matrix[8][2],
    'water_sand': matrix[7][1],
    'clean_water': matrix[5][6],
    'medium_water': matrix[7][6],
}

random_tiles = {
    'dark_ocean': [matrix[10][7], matrix[11][7], matrix[16][26], matrix[16][27]],
    'sand': [matrix[1][1], matrix[2][1], matrix[3][1], matrix[8][1], matrix[9][1]],
    'clean_ocean': [matrix[12][7], matrix[12][8], matrix[12][9]],
    'medium_ocean': [matrix[4][8],matrix[4][9], matrix[0][10]]
}

# Blocks
darkocean = repeat_tiles(tiles['dark_water'], tilesize, 20, 50, random=random_tiles['dark_ocean'], quantity=30)
sand = repeat_tiles(tiles['sand'], tilesize, 19, 45, random=random_tiles['sand'], quantity=20)
watersandX = repeat_tiles(tiles['water_sand'], tilesize, 19, 1)
watersandY = repeat_tiles(tiles['water_sand'], tilesize, 1, 45)
cleanoceanX = repeat_tiles(tiles['clean_water'], tilesize, 20, 5)
cleanoceanY = repeat_tiles(tiles['clean_water'], tilesize, 20, 50, random=random_tiles['clean_ocean'], quantity=10)
mediumocean = repeat_tiles(tiles['medium_water'], tilesize, 20, 50, random=random_tiles['medium_ocean'],quantity=5)


# Background
background = Image.new('RGBA', (tilesize*80, tilesize*50), (0, 0, 0, 0))
background.paste(sand, (0, 0))
background.paste(watersandY, (19*tilesize, 0))
background.paste(watersandX, (0, 43*tilesize))
background.paste(cleanoceanY, (20*tilesize, 0))
background.paste(cleanoceanX, (0, 45*tilesize))
background.paste(mediumocean, (40*tilesize, 0))
background.paste(darkocean, (60*tilesize, 0))

# Transition tiles
clean_medium_water_transition = Image.open('fisheringApp/static/fisheringApp/assets/clean_medium/2.png')
for i in range(0, 50, 4):
    background.paste(clean_medium_water_transition, (39*tilesize, i*tilesize))


medium_dark_water_transition = Image.open('fisheringApp/static/fisheringApp/assets/medium_dark/2.png')
for i in range(0, 50, 4):
    background.paste(medium_dark_water_transition, (59*tilesize, i*tilesize))


sand_ocean_transition = Image.open('fisheringApp/static/fisheringApp/assets/sand_ocean/1.png')
for i in range(0, 44, 4):
    background.paste(sand_ocean_transition, (20*tilesize, i*tilesize), mask=sand_ocean_transition)
sand_ocean_transition = sand_ocean_transition.rotate(-90, expand=True)
for i in range(0, 20, 4):
    background.paste(sand_ocean_transition, (i*tilesize, 44*tilesize), mask=sand_ocean_transition)
sand_ocean_transition2 = Image.open('fisheringApp/static/fisheringApp/assets/sand_ocean/2.png')
background.paste(sand_ocean_transition2, (19*tilesize, 44*tilesize), mask=sand_ocean_transition2)

sand_dried_transition = Image.open('fisheringApp/static/fisheringApp/assets/sand_dried/1.png')
for i in range(0, 44, 4):
    background.paste(sand_dried_transition, (18*tilesize, i*tilesize), mask=sand_dried_transition)
sand_dried_transition = sand_dried_transition.rotate(-90, expand=True)
for i in range(0, 20, 4):
    background.paste(sand_dried_transition, (i*tilesize, 42*tilesize), mask=sand_dried_transition)
sand_dried_transition2 = Image.open('fisheringApp/static/fisheringApp/assets/sand_dried/2.png')
background.paste(sand_dried_transition2, (18*tilesize, 42*tilesize), mask=sand_dried_transition2)


# Objects of scenario
store = Image.open('fisheringApp/static/fisheringApp/assets/store.png')
bridge_sand = Image.open('fisheringApp/static/fisheringApp/assets/bridge/1.png')
bridge2left = Image.open('fisheringApp/static/fisheringApp/assets/bridge/2left.png')
bridge2mid = Image.open('fisheringApp/static/fisheringApp/assets/bridge/2mid.png')
bridge2right = Image.open('fisheringApp/static/fisheringApp/assets/bridge/2right.png')

background.paste(bridge_sand, (5*tilesize, 43*tilesize), mask=bridge_sand)
background.paste(bridge2left, (9*tilesize, 43*tilesize), mask=bridge2left)
background.paste(bridge2mid, (12*tilesize, 46*tilesize), mask=bridge2mid)
background.paste(bridge2right, (21*tilesize, 43*tilesize), mask=bridge2right)
background.paste(store, (12*tilesize, 36*tilesize), mask=store)

# Show
background.save(f'fisheringApp/static/fisheringApp/backgrounds/{seasons}.png')
background.show()


