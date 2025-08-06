from PIL import Image
from random import randint, choice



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

    combined_image = Image.new('RGBA', (rows * tilesize, cols * tilesize))
    print(combined_image.size)

    for i, row in enumerate(matrix):
        for j, tile in enumerate(row):
            combined_image.paste(tile, (i * tilesize, j * tilesize))

    combined_image.save(output_path)


def repeat_tiles(tile: object,tilesize: int, imageX: int, imageY: int, random:list = None, quantity: int = 15) -> object:
    """
        Repete um tile para preencher uma nova imagem de tamanho especificado.
        Args:
            tile (object): Tile a ser repetido.
            tilesize (int): Tamanho do tile (assumido quadrado).
            imageX (int): Largura da nova imagem em tiles.
            imageY (int): Altura da nova imagem em tiles.
            random (list, optional): Lista de tiles para adicionar variação aleatória. Default to None.
            quantity(int, optional): Quantidade de tiles aleatórios a serem adicionados. Default to 15.
        Returns:
            object: Nova imagem composta por tiles repetidos.
    """
    newimage = Image.new('RGBA', (tilesize*imageX, tilesize*imageY), (0, 0, 0, 0))
    for i in range(imageX):
        for j in range(imageY):
            newimage.paste(tile, (i*tilesize, j*tilesize))
    if random:
        for _ in range(quantity):
            x = randint(0, imageX-1)
            y = randint(0, imageY-1)
            tile_to_paste = choice(random)
            newimage.paste(tile_to_paste, (x * tilesize, y * tilesize), mask=tile_to_paste)

    return newimage

def transition_generator(matrix: list, tilesize: int, output_path: str) -> None:
    """
        Gera uma transição de tiles a partir de uma matriz de tiles.
        Args:
            matrix (list): Matriz(2X4) de tiles, onde cada elemento é uma imagem de tile.
            tilesize (int): Tamanho do tile (assumido quadrado).
            output_path (str): Caminho para salvar a imagem de transição.
    """
    transition = Image.new('RGBA', (tilesize*2, tilesize*4), (0, 0, 0, 0))
    for i in range(2):
        for j in range(4):
            transition.paste(matrix[i][j], (i*tilesize, j*tilesize))
    transition.save(output_path)
