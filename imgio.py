"""
Mòdul imgio: entrada/sortida d'imatges (versió 14, Python 3 + Pillow).

Converteix entre fitxers d'imatge (JPEG, PNG, ...) i la representació
(T, M) del mòdul img. Requereix la llibreria Pillow:

    $ sudo apt install python3-pil
"""

from PIL import Image

import img


def _matrix_from_image(image):
    """
    Retorna la matriu de píxels (llista de files) d'una imatge Pillow.
    """
    pix = image.load()
    w, h = image.size
    return [[pix[x, y] for x in range(w)] for y in range(h)]


def _image_from_matrix(i):
    """
    Construeix una imatge Pillow a partir d'una imatge (T, M).
    """
    image = Image.new(img.format(i), (img.get_w(i), img.get_h(i)))
    image.putdata([pixel for fila in img.matrix(i) for pixel in fila])
    return image


def read_rgb(nomf):
    """
    Donat un nom de fitxer corresponent a una imatge, la llegeix i
    retorna la imatge RGB corresponent. Si el fitxer és en un altre
    mode (escala de grisos, paleta, RGBA...), es converteix a RGB.
    """
    with Image.open(nomf) as image:
        return img.img(_matrix_from_image(image.convert('RGB')), 'RGB')


def read_bn(nomf):
    """
    Donat un nom de fitxer corresponent a una imatge en blanc i negre,
    retorna la imatge corresponent. Cada píxel valdrà 0 o 255.

    Es desactiva el tramat (dithering) que Pillow aplica per defecte en
    convertir a mode '1', perquè no afegeixi soroll als patrons.
    """
    with Image.open(nomf) as image:
        bn = image.convert('L').convert('1', dither=Image.Dither.NONE)
        return img.img(_matrix_from_image(bn), '1')


def show(i):
    """
    Donada una imatge, la mostra amb el visualitzador d'imatges del
    sistema. Serveix principalment per depurar el projecte.
    """
    _image_from_matrix(i).show()


def save(i, nomf):
    """
    Donada una imatge i un nom de fitxer, desa la imatge al fitxer. El
    format (png, jpeg, ...) es dedueix de l'extensió de nomf.
    Per a imatges en blanc i negre es recomana el format PNG, que no
    perd informació.
    """
    _image_from_matrix(i).save(nomf)
