import shutil
from pathlib import Path

def distribute_images(folder_values: list[str], category_images: list[str], base_path: str):
    """
    创建指定值的文件夹并均匀分配图片

    Args:
        folder_values (list): 文件夹名称的值列表，如 [0, 1] 或 [0, 1, 2]
        category_images (list): 所有图片路径的一维列表
        base_path (str): 基础文件夹路径

    Returns:
        set: 创建的文件夹绝对路径集合
    """
    # 确保基础路径存在
    base_dir = Path(base_path)
    base_dir.mkdir(parents=True, exist_ok=True)

    # 创建目标文件夹
    created_folders_all = set()
    for value in folder_values:
        folder_name = str(value)  # 将值转换为字符串作为文件夹名称
        target_dir = base_dir / folder_name
        target_dir.mkdir(exist_ok=True)
        created_folders_all.add(str(target_dir.resolve()))

    # 计算每个文件夹应该接收的图片数量
    total_images = len(category_images)
    num_folders = len(folder_values)
    images_per_folder = total_images // num_folders
    remainder = total_images % num_folders  # 不能平均分配时的余数

    # 将图片分配给各个文件夹
    current_index = 0
    for i, folder_value in enumerate(folder_values):
        # 计算当前文件夹应接收的图片数量
        folder_count = images_per_folder
        if i < remainder:  # 前几个文件夹多分配一张
            folder_count += 1

        # 获取当前文件夹的目标图片
        start_idx = current_index
        end_idx = current_index + folder_count
        target_images = category_images[start_idx:end_idx]
        current_index = end_idx

        # 获取目标文件夹路径
        target_dir = base_dir / str(folder_value)

        # 复制图片到目标文件夹
        for img_path in target_images:
            src = Path(img_path)
            if not src.exists():
                print(f"警告：文件不存在 {img_path}")
                continue

            # 创建目标路径
            dest = target_dir / src.name
            try:
                shutil.copy2(str(src), str(dest))
            except Exception as e:
                print(f"复制失败: {src} -> {dest}. 原因: {str(e)}")

    return created_folders_all