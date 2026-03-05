import tkinter as tk
from tkinter import ttk
import pandas as pd
from PIL import Image, ImageTk

# doc file du lieu
df = pd.read_csv("data.csv", sep = "," , header = 0 , index_col = None)

root = tk.Tk()
root.title("QLTK HTTH Manager - Lút Kì")
root.geometry("900x500")
img = Image.open("logo.png")
img = img.resize((200,200))

logo = ImageTk.PhotoImage(img)

# ===== LEFT FRAME (TABLE) =====

left_frame = tk.Frame(root)
left_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

columns = ("STT","ID", "Tài khoản", "Server", "Kích thước", "Trạng thái")

tree = ttk.Treeview(left_frame, columns=columns, show="headings")

# hien thi
So = 0
for acc in df.itertuples():
    So += 1
    tree.insert("", "end", values=(
        So,
        "#" + str(acc.id),
        acc.tk,
        acc.server,
        f'{acc.width}x{acc.height}',
        "Idle"
    ))


for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack(fill="both", expand=True)

# ===== RIGHT FRAME =====
right_frame = tk.LabelFrame(root, text="Thông tin tài khoản", width=250)
right_frame.pack(side="right", fill="y", padx=5, pady=5)

# Account
tk.Label(right_frame, text="Tài khoản").pack(anchor="w")
acc_entry = tk.Entry(right_frame)
acc_entry.pack(fill="x")

# Password
tk.Label(right_frame, text="Mật khẩu").pack(anchor="w")
pass_entry = tk.Entry(right_frame, show="*")
pass_entry.pack(fill="x")

# Server
tk.Label(right_frame, text="Máy chủ").pack(anchor="w")
server_combo = ttk.Combobox(right_frame, values=["S1 Merry","S2 Sunny","S3 Red Force","S4 orojackson"])
server_combo.pack(fill="x")

# Size
tk.Label(right_frame, text="Chiều dài").pack(anchor="w")
width_entry = tk.Entry(right_frame)
width_entry.insert(0,"300")
width_entry.pack(fill="x")

tk.Label(right_frame, text="Chiều cao").pack(anchor="w")
height_entry = tk.Entry(right_frame)
height_entry.insert(0,"350")
height_entry.pack(fill="x")

# thao tac với file 
def them_acc_file(file, id, ACC, PASS, SEVER, width, height):
    New_Acc ={
        "id" : id,
        "tk": ACC,
        "mk": PASS,
        "server": SEVER,
        "width": width,
        "height":height
    }
    df.loc[len(df)] = New_Acc
    return df


# Thao Tac
def ADD_TK():
    if acc_entry == "" or pass_entry == "" or server_combo =="" :
        return
    TaiKoan = acc_entry.get()
    MatKhau = pass_entry.get()
    SV = server_combo.get()
    width = int(width_entry.get())
    height = int(height_entry.get())

    id = df.id.max() + 1
       
    KichThuoc = str(width) + "x" + str(height)
    stt = len(tree.get_children()) + 1
    tree.insert("", "end", values=(stt, id, TaiKoan, SV, KichThuoc, "Idle"))
    them_acc_file(df, id, TaiKoan, MatKhau, SV, width, height)
    df.to_csv("data.csv", index=False)
    acc_entry.delete(0, tk.END)
    pass_entry.delete(0, tk.END)

# Buttons
btn_frame = tk.Frame(right_frame)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Thêm", width=8, command = ADD_TK).grid(row=0,column=0,padx=2)
tk.Button(btn_frame, text="Sửa", width=8).grid(row=0,column=1,padx=2)
tk.Button(btn_frame, text="Xóa", width=8).grid(row=0,column=2,padx=2)

tk.Button(btn_frame, text="Mở tất cả", width=8).grid(row=2,column=0,padx=2)
tk.Button(btn_frame, text="Đăng nhập", width=8).grid(row=2,column=1,padx=2)
tk.Button(btn_frame, text="Đóng", width=8).grid(row=2,column=2,padx=2)

# logo

img_label = tk.Label(right_frame, image=logo)
img_label.pack()

root.mainloop()