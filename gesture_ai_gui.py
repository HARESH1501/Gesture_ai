# gesture_ai_gui.py
import tkinter as tk,subprocess,sys,os
from tkinter import messagebox

PY=sys.executable
SCRIPT=os.path.join(os.getcwd(),"gesture_ai_master_advanced.py")
proc=None

def start_mode(mode):
    global proc
    if proc is not None:
        messagebox.showinfo("Already Running","A mode is already running. Stop it first.")
        return
    try:
        proc=subprocess.Popen([PY,SCRIPT,"--mode",str(mode)])
        status_label.config(text=f"Running mode {mode}")
    except Exception as e:
        messagebox.showerror("Error",str(e))

def stop_mode():
    global proc
    if proc:
        proc.terminate()
        proc=None
        status_label.config(text="Stopped")
    else:
        messagebox.showinfo("No Process","No running mode found.")

root=tk.Tk();root.title("Gesture AI Dashboard");root.geometry("360x220")
tk.Label(root,text="Gesture AI Dashboard",font=("Segoe UI",14)).pack(pady=8)
frame=tk.Frame(root);frame.pack(pady=4)
tk.Button(frame,text="1 Volume",width=10,command=lambda:start_mode(1)).grid(row=0,column=0,padx=4,pady=4)
tk.Button(frame,text="2 Mouse",width=10,command=lambda:start_mode(2)).grid(row=0,column=1,padx=4,pady=4)
tk.Button(frame,text="3 ML",width=10,command=lambda:start_mode(3)).grid(row=1,column=0,padx=4,pady=4)
tk.Button(frame,text="4 Game",width=10,command=lambda:start_mode(4)).grid(row=1,column=1,padx=4,pady=4)
tk.Button(frame,text="5 Custom",width=10,command=lambda:start_mode(5)).grid(row=2,column=0,padx=4,pady=4)
tk.Button(frame,text="Stop",width=10,command=stop_mode).grid(row=2,column=1,padx=4,pady=4)
status_label=tk.Label(root,text="Idle",fg="green");status_label.pack(pady=10)
tk.Button(root,text="Quit",command=lambda:(stop_mode(),root.destroy())).pack(pady=4)
root.mainloop()
