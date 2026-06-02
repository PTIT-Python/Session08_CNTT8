username = input("Nhập vào tên tài khoản: ")
video_title = input("Nhập vào tiêu đề video: ")
video_description = input("Nhập vào mô tả video: ")
hashtags = input("Nhập vào hashtags, cách nhau bởi dáu \",\": ")

# - Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối
print(f"Tên tài khoản: {username.strip()}")

# - Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối
# - Viết hoa chữ cái đầu mỗi từ
video_title_formatted = video_title.strip()
print(f"Tiêu đề viết hoa: {video_title_formatted.title()}")

# - Mô tả sau khi loại bỏ khoảng trắng đầu và cuối
video_description_formatted = video_description.strip()
print(f"Mô tả: {video_description_formatted.strip()}")

# - Số lượng từ trong mô tả video
print(f"Số lượng từ trong mô tả video: {len(video_description_formatted)}")

# - Danh sách hashtag sau khi chuẩn hóa khoảng trắng
print(f"Danh sách hashtags sau khi loại bỏ khoảng trắng: {hashtags.strip()}")

# - Số lượng hashtag
print(f"Só lượng hashtag: {len(hashtags.split(","))}")

# - Mô tả video được chuyển toàn bộ sang chữ thường
print(f"Mô tả video chuyển chữ thường: {video_description_formatted.lower()}")

# - Mô tả video được chuyển toàn bộ sang chữ hoa
print(f"Mô tả video chuyển chữ hoa: {video_description_formatted.upper()}")
