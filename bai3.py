c= input('nhap vao mot ki tu (chu cai): ').strip()
if not c or len(c)>1:
    print('hay nhap dung 1 ki tu chu cai')
if c.isupper():
    ket_qua= c.lower()
    print(f"ki tu '{c}' la chu hoa. Chu thuong tuong ung la: {ket_qua}")
elif c.islower():
    ket_qua= c.upper()
    print(f"ki tu '{c}' la chu thuong. Chu hoa tuong ung la: {ket_qua} ")
else:
    print(f"ki tu '{c}' khong phai la chu cai")