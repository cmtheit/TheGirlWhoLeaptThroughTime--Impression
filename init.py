from constants import *
import base64, functools
from PIL import Image

file_list = [pathlib.Path.joinpath(img_path, f) for f in os.listdir(str(img_path)) if f.endswith(".png")]

def shrink(dist_path, img_path):
    dim_img = pathlib.Path.joinpath(dist_path, img_path.name)
    img = Image.open(img_path)
    img.resize((img.width // 3, img.height // 3)).save(dim_img)
    img.close()
    return dim_img

dim_file_list = list(map(functools.partial(shrink, dim_path), file_list))
list(map(lambda file: open(pathlib.Path.joinpath(base64_path, file.with_suffix(base64_suffix).name), "wb").write(b'![graphic](data:image/png;base64,' + base64.b64encode(open(file, 'rb').read()) + b')'), dim_file_list))
