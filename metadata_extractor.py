from PIL import Image
from PIL.ExifTags import TAGS


def extract_metadata(image_path):
    try:
        image = Image.open(image_path)

        print("\n==============================")
        print("     IMAGE METADATA")
        print("==============================")

        print("File Name:", image.filename)
        print("Image Format:", image.format)
        print("Image Size:", image.size)
        print("Image Mode:", image.mode)

        exif_data = image.getexif()

        if not exif_data:
            print("\nNo EXIF metadata found.")
            return

        print("\nEXIF Metadata:")

        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)
            print(f"{tag_name}: {value}")

    except FileNotFoundError:
        print("\n[!] Image file not found.")

    except Exception as error:
        print("\n[!] Error:", error)


print("================================")
print("       Metadata Extractor")
print("================================")

image_path = input("\nEnter image path: ").strip()

extract_metadata(image_path)