"""
第一个跑通的凝胶图处理脚本
功能：读取一张凝胶图 → 窗口显示 → 保存缩略图
依赖：numpy, matplotlib, opencv-python（你的 gel 环境已装）
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


def load_and_show_gel(image_path: str, thumb_save_path: str = None):
    """
    读取凝胶图、显示、存缩略图
    
    Parameters
    ----------
    image_path : str
        凝胶图路径（支持 .tif/.png/.jpg/.bmp）
    thumb_save_path : str, optional
        缩略图保存路径，默认在原图同目录下生成 xxx_thumb.png
    """
    # 1. 读取图片（OpenCV 默认读成 BGR，转成 RGB 给 matplotlib 用）
    img_bgr = cv2.imread(str(image_path))
    if img_bgr is None:
        raise FileNotFoundError(f"无法读取图片，请检查路径是否正确：{image_path}")
    
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    print(f"✅ 图片读取成功，尺寸：{img_rgb.shape[1]}x{img_rgb.shape[0]}")

    # 2. 窗口显示
    plt.figure(figsize=(10, 6))
    plt.imshow(img_rgb, cmap="gray")
    plt.title("Gel Image Preview")
    plt.axis("off")
    plt.tight_layout()
    plt.show()
    print("✅ 图片已在窗口中显示")

        # 3. 生成并保存缩略图（长边缩放到 512px，保持比例）
    if thumb_save_path is None:
        p = Path(image_path)
        thumb_save_path = str(p.parent / f"{p.stem}_thumb.png")
    
    # 确保目标目录存在
    Path(thumb_save_path).parent.mkdir(parents=True, exist_ok=True)
    
    max_side = 512
    h, w = img_rgb.shape[:2]
    scale = min(max_side / max(h, w), 1.0)
    new_w, new_h = int(w * scale), int(h * scale)
    thumb = cv2.resize(img_rgb, (new_w, new_h), interpolation=cv2.INTER_AREA)
    
    thumb_bgr = cv2.cvtColor(thumb, cv2.COLOR_RGB2BGR)
    success = cv2.imwrite(str(thumb_save_path), thumb_bgr)
    if success:
        print(f"✅ 缩略图已保存至：{thumb_save_path}")
    else:
        print(f"❌ 缩略图保存失败！路径：{thumb_save_path}")
        print(f"   请检查：1)路径是否含中文 2)目录是否存在 3)是否有写入权限")
    
    # OpenCV 保存需要 BGR
    thumb_bgr = cv2.cvtColor(thumb, cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(thumb_save_path), thumb_bgr)
    print(f"✅ 缩略图已保存至：{thumb_save_path}")


if __name__ == "__main__":
    # 👇 把这行改成你自己凝胶图的实际路径
    GEL_IMAGE_PATH = r"D:\gel-genotyping\test_gel.tif"
    
    load_and_show_gel(GEL_IMAGE_PATH)