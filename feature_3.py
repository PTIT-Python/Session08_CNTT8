hashtag = "#vua_hoc_vuachoi!"

# if not hashtag.strip():
#     print("Hashtag không được rỗng")

# # Hashtag phải bắt đầu bằng ký tự #
# if not hashtag.startswith("#"):
#     print("Hashtag phải bắt đầu bắng \"#\"")
    
# # Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #
# if len(hashtag) < 2:
#     print("Hashtag phải có nhiều hơn 2 ký tự")
    
# Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #
if not hashtag[1:].replace("_", "").isalnum():
    print("Hashtag không hợp lệ")

else:
    print("Hashtag hợp lệ")

# is_valid_hashtag = True

# for char in hashtag[1:]:
#     if not (char.isalnum() or char == "_"):
#         print("Hashtag chứa ký tự không hợp lệ")
#         is_valid_hashtag = False
#         break

# if is_valid_hashtag:
#     print("Hashtag hợp lệ")    
