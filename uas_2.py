from collections import deque

stack = deque()

def menu():
    print("\n--- PROGRAM STACK ---")
    print("1. AppendLeft")
    print("2. Pop")
    print("3. PopLeft")
    print("4. Clear")
    print("5. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    # 1. AppendLeft
    if pilihan == "1":
        data = input("Masukkan data: ")
        stack.appendleft(data)
        print("Isi stack:", list(stack))

    # 2. Pop (hapus kanan)
    elif pilihan == "2":
        if stack:
            print("Data yang di-pop:", stack.pop())
        else:
            print("Stack kosong!")
        print("Isi stack:", list(stack))

    # 3. PopLeft (hapus kiri)
    elif pilihan == "3":
        if stack:
            print("Data yang di-pop-left:", stack.popleft())
        else:
            print("Stack kosong!")
        print("Isi stack:", list(stack))

    # 4. Clear
    elif pilihan == "4":
        stack.clear()
        print("Stack telah dikosongkan.")

    # 5. Keluar
    elif pilihan == "5":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
