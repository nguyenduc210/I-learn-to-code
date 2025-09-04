import datetime

def hoi_yes_no(a):
    y = ["yes", "Yes", "y", "Y"]
    n = ["no", "No", "n", "N"]
    while True:
        hoi_tuoiyesno = input(a)
        if hoi_tuoiyesno in y:
            return True
        elif hoi_tuoiyesno in n:
            return False
        else:
            continue

def tinh_tuoi(nam_sinh, nam_hien_tai):
    return nam_hien_tai - nam_sinh

def doimet_sang_feet(met):
    MET_SANG_FEET = 3.281
    feet = met * MET_SANG_FEET
    feet = round(feet, 1)
    return feet

def printinfo(feet,la_nam):
    if la_nam:
        if feet > 6.5:
            print("Bạn", end=" ")
            for i in range(10):
                print("rất", end=" ")
            print("cao (nam)")
        elif feet > 6.0:
            print("Bạn cao (nam)")
        else:
            print("Bạn thấp (nam)")
    else:
        if feet > 5.7:
            print("Bạn cao (nữ)")
        elif feet < 5.0:
            print("Bạn", end=" ")
            i = 0
            while i < 10:
                print("rất ", end="")
                i += 1
            print("thấp (nữ)")
        else:
            print("Bạn thấp (nữ)")

def print_thongtin(ten, ho, tuoi, nam_hien_tai, la_nguoi_viet, chieu_cao_feet, la_nam):
    print("\n---")
    print("Hiện tại là năm " + str(nam_hien_tai))
    print("Tên bạn là " + ten + " " + ho)
    print(f"{ten} {tuoi} tuổi vào năm {nam_hien_tai}")
    print("Bạn cao " + str(chieu_cao_feet) + " feet")

    if la_nguoi_viet:
        print("Bạn là người Việt Nam")
    else:
        print("Bạn không phải người Việt Nam")
    printinfo(chieu_cao_feet, la_nam)

def ask_thongtin():
    now = datetime.datetime.now()

    # hỏi thông tin người dùng
    ten = input("Tên của bạn: ")
    ho = input("Họ của bạn: ")
    nam_hien_tai = now.year
    nam_sinh = int(input("Bạn sinh năm nào: "))
    chieu_cao_met = float(input("Chiều cao của bạn (mét): "))
    la_nam = hoi_yes_no("Bạn là nam (Yes/No): ")
    la_nguoi_viet = hoi_yes_no("Bạn là người Việt Nam (Yes/n): ")

    tuoi = tinh_tuoi(nam_sinh, nam_hien_tai)
    chieu_cao_feet = doimet_sang_feet(chieu_cao_met)

    return ten, ho, tuoi, nam_hien_tai, la_nguoi_viet, chieu_cao_feet, la_nam

def main():
    
    ten, ho, tuoi, nam_hien_tai, la_nguoi_viet, chieu_cao_feet, la_nam = ask_thongtin()
    print_thongtin(ten, ho, tuoi, nam_hien_tai, la_nguoi_viet, chieu_cao_feet, la_nam)


main()