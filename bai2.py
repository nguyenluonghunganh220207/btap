import math
a= float(input("nhap chieu rong: "))
b= float(input("nhap chieu dai: "))
if a<=0 or b<=0:
    print("chieu dai, chieu rong phai la so lon hon 0 ")
elif a>b:
    print("chieu rong phai nho hon chieu dai")
else:
    def dien_tich_hcn(a,b):
        dien_tich_hcn= a*b
        return dien_tich_hcn
    print('dien tich hinh chu nhat la ', dien_tich_hcn(a,b))
    def dien_tich_hinh_tron(a,b):
        ban_kinh_hinh_tron=a/2
        dien_tich_hinh_tron= 3.14 * (ban_kinh_hinh_tron**2)
        return dien_tich_hinh_tron
    print('dien tich hinh tron la ', dien_tich_hinh_tron(a,b))
    def dien_tich_trong_cay(a,b):
        dien_tich_trong_cay= dien_tich_hcn(a,b) - dien_tich_hinh_tron(a,b)
        return dien_tich_trong_cay
    print('dien tich trong cay la ', dien_tich_trong_cay(a,b))
    def ket_qua_lam_tron(a,b):
        ket_qua_lam_tron= round(dien_tich_trong_cay(a,b), 2)
        return ket_qua_lam_tron
    print('dien tich trong cay duoc lam tron den 2 chu so thap phan la: ', ket_qua_lam_tron(a,b))