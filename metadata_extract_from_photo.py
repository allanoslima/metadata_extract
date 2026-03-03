from PIL import Image, ExifTags
import os

def gps_to_decimal(coords, ref):
    graus = float(coords[0])
    minutos = float(coords[1])
    segundos = float(coords[2])
    decimal = graus + (minutos / 60) + (segundos / 3600)
    if ref in ["S", "W"]:
        decimal *= -1
    return decimal

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img = Image.open(os.path.join(BASE_DIR, "fdp.jpg"))

exif_data = img.getexif()

if exif_data is None or len(exif_data) == 0:
    print("Nenhum dado EXIF encontrado na imagem.")
else:
    print("Metadados EXIF:")
    for tag_id, value in exif_data.items():
        tag_name = ExifTags.TAGS.get(tag_id, tag_id)
        print(f"{tag_name}: {value}")

    print("\nDados do GPS: ")
    gps_ifd = exif_data.get_ifd(34853)

    if not gps_ifd:
        print("Nenhum dado GPS encontrado.")
    else:
        for tag_id, value in gps_ifd.items():
            tag_name = ExifTags.GPSTAGS.get(tag_id, tag_id)
            print(f"{tag_name}: {value}")

        print("\nCoordenadas decimais: ")
        try:
            lat = gps_to_decimal(gps_ifd[2], gps_ifd[1])
            lon = gps_to_decimal(gps_ifd[4], gps_ifd[3])
            print(f"Latitude:  {lat}")
            print(f"Longitude: {lon}")
            print(f"Google Maps: https://maps.google.com/?q={lat},{lon}")
        except KeyError:
            print("Coordenadas GPS incompletas na imagem.")
