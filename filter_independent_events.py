from PIL import Image
from PIL.ExifTags import TAGS
import os

def get_image_timestamp(image_path):
    """
    提取图片的拍摄时间（DateTimeOriginal）。
    :param image_path: 图片文件路径
    :return: 拍摄时间字符串，格式 "YYYY:MM:DD HH:MM:SS" 或 None
    """
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        if not exif_data:
            return None
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == 'DateTimeOriginal':
                return value
        return None
    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return None

# 示例：遍历文件夹中的图片
folder_path = "your_image_folder"  # 替换为你的图片文件夹路径
for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        file_path = os.path.join(folder_path, filename)
        timestamp = get_image_timestamp(file_path)
        print(f"{filename}: {timestamp}")