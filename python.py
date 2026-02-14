
import os

def header():
    print(50*"=")
    print(f"{"APLIKASI Q&A BY FANZZ DEV":^50}")
    print(50*"=")

def soal1():
    print("1. BERAPA HASIL DARI 2 X 2? \n")
    print("A. 10 \nB. 4\nC. 20\nD. 1\n")
    inputuser = str(input("Masukan jawaban kamu! = "))
    if inputuser == "b" or inputuser == "B":
        print("Jawaban benar! \n")
    else :
        print("Jawaban salah! :c")

def soal2():
    print("2. BERAPA HASIL DARI 10 : 2 \n")
    print("A. 10 \nB. 4\nC. 5\nD. 1\n")
    inputuser = str(input("Masukan jawaban kamu! = "))
    if inputuser == "c" or inputuser == "C":
        print("Jawaban benar! \n")
    else :
        print("Jawaban salah! :c")

def soal3():
    print("3. BERAPA AKAR 25 \n")
    print("A. 10 \nB. 4\nC. 5\nD. 1\n")
    inputuser = str(input("Masukan jawaban kamu! = "))
    if inputuser == "c" or inputuser == "C":
        print("Jawaban benar! \n")
    else :
        print("Jawaban salah! :c")

# \n <-- ini untuk jarak antar baris


while True:
    os.system("cls")
    header()
    soal1()
    soal2()
    soal3()
    break
