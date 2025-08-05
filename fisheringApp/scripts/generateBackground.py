from PIL import Image
from assetsTreatment import create_matrix_of_photo, combine_tiles_to_image, repeat_tiles

assets = 'fisheringApp/static/fisheringApp/images/assetsPraia.png'
tilesize = 16
matrix = create_matrix_of_photo(assets, tilesize)
tiles = {
    'water': matrix[9][7],
    'sand': matrix[8][2],
    'water_sand': matrix[7][1],
    'clear_water': matrix[5][6],
}

# Blocks
darkocean = repeat_tiles(tiles['water'], tilesize, 80, 50)
sand = repeat_tiles(tiles['sand'], tilesize, 20, 45)
watersandY = repeat_tiles(tiles['water_sand'], tilesize, 1, 45)
watersandX = repeat_tiles(tiles['water_sand'], tilesize, 19, 1)
clearoceanY = repeat_tiles(tiles['clear_water'], tilesize, 20, 50)
clearoceanX = repeat_tiles(tiles['clear_water'], tilesize, 20, 5)


# Background
background = Image.new('RGBA', (tilesize*80, tilesize*50), (0, 0, 0, 0))
background.paste(darkocean, (0, 0))
background.paste(sand, (0, 0))
background.paste(watersandY, (19*tilesize,  0))
background.paste(watersandX, (0, 44*tilesize))
background.paste(clearoceanY, (20*tilesize, 0))
background.paste(clearoceanX, (0, 45*tilesize))
background.show()

