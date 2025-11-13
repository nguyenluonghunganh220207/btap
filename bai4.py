c=input('nhap vao mot ki tu: ')
if len(c)>1:
    ki_tu=c[0]
    if ki_tu.isalpha():
        print(f"'{c}' la mot chuoi, ki tu dau tien '{ki_tu}' la mot ki tu alphabet")
    else:
        print(f"'{c}' la mot chuoi, ki tu dau tien '{ki_tu}' khong phai la mot ki tu alphabet")
elif len(c)==1:
    ki_tu=c
    if ki_tu.isalpha():
        print(f"'{ki_tu}' la mot ki tu alphabet")
    else:
        print(f"'{c}' khong phai la mot ki tu alphabet")
else:
    print('ban chua nhap ki tu nao')