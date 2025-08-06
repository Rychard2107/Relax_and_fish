from assetsTreatment import create_matrix_of_photo, combine_tiles_to_image
from dotenv import load_dotenv
import os

load_dotenv()
seasons = os.getenv('SEASONS', 'Summer')
assets = f'fisheringApp/static/fisheringApp/images/{seasons}.png'
tilesize = 16
matrix = create_matrix_of_photo(assets, tilesize)

# Store:

storeM = [row[21:31] for row in matrix[0:10]]
output_path_store = 'fisheringApp/static/fisheringApp/assets/store.png'
combine_tiles_to_image(storeM, tilesize, output_path_store)


# Firepit:

firepitM = [row[10:12] for row in matrix[3:5]]
output_path_firepit = 'fisheringApp/static/fisheringApp/assets/firepit.png'
combine_tiles_to_image(firepitM, tilesize, output_path_firepit)


# Bridge:

bridgeM = [
    [matrix[10][26], matrix[10][29], matrix[10][27], matrix[10][28], matrix[10][29], matrix[10][30]],
    [matrix[11][26], matrix[11][29], matrix[11][27], matrix[11][28], matrix[11][29], matrix[11][30]],
    [matrix[12][26], matrix[12][29], matrix[12][27], matrix[12][28], matrix[12][29], matrix[12][30]],
    [matrix[13][26], matrix[13][29], matrix[13][27], matrix[13][28], matrix[13][29], matrix[13][30]],
    [matrix[14][26], matrix[14][29], matrix[14][27], matrix[14][28], matrix[14][29], matrix[14][30]],
]
output_path_bridge1 = 'fisheringApp/static/fisheringApp/assets/bridge/1.png'
combine_tiles_to_image(bridgeM, tilesize, output_path_bridge1)


building_bridge = {
    'end_top_left': matrix[10][24],
    'top_left': matrix[11][24],
    'top_mid': matrix[12][24],
    'top_right': matrix[13][24],
    'end_top_right': matrix[14][24],
    'end_mid_left': matrix[10][25],
    'end_mid_right': matrix[14][25],
    'mid_mid': matrix[12][28],
    'bot_mid': matrix[12][29],
    'empty': matrix[16][28],
    'sustent': matrix[13][30],
    'no_sustent': matrix[12][30]
}
output_path_bridge_left = 'fisheringApp/static/fisheringApp/assets/bridge/2left.png'
output_path_bridge_mid = 'fisheringApp/static/fisheringApp/assets/bridge/2mid.png'
output_path_bridge_right = 'fisheringApp/static/fisheringApp/assets/bridge/2right.png'

bridgeM2left = [
    [building_bridge['empty'], building_bridge['end_top_left'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['end_top_left'], building_bridge['top_left'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['sustent']],
    [building_bridge['top_left'], building_bridge['top_mid'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['top_mid'], building_bridge['empty'], building_bridge['empty'], building_bridge['empty'], building_bridge['empty']],
]

bridgeM2mid = [
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['mid_mid'], building_bridge['no_sustent']],
]

bridgeM2right = [
    [building_bridge['top_mid'], building_bridge['empty'], building_bridge['empty'], building_bridge['empty'], building_bridge['empty']],
    [building_bridge['top_right'], building_bridge['top_mid'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['top_mid'], building_bridge['top_mid'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['sustent']],
    [building_bridge['top_mid'], building_bridge['top_mid'], building_bridge['mid_mid'], building_bridge['mid_mid'], building_bridge['no_sustent']],
    [building_bridge['end_top_right'], building_bridge['end_top_right'], building_bridge['end_top_right'], building_bridge['end_top_right'], building_bridge['empty']],
]


combine_tiles_to_image(bridgeM2left, tilesize, output_path_bridge_left)
combine_tiles_to_image(bridgeM2mid, tilesize, output_path_bridge_mid)
combine_tiles_to_image(bridgeM2right, tilesize, output_path_bridge_right)