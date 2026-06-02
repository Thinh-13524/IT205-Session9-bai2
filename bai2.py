playlist =[]

while True:
    print("""1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình""")
    choice = input("Nhập lựa chọn của bạn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue
    match choice:
        case "1":
            print("""1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể""")
            sub_choice= input("Nhập lựa chọn: ")
            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            song_name =input("Nhập tên bài hát: ")
            if sub_choice=="1":
                playlist.append(song_name)
                print("Thêm bài hát thành công")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")
            elif sub_choice=="2":
                index= input("Nhập vị trí muốn chèn: ")
                if not index.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    continue
                index= int(index)
                if index <0 or index >len(playlist):
                    print("Vị trí không hợp lệ.")
                    continue
                playlist.insert(index, song_name)
                print("Thêm bài hát thành công")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "2":
            if len(playlist) ==0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("Danh sách phát:")
            for index, song in enumerate(playlist):
                print(f"{index +1}. {song}")
            print(f"Tổng số bài hát: {len(playlist)}")
        case "3":
            if len(playlist) ==0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("""1. Xóa theo tên bài hát
2. Xóa theo số thứ tự""")
            sub_choice = input("Nhập lựa chọn: ")
            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            if sub_choice=="1":
                song_name= input("Nhập tên bài hát cần xóa: ")
                if song_name in playlist:
                    playlist.remove(song_name)
                    print(f"Đã xóa bài hát {song_name} khỏi danh sách")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")
            elif sub_choice=="2":
                position =input("Nhập số thứ tự cần xóa: ")
                if not position.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    continue
                position =int(position)
                if position <1 or position >len(playlist):
                    print("Vị trí không hợp lệ.")
                    continue
                deleted_song= playlist.pop(position - 1)
                print(f"Đã xóa bài hát {deleted_song} khỏi danh sách")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "4":
            if len(playlist) ==0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("""1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên""")
            sub_choice =input("Nhập lựa chọn: ")
            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            if sub_choice=="1":
                playlist.sort()
                print("Danh sách sau khi sắp xếp:")
                for index, song in enumerate(playlist):
                    print(f"{index + 1}. {song}")
            elif sub_choice=="2":
                print("3 bài hát đầu tiên:")
                for song in playlist[:3]:
                    print(song)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")