from models import SinhVien, Node

class BTree:
    def __init__(self):
        self.root = Node(True)

    def search(self, k, x=None):
        if x is None: x = self.root
        i = 0
        while i < len(x.keys) and k > x.keys[i]:
            i += 1
        if i < len(x.keys) and k == x.keys[i]:
            return x.records[i]
        if x.leaf:
            return None
        return self.search(k, x.children[i])

    def split_child(self, x, i):
        y = x.children[i]
        z = Node(y.leaf)
        
        mid_key = y.keys[1]
        mid_record = y.records[1]

        z.keys = [y.keys[2]]
        z.records = [y.records[2]]
        if not y.leaf:
            z.children = y.children[2:4]

        y.keys = [y.keys[0]]
        y.records = [y.records[0]]
        if not y.leaf:
            y.children = y.children[0:2]

        x.keys.insert(i, mid_key)
        x.records.insert(i, mid_record)
        x.children.insert(i + 1, z)

    def insert(self, masv, sv_obj):
        root = self.root
        if len(root.keys) == 2:
            new_root = Node(False)
            self.root = new_root
            new_root.children.insert(0, root)
            self.split_child(new_root, 0)
            self._insert_non_full(new_root, masv, sv_obj)
        else:
            self._insert_non_full(root, masv, sv_obj)

    def _insert_non_full(self, x, k, sv_obj):
        i = len(x.keys) - 1
        if x.leaf:
            x.keys.append(None)
            x.records.append(None)
            while i >= 0 and k < x.keys[i]:
                x.keys[i+1] = x.keys[i]
                x.records[i+1] = x.records[i]
                i -= 1
            x.keys[i+1] = k
            x.records[i+1] = sv_obj
        else:
            while i >= 0 and k < x.keys[i]:
                i -= 1
            i += 1
            if len(x.children[i].keys) == 2:
                self.split_child(x, i)
                if k > x.keys[i]:
                    i += 1
            self._insert_non_full(x.children[i], k, sv_obj)

    def delete(self, k, x=None):
        if x is None: x = self.root
        i = 0
        while i < len(x.keys) and k > x.keys[i]:
            i += 1

        if i < len(x.keys) and x.keys[i] == k:
            if x.leaf:
                x.keys.pop(i)
                x.records.pop(i)
            else:
                pred_node = x.children[i]
                while not pred_node.leaf:
                    pred_node = pred_node.children[-1]
                x.keys[i] = pred_node.keys[-1]
                x.records[i] = pred_node.records[-1]
                self.delete(x.keys[i], x.children[i])
        elif not x.leaf:
            self.delete(k, x.children[i])
    def display_status(self, x, level=0):
        print("  " * level + f"Level {level} (Index): {x.keys}")
        if not x.leaf:
            for child in x.children:
                self.display_status(child, level + 1)

def menu():
    tree = BTree()
    all_data = [] 

    while True:
        print("1. Them | 2. Tim | 3. Xoa | 4. Xem Index & Bang Goc | 5. Thoat")
        chon = input("Chon: ")

        if chon == '1':
            ms = int(input("Ma SV: "))
            ten = input("Ho ten: ")
            gt = input("Gioi tinh: ")
            sv = SinhVien(ms, ten, gt)
            tree.insert(ms, sv)
            all_data.append(sv)
            print("Da cap nhat Index va Bang Goc.")

        elif chon == '2':
            ms = int(input("Ma SV can tim: "))
            kq = tree.search(ms)
            if kq: print(f"KQ tu Bang Goc: {kq.hoten} | {kq.gioitinh}")
            else: print("Khong tim thay!")

        elif chon == '3':
            ms = int(input("Ma SV can xoa: "))
            tree.delete(ms)
            # Xóa khỏi bảng gốc hiển thị
            all_data = [s for s in all_data if s.masv != ms]
            print("Da xoa khoi Index va Bang Goc.")

        elif chon == '4':
            print("\nTRANG THAI INDEX (B-TREE)")
            tree.display_status(tree.root)
            print("\nTRANG THAI BANG GOC (DATA)")
            for s in all_data:
                print(f"[{s.masv}] - {s.hoten} - {s.gioitinh}")

        elif chon == '5': break

if __name__ == "__main__":
    menu()