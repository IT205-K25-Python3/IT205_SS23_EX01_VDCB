import os

def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        return f"[INFO] Khởi tạo hệ thống lưu trữ '{dir_name}'... Thành công."
    return f"[INFO] Thư mục '{dir_name}' đã tồn tại."