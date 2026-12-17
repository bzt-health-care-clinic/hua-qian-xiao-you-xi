"""Extract exact originals and make small shop previews. Requires Pillow."""
from pathlib import Path
import base64, re, io
from PIL import Image
assets = Path(__file__).parent / 'assets'
for folder in ('full','thumb'):
    (assets / folder).mkdir(exist_ok=True)
for script in sorted(assets.glob('img-data-*.js'),key=lambda f:int(f.stem.split('-')[-1])):
    for key, mime, data in re.findall(r'"(i\d+)":"data:image/(jpeg|webp);base64,([^"]+)"',script.read_text()):
        raw = base64.b64decode(data)
        (assets/'full'/f'{key}.{mime}').write_bytes(raw)
        with Image.open(io.BytesIO(raw)) as img:
            img.thumbnail((320,320), Image.Resampling.LANCZOS)
            img.save(assets/'thumb'/f'{key}.webp',quality=78)
