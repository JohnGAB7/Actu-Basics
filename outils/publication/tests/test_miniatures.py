import io

from PIL import Image

from outils.publication.miniatures import ressemblance


def _jpg(couleur):
    b = io.BytesIO()
    Image.new("RGB", (1280, 720), couleur).save(b, "JPEG")
    return b.getvalue()


def test_ressemblance():
    assert ressemblance(_jpg((10, 10, 10)), _jpg((10, 10, 10))) < 2
    assert ressemblance(_jpg((0, 0, 0)), _jpg((255, 255, 255))) > 200
