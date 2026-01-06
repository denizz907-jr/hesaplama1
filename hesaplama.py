import tkinter as tk
ekran=tk.Tk()
ekran.geometry("500x500")
ekran.title("Hesaplama")
ekran.config(bg="lightcyan")
e1=tk.Entry(ekran, width=20)
e1.pack()#ekrandaki dikdörtgeni çizer

def yaz(sayi):
    e1.insert(tk.END,sayi)

def islem(islem):
    global sayi1
    sayi1 = e1.get()

    e1.delete(0,tk.END)

def sonuc(sayi2):
    sonuc=str(int(sayi1)+int(sayi2))
    e1.delete(0, tk.END)
    e1.insert(0,sonuc)




b7=tk.Button(ekran,text="7",bg="Dark Red",fg="white", command=lambda:yaz("7"))
b7.place(x=150,y=100)
b8=tk.Button(ekran,text="8",bg="Dark Red",fg="white", command=lambda:yaz("8"))
b8.place(x=200,y=100)
b9=tk.Button(ekran,text="9",bg="Dark Red",fg="white", command=lambda:yaz("9"))
b9.place(x=250,y=100)
b4=tk.Button(ekran,text="4",bg="Dark Red",fg="white", command=lambda:yaz("4"))
b4.place(x=150,y=150)
b5=tk.Button(ekran,text="5",bg="Dark Red",fg="white", command=lambda:yaz("5"))
b5.place(x=200,y=150)
b6=tk.Button(ekran,text="6",bg="Dark Red",fg="white", command=lambda:yaz("6"))
b6.place(x=250,y=150)
b1=tk.Button(ekran,text="1",bg="Dark Red",fg="white", command=lambda:yaz("1"))
b1.place(x=150,y=190)
b2=tk.Button(ekran,text="2",bg="Dark Red",fg="white", command=lambda:yaz("2"))
b2.place(x=200,y=190)
b3=tk.Button(ekran,text="3",bg="Dark Red",fg="white", command=lambda:yaz("3"))
b3.place(x=250,y=190)
b0=tk.Button(ekran,text="0",bg="Dark Red",fg="white", command=lambda:yaz("0"))
b0.place(x=200,y=230)
bartı=tk.Button(ekran,text="+",bg="Dark Red",fg="white", command=lambda:islem("topla"))
bartı.place(x=200,y=270)
esittir=tk.Button(ekran,text="=",bg="Dark Red",fg="white", command=lambda:sonuc())
esittir.place(x=200,y=310)





ekran.mainloop()