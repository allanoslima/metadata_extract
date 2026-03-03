from PIL import Image, ExifTags

img = Image.open("   imagem.formato   ")
exif_data = img.getexif()  

if exif_data is None or len(exif_data) == 0:
    print("Nenhum dado EXIF encontrado na imagem.")
else:
    for tag_id, value in exif_data.items():
        tag_name = ExifTags.TAGS.get(tag_id, tag_id)  # converte ID numérico para nome legível
        print(f"{tag_name}: {value}")
