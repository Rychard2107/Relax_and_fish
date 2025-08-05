from PIL import Image
import os


def create_matrix_of_photo(photo_path: str, tilesize: int) -> list:
    """
        Cria uma matriz de tiles a partir de uma imagem.
        Args:
            photo_path (str): Caminho da imagem a ser dividida em tiles.
        Returns:
            list: Matriz de tiles, onde cada elemento é uma imagem de tile.
    """
    image = Image.open(photo_path)
    imageX, imageY = image.size
    photoMatrix = []

    for i in range(0 , imageX, tilesize):
        line = []
        for j in range(0, imageY, tilesize):
            tile = image.crop((i, j, i + tilesize, j + tilesize))
            line.append(tile)
        photoMatrix.append(line)
    return photoMatrix


def combine_tiles_to_image(matrix: list, tilesize: int, output_path: str) -> None:
    """
        Combina uma matriz de tiles em uma única imagem.
        Args:
            matrix (list): Matriz de tiles, onde cada elemento é uma imagem de tile.
            tilesize (int): Tamanho do tile (assumido quadrado).
            output_path (str): Caminho para salvar a imagem combinada.
    """
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0

    combined_image = Image.new('RGBA', (cols * tilesize, rows * tilesize))
    print(combined_image.size)

    for i, row in enumerate(matrix):
        for j, tile in enumerate(row):
            combined_image.paste(tile, (i * tilesize, j * tilesize))

    combined_image.save(output_path)
    combined_image.show()


def repeat_tiles(tile: object,tilesize: int, imageX: int, imageY: int) -> object:
    """
        Repete um tile para preencher uma nova imagem de tamanho especificado.
        Args:
            tile (object): Tile a ser repetido.
            tilesize (int): Tamanho do tile (assumido quadrado).
            imageX (int): Largura da nova imagem em tiles.
            imageY (int): Altura da nova imagem em tiles.
        Returns:
            object: Nova imagem composta por tiles repetidos.
    """
    newimage = Image.new('RGBA', (tilesize*imageX, tilesize*imageY), (0, 0, 0, 0))
    for i in range(imageY):
        for j in range(imageX):
            newimage.paste(tile, (j * tilesize, i * tilesize))
    
    return newimage
# Store example:

""" 
assets = 'fisheringApp/static/fisheringApp/images/assetsPraia.png'
tilesize = 16
matrix = create_matrix_of_photo(assets, tilesize)

newmatrix = [row[21:31] for row in matrix[0:10]]
output_path = 'fisheringApp/static/fisheringApp/assets/store.png'
combine_tiles_to_image(newmatrix, tilesize, output_path)
 """

# Firepit example:
"""
firepitM = [row[10:12] for row in matrix[3:5]]
output_path = 'fisheringApp/static/fisheringApp/assets/firepit.png'
combine_tiles_to_image(firepitM, tilesize, output_path)
"""





        