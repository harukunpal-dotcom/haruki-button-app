
import tkinter as tk
from tkinter import messagebox

# ウィンドウ作成
root = tk.Tk()
root.title("Haruki Button App")
root.geometry("400x350")
root.configure(bg="#fff8e9")
root.resizable(False, False)

count = 0

# タイトル
title = tk.Label(
    root,
    text="Haruki Button App",
    font=("Arial", 20, "bold"),
    bg="#fff8e9",
    fg="#ff9900"
)
title.pack(pady=20)

# メッセージ
label = tk.Label(
    root,
    text="こんにちは！",
    font=("Arial", 16),
    bg="#fff8e9"
)
label.pack(pady=15)


# クリックボタン
def click_button():
    global count
    count += 1
    label.config(text=f"{count} 回クリックしました！")


# リセットボタン
def reset_button():
    global count
    count = 0
    label.config(text="リセットしました！")


# メッセージボタン
def message_button():
    messagebox.showinfo(
        "Haruki",
        "Haruki Button Appへようこそ！"
    )


# ボタン作成
button1 = tk.Button(
    root,
    text="クリック！",
    font=("Arial", 14),
    bg="#ffad33",
    fg="white",
    command=click_button
)
button1.pack(pady=8)

button2 = tk.Button(
    root,
    text="リセット",
    font=("Arial", 14),
    bg="#ffd080",
    command=reset_button
)
button2.pack(pady=8)

button3 = tk.Button(
    root,
    text="メッセージ",
    font=("Arial", 14),
    command=message_button
)
button3.pack(pady=8)

# アプリ起動
root.mainloop()
