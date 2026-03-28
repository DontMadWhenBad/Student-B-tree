class SinhVien:
    def __init__(self, masv, hoten, gioitinh):
        self.masv = masv
        self.hoten = hoten
        self.gioitinh = gioitinh

class Node:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = [] 
        self.records = [] 
        self.children = []  
