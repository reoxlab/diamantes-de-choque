"""Comprueba los archivos generados al concluir el montaje."""
import json
from pathlib import Path
from PIL import Image
import pytest
probe=Path('resultados/ffprobe.json')
@pytest.mark.skipif(not probe.exists(),reason='Se verifica después de codificar')
def test_formato():
    """Sin argumentos ni retorno. Verifica duración de ambas pistas y geometría del vídeo."""
    v,a=json.loads(probe.read_text())['streams']
    assert (v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames'])==('h264',1080,1920,'30/1','1350')
    assert float(v['duration'])==float(a['duration'])==45
    assert a['codec_name']=='aac'
@pytest.mark.skipif(not probe.exists(),reason='Se verifica después de codificar')
def test_portada():
    """Sin argumentos ni retorno. Decodifica el PNG y comprueba sus dimensiones."""
    with Image.open('diamantes-de-choque-portada.png') as im:
        assert im.size==(1080,1920)
        im.verify()
