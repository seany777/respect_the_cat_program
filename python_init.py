import tkinter as tk
from PIL import Image, ImageTk
import keyboard
import mouse
import os
import subprocess
from pathlib import Path
import sys

if getattr(sys, 'frozen', False):
    base_dir = os.path.dirname(sys.executable)  # .exe 파일이 위치한 실제 폴더
else:
    base_dir = os.path.dirname(os.path.abspath(__file__)) 
bat_path = os.path.join(base_dir, "rerun.bat")

def show_window(event=None):
    if root.state() == "withdrawn":
        root.after(0, _bring_to_front)


def _bring_to_front():
    root.deiconify()
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    root.lift()
    keyboard.block_key("left windows")
    keyboard.block_key("right windows")
    root.focus_force()
    inp_quit.focus()


def quit_app():
    inp_by_usr = inp_quit.get()
    if inp_by_usr == "love_the_cat":
        try:
            subprocess.Popen(
            bat_path,
            cwd=base_dir,  # .bat 내부에서도 현재 폴더를 기준으로 동작하도록 설정
            creationflags=subprocess.CREATE_NO_WINDOW,
            shell=True
            )
            keyboard.unhook_all()
            mouse.unhook_all()
            #root.destroy()
        except Exception as e:
            print(e)
        finally:
            root.destroy()
        
    else:
        status_label.config(text="비밀코드가 틀렸습니다!", fg="black")
        inp_quit.delete(0, tk.END)

def force_quit():
    keyboard.unhook_all()
    mouse.unhook_all()
    root.after(0, root.destroy)

def on_closing():
    keyboard.unhook_all()
    mouse.unhook_all()
    root.destroy()

root = tk.Tk()
root.title("python auto updater")
root.configure(bg="red")  # 전체 배경색 (다크 그레이)

# 화면 정중앙에 배치할 메인 컨테이너
main_frame = tk.Frame(root, bg="red")
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# ==========================================
# [왼쪽 영역] 세로로 긴 고양이 사진
# ==========================================
left_frame = tk.Frame(main_frame, bg="#181818")
left_frame.pack(side="left", padx=40)

try:
    # 스케치 비율에 맞춰 세로로 긴 크기(가로 280, 세로 420)로 조절
    cat_path = Path(__file__).resolve().with_name("cat.jpg")
    cat_img = Image.open(cat_path).resize((280, 420))
    cat_photo = ImageTk.PhotoImage(cat_img)
    img_label = tk.Label(left_frame, image=cat_photo, bg="#181818", bd=0)
    img_label.pack()
except Exception:
    # 사진 파일이 없을 때 깨지지 않고 대신 표시할 네모 박스
    img_label = tk.Label(
        left_frame,
        text="고양이 사진\n(cat.jpg 필요)",
        font=("맑은 고딕", 14),
        fg="#888888",
        bg="#2A2A2A",
        width=24,
        height=18,
    )
    img_label.pack()

# ==========================================
# [오른쪽 영역] 제목 -> 비밀번호 칸(**) -> 버튼
# ==========================================
right_frame = tk.Frame(main_frame, bg="red")
right_frame.pack(side="left", padx=40)

# 1. 제목
title_label = tk.Label(
    right_frame,
    text="고양이를 사랑하세요",
    font=("맑은 고딕", 28, "bold"),
    fg="white",
    bg="#181818",
)
title_label.pack(pady=(0, 30))

# 2. 비밀번호 입력칸 (**)
inp_quit = tk.Entry(
    right_frame,
    font=("맑은 고딕", 20),
    justify="center",
    #show="*",
    bg="#2C2C2C",
    fg="white",
    insertbackground="white",
    relief="flat",
    width=16,
)
inp_quit.pack(pady=10, ipady=10)

# 엔터키로도 버튼과 동일하게 실행
root.bind("<Return>", lambda event: quit_app())

# 3. 버튼
btn_quit = tk.Button(
    right_frame,
    text="확인 / 종료",
    font=("맑은 고딕", 15, "bold"),
    bg="#3B82F6",
    fg="white",
    activebackground="#2563EB",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=35,
    pady=10,
    cursor="hand2",
    command=quit_app,
)
btn_quit.pack(pady=(25, 10))

# 오답 안내 문구 표시용
status_label = tk.Label(
    right_frame, text="", font=("맑은 고딕", 12), bg="red"
)
status_label.pack(pady=5)

title_label = tk.Label(
    right_frame,
    text="정답: love_the_cat    과연 끌 수 있을까?",
    font=("맑은 고딕", 12, "bold"),
    fg="white",
    bg="#181818",
)
title_label.pack(pady=(0, 30))

keyboard.add_hotkey("ctrl+q+w+e+r", force_quit)

# 시작할 때 백그라운드로 숨김
root.withdraw()

root.protocol("WM_DELETE_WINDOW", lambda: None)

# 키보드 및 마우스 감지
keyboard.hook(show_window)
mouse.hook(show_window)

root.mainloop()
