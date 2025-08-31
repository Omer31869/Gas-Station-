import customtkinter as ctk
from CTkMessagebox import CTkMessagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("BestOil")
root.geometry("400x500")

benzin_qiymetleri = {
    "A-98 (3.0 AZN)": 3.0,
    "A-92 (1.0 AZN)": 1.0,
    "A-95 (2.0 AZN)": 2.0
} 

secilen_benzin = ctk.StringVar(value="A-95 (2.0 AZN)")
benzin_miqdar = ctk.StringVar(value="0")


kafe_qiymetleri = {
    "Hot dog (2.0 AZN)": 2.0,
    "Hamburger (5.4 AZN)": 5.4,
    "French fries (2.5 AZN)": 2.5,
    "Coca-Cola (1.0 AZN)": 1.0
} 

kafe_secilenler = {} 
kafe_miqdarlar = {}  

def hesabla():

    try:
        benzin_litr = float(benzin_miqdar.get())
        if benzin_litr < 0:
            CTkMessagebox(title="Xəta", message="Benzin miqdarı mənfi ola bilməz!", icon="cancel")
            return
    except:
        CTkMessagebox(title="Xəta", message="Benzin miqdarını düzgün daxil edin!", icon="cancel")
        return

    benzin_qiymet = benzin_qiymetleri[secilen_benzin.get()]
    benzin_pulu = benzin_qiymet * benzin_litr


    kafe_pulu = 0
    for yemek_adi in kafe_qiymetleri:  
        if kafe_secilenler[yemek_adi].get() == 1:
            try:
                miqdar = float(kafe_miqdarlar[yemek_adi].get())
                if miqdar < 0:
                    CTkMessagebox(title="Xəta", message=f"{yemek_adi} miqdarı mənfi ola bilməz!", icon="cancel")
                    return
            except:
                CTkMessagebox(title="Xəta", message=f"{yemek_adi} miqdarını düzgün yazın!", icon="cancel")
                return
            kafe_pulu += kafe_qiymetleri[yemek_adi] * miqdar

    umumi = benzin_pulu + kafe_pulu
    netice_yazi.configure(text=str(umumi) + " AZN")


frame_benzin = ctk.CTkFrame(root) 
frame_benzin.pack(padx=10, pady=5)

ctk.CTkLabel(frame_benzin, text="Seçdiyiniz benzin:").pack(anchor="w", pady=5)

for ad in benzin_qiymetleri:  
    ctk.CTkRadioButton(frame_benzin, text=ad, variable=secilen_benzin, value=ad).pack(anchor="w")

ctk.CTkLabel(frame_benzin, text="Miqdar (litr):").pack(anchor="w", pady=5)
ctk.CTkEntry(frame_benzin, textvariable=benzin_miqdar).pack(anchor="w")


frame_kafe = ctk.CTkFrame(root) 
frame_kafe.pack(padx=10, pady=5)

ctk.CTkLabel(frame_kafe, text="Mini-Cafe").pack(anchor="w", pady=5)

for yemek_adi in kafe_qiymetleri:
    kafe_secilenler[yemek_adi] = ctk.IntVar() 
    kafe_miqdarlar[yemek_adi] = ctk.StringVar(value="0") 

    row = ctk.CTkFrame(frame_kafe)
    row.pack(anchor="w", pady=2)

    ctk.CTkCheckBox(row, text=yemek_adi, variable=kafe_secilenler[yemek_adi]).pack(side="left")
    ctk.CTkEntry(row, textvariable=kafe_miqdarlar[yemek_adi], width=50).pack(side="right") 


hesabla_btn = ctk.CTkButton(root, text="Hesabla", command=hesabla)
hesabla_btn.pack(pady=10)


netice_yazi = ctk.CTkLabel(root, text="0 AZN", font=("Arial", 16))
netice_yazi.pack(pady=5)

root.mainloop()

