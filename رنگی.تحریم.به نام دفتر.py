import tkinter as tk
from tkinter import messagebox
import subprocess
import ctypes

# توابع سیستمی
def is_admin():
    try: return ctypes.windll.shell32.IsUserAnAdmin()
    except: return False

def run_cmd(command):
    try:
        subprocess.run(command, shell=True, check=True, capture_output=True)
        return True
    except: return False

# --- توابع عملیاتی مهندس کلانتری ---

def reset_to_factory():
    """بازگشت به حالت اتوماتیک (DHCP) و پاکسازی کامل"""
    interfaces = ["Wi-Fi", "Ethernet"]
    success = False
    for interface in interfaces:
        # تنظیم آی‌پی روی اتوماتیک
        run_cmd(f'netsh interface ip set address name="{interface}" source=dhcp')
        # تنظیم DNS روی اتوماتیک (حالت کارخانه)
        if run_cmd(f'netsh interface ip set dns name="{interface}" source=dhcp'):
            success = True

    # نوسازی نهایی
    run_cmd("ipconfig /flushdns")
    run_cmd("netsh winsock reset")

    if success:
        messagebox.showinfo("Factory Reset", "تمام تنظیمات شبکه به حالت پیش‌فرض (اتوماتیک) برگشت! 🔄")
    else:
        messagebox.showwarning("Error", "نام کارت شبکه یافت نشد یا دسترسی ادمین ندارید.")

def repair():
    run_cmd("ipconfig /release")
    run_cmd("ipconfig /renew")
    run_cmd("ipconfig /flushdns")
    messagebox.showinfo("Success", "اتصال اینترنت نوسازی شد 🚀")

def set_dns(dns1, dns2):
    interfaces = ["Wi-Fi", "Ethernet"]
    for interface in interfaces:
        run_cmd(f'netsh interface ip set dns name="{interface}" static {dns1}')
        run_cmd(f'netsh interface ip add dns name="{interface}" {dns2} index=2')
    messagebox.showinfo("DNS", "دی‌ان‌اس با موفقیت ست شد 🛡️")

def fw(status):
    state = "on" if status == "on" else "off"
    run_cmd(f"netsh advfirewall set allprofiles state {state}")
    messagebox.showinfo("Firewall", f"فایروال { 'فعال' if status=='on' else 'غیرفعال' } شد")

# --- طراحی محیط گرافیکی (UI حرفه‌ای) ---
root = tk.Tk()
root.title("Network Pro - Eng. Kalantari")
root.geometry("450x680")
root.configure(bg="#0F172A")

# هدر
header = tk.Frame(root, bg="#1E293B", height=80)
header.pack(fill="x")
tk.Label(header, text="⚖️ دفتر وکالت اکبر کلانتری ⚖️", fg="#38BDF8", bg="#1E293B", font=("Segoe UI", 20, "bold")).pack(pady=15)

# بدنه
main_frame = tk.Frame(root, bg="#0F172A")
main_frame.pack(pady=20)

def create_btn(text, color, cmd, icon=""):
    btn = tk.Button(main_frame, text=f"{icon} {text}", bg=color, fg="white", font=("Tahoma", 10, "bold"),
                    width=32, height=2, bd=0, cursor="hand2", command=cmd,
                    activebackground="#ffffff", activeforeground=color)
    btn.pack(pady=8)
    btn.bind("<Enter>", lambda e: btn.config(bg="#1E293B", fg=color))
    btn.bind("<Leave>", lambda e: btn.config(bg=color, fg="white"))

# دکمه‌های عملیاتی
create_btn("حالت کارخانه (Automatic DHCP)", "#F59E0B", reset_to_factory, "🔄")

create_btn("تعمیر و نوسازی اتصال", "#0EA5E9", repair, "🚀")
create_btn("رفع تحریم (DNS شکن)", "#6366F1", lambda: set_dns("178.22.122.100", "185.51.200.2"), "🛡️")
create_btn("سرعت بالا (DNS گوگل)", "#10B981", lambda: set_dns("8.8.8.8", "8.8.4.4"), "🌐")
create_btn("غیرفعال‌سازی فایروال", "#EF4444", lambda: fw("off"), "🔓")
create_btn("فعال‌سازی فایروال", "#8B5CF6", lambda: fw("on"), "🔒")

# فوتر
tk.Label(root, text="──────────────────────────", fg="#334155", bg="#0F172A").pack(pady=10)
tk.Button(root, text="EXIT", fg="#94A3B8", bg="#0F172A", bd=0, command=root.quit, font=("Arial", 10, "bold")).pack()

footer = tk.Frame(root, bg="#0F172A")
footer.pack(side="bottom", fill="x", pady=15)
tk.Label(footer, text="Designed by:", fg="#64748B", bg="#0F172A", font=("Consolas", 8)).pack()
tk.Label(footer, text="Eng. Akbar Kalantari", fg="#38BDF8", bg="#0F172A", font=("Consolas", 10, "bold")).pack()

if __name__ == "__main__":
    if not is_admin():
        messagebox.showwarning("Admin Needed", "مهندس عزیز، برای اعمال تغییرات کارخانه و DNS، لطفاً برنامه را با Run as Administrator اجرا کنید.")
    root.mainloop()
