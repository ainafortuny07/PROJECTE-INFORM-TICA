def null():
    """
    Returns the null image ('NULL', None).
    >>> null()
    ('NULL', None)
    """
    return ('NULL', None)


def is_null(i):
    """
    Checks whether the image i is the null image.
    >>> is_null(('NULL', None))
    True
    >>> is_null(('1', [[255]]))
    False
    """
    return i == ('NULL', None)


def white_rgb(w, h):
    """
    Returns a w x h RGB image with all pixels white.
    >>> white_rgb(2, 2)
    ('RGB', [[(255, 255, 255), (255, 255, 255)], [(255, 255, 255), (255, 255, 255)]])
    """
    matriu = [[(255, 255, 255) for _ in range(w)] for _ in range(h)]
    return ('RGB', matriu)


def white_grey(w, h):
    """
    Returns a w x h greyscale image with all pixels white.
    >>> white_grey(3, 3)
    ('L', [[255, 255, 255], [255, 255, 255], [255, 255, 255]])
    >>> white_grey(5, 2)
    ('L', [[255, 255, 255, 255, 255], [255, 255, 255, 255, 255]])
    """
    matriu = [[255 for _ in range(w)] for _ in range(h)]
    return ('L', matriu)


def white_bn(w, h):
    """
    Returns a w x h black and white image with all pixels white.
    >>> white_bn(3, 3)
    ('1', [[255, 255, 255], [255, 255, 255], [255, 255, 255]])
    >>> white_bn(2, 3)
    ('1', [[255, 255], [255, 255], [255, 255]])
    """
    matriu = [[255 for _ in range(w)] for _ in range(h)]
    return ('1', matriu)


def format(i):
    """
    Returns the format of image i.
    >>> format(('1', [[255, 255], [255, 255], [255, 255]]))
    '1'
    >>> format(('L', [[255, 255, 255], [255, 255, 255], [255, 255, 255]]))
    'L'
    """
    return i[0]


def matrix(i):
    """
    Returns the pixel matrix of image i.
    >>> matrix(('1', [[255, 255], [255, 255], [255, 255]]))
    [[255, 255], [255, 255], [255, 255]]
    >>> matrix(('L', [[255, 255, 255], [255, 255, 255], [255, 255, 255]]))
    [[255, 255, 255], [255, 255, 255], [255, 255, 255]]
    """
    return i[1]



def img(m, model='DISCOVER'):
    """
    Returns the image (T, m) built from the pixel matrix m.
    >>> img([[255, 255, 0], [255, 128, 255], [191, 255, 255]])
    ('L', [[255, 255, 0], [255, 128, 255], [191, 255, 255]])
    >>> img([[255, 255, 0], [255, 0, 255], [0, 255, 255]])
    ('1', [[255, 255, 0], [255, 0, 255], [0, 255, 255]])
    >>> img([[(255, 0, 0), (0, 0, 255)]])
    ('RGB', [[(255, 0, 0), (0, 0, 255)]])
    """
    if model == 'DISCOVER':
        primer_pixel = m[0][0]
        if isinstance(primer_pixel, tuple):
            return ('RGB', m)
        else:
            es_bn = True
            y = 0
            while y < len(m) and es_bn:
                x = 0
                while x < len(m[y]) and es_bn:
                    if m[y][x] != 0 and m[y][x] != 255:
                        es_bn = False
                    x += 1
                y += 1
            return ('1' if es_bn else 'L', m)

    elif model == 'RGB':
        y = 0
        while y < len(m):
            x = 0
            while x < len(m[y]):
                pixel = m[y][x]
                if not (isinstance(pixel, tuple) and len(pixel) == 3):
                    raise ValueError("Els píxels no són coherents amb el model RGB.")
                k = 0
                while k < 3:
                    c = pixel[k]
                    if not (isinstance(c, int) and 0 <= c <= 255):
                        raise ValueError("Els píxels no són coherents amb el model RGB.")
                    k += 1
                x += 1
            y += 1
        return ('RGB', m)

    elif model == '1':
        y = 0
        while y < len(m):
            x = 0
            while x < len(m[y]):
                pixel = m[y][x]
                if not (isinstance(pixel, int) and (pixel == 0 or pixel == 255)):
                    raise ValueError("Els píxels no són coherents amb el model '1' (blanc i negre).")
                x += 1
            y += 1
        return ('1', m)

    elif model == 'L':
        y = 0
        while y < len(m):
            x = 0
            while x < len(m[y]):
                pixel = m[y][x]
                if not (isinstance(pixel, int) and 0 <= pixel <= 255):
                    raise ValueError("Els píxels no són coherents amb el model 'L' (escala de grisos).")
                x += 1
            y += 1
        return ('L', m)

    else:
        raise ValueError(f"Model desconegut: {model}")



def get_w(i):
    """
    Returns the width of image i.
    >>> get_w(('1', [[255, 255], [255, 255], [255, 255]]))
    2
    >>> get_w(('L', [[255, 255, 255, 255, 255], [255, 255, 255, 255, 255]]))
    5
    """
    return len(matrix(i)[0])


def get_h(i):
    """
    Returns the height of image i.
    >>> get_h(('1', [[255, 255], [255, 255], [255, 255]]))
    3
    >>> get_h(('L', [[255, 255, 255], [255, 255, 255], [255, 255, 255]]))
    3
    """
    return len(matrix(i))


def subimg(i, ow, oh, w, h):
    """
    Returns the w x h subimage of i whose top-left corner is at
    column ow, row oh.
    >>> subimg(('L', [[0, 0, 255], [255, 255, 255], [255, 255, 255]]), 0, 0, 2, 1)
    ('L', [[0, 0]])
    >>> subimg(('1', [[255, 255], [255, 255], [255, 255]]), 0, 1, 2, 1)
    ('1', [[255, 255]])
    >>> subimg(('1', [[255, 255], [255, 255], [0, 255]]), 0, 1, 2, 2)
    ('1', [[255, 255], [0, 255]])
    """
    if ow < 0 or oh < 0 or ow + w > get_w(i) or oh + h > get_h(i):
        raise ValueError("La subimatge queda fora dels límits de la imatge original.")

    m = matrix(i)
    sub_m = [fila[ow:ow + w] for fila in m[oh:oh + h]]
    return (format(i), sub_m)
