import os, pathlib

basepath = pathlib.Path(os.getcwd())
img_path = pathlib.Path.joinpath(basepath, 'images')
dim_path = pathlib.Path.joinpath(img_path, 'dim')
base64_path = pathlib.Path.joinpath(basepath, 'base64')
md_path = pathlib.Path.joinpath(basepath, '《穿越时空的少女》观感（时空？剧情？）.md')
md_preview_path = pathlib.Path.joinpath(basepath, "md_preview.md")
base64_suffix = ".txt"