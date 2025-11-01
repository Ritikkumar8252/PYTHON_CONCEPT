# ---------------------------------------------------
# 🟢 shutil Module
# ---------------------------------------------------

'''
shutil module Python me file aur folder operations ke liye use hota hai, jo os se zyada 
advance hai. Ye mainly copy, move, delete, archive jaise kaam ke liye kaam aata hai.
Chalo step by step dekhte hain 👇'''

# 🟢 shutil Module Basics
import shutil

# 🔹 1. File Copy karna
import shutil

# Ek file copy karna
shutil.copy("source.txt", "copy.txt")

# Copy with metadata (permissions, modification time)
shutil.copy2("source.txt", "copy_meta.txt")

"""Metadata = "data about data"
Yaani ek file/folder ke baare me extra information jo uske content ke alawa hoti hai.

File ka content = jo text, image ya video andar stored hai.
File ka metadata = uske baare me details jaise:

📅 Creation time (kab banayi gayi)
🕒 Last modification time (kab update hui)
👀 Last access time (kab open ki gayi)
🔐 Permissions (kaun read/write/execute kar sakta hai)
👤 Owner (kis user ne banayi hai)
📦 File size"""

# 👉 copy() sirf content copy karta hai.
# 👉 copy2() content + metadata dono copy karta hai.

# 🔹 2. File Move karna (cut-paste)
import shutil

# File move karna (cut + paste)
shutil.move("copy.txt", "MovedCopy.txt")


# 👉 Ye source se file uthakar destination me daal deta hai.

# 🔹 3. Entire Folder Copy karna
import shutil

# Ek pura folder copy karna
shutil.copytree("ParentFolder", "BackupFolder")


# 👉 Agar ParentFolder ke andar aur bhi files/folders hain, sab copy ho jaenge.

# 🔹 4. Entire Folder Delete karna
import shutil

# Ek pura folder delete karna (contents ke sath)
shutil.rmtree("BackupFolder")


# 👉 os.rmdir() sirf empty folder delete karta hai, lekin shutil.rmtree() folder + uske contents delete karta hai.

# 🔹 5. File/Folder Permissions Change karna
import shutil

# File ke permissions set karna
shutil.copymode("source.txt", "copy_meta.txt")  # Sirf permissions copy

# 🔹 6. Disk Usage Info lena
import shutil

usage = shutil.disk_usage("C:/")   # Tumhare system ke C drive ka info
print("Total Space:", usage.total // (1024**3), "GB")
print("Used Space:", usage.used // (1024**3), "GB")
print("Free Space:", usage.free // (1024**3), "GB")

# 🔹 7. File/Folder Archiving
import shutil

# Ek folder ko zip me convert karna
shutil.make_archive("my_backup", "zip", "ParentFolder")

# 👉 Ye ParentFolder ka ek my_backup.zip file bana dega.

# 📝 Summary (Hinglish)

#  shutil.copy() → file copy karne ke liye
#  shutil.copy2() → file + metadata copy karne ke liye
#  shutil.move() → file/folder move (cut-paste) karne ke liye
#  shutil.copytree() → pura folder copy karne ke liye
#  shutil.rmtree() → pura folder delete karne ke liye
#  shutil.disk_usage() → storage space check karne ke liye
#  shutil.make_archive() → folder ka zip banane ke liye

# ====================================================
import os
import shutil

def show_menu():
    print("\n===== PRO FILE MANAGER =====")
    print("1. Show Current Directory")
    print("2. Change Directory")
    print("3. List Files/Folders")
    print("4. Create Folder")
    print("5. Delete Folder")
    print("6. Rename File/Folder")
    print("7. Check Path Info")
    print("8. Create File and Write Data")
    print("9. Read File Content")
    print("10. Delete File")
    print("11. Copy File/Folder")
    print("12. Move File/Folder")
    print("13. Backup Folder (ZIP)")
    print("14. Disk Usage Info")
    print("15. Exit")
    print("=============================")


def file_manager():
    while True:
        show_menu()
        choice = input("Enter your choice (1-15): ")

        if choice == "1":  # Current directory
            print("📂 Current Directory:", os.getcwd())

        elif choice == "2":  # Change directory
            path = input("Enter path: ")
            try:
                os.chdir(path)
                print("✅ Changed to:", os.getcwd())
            except FileNotFoundError:
                print("❌ Directory not found!")

        elif choice == "3":  # List files/folders
            print("📑 Files and Folders:", os.listdir())

        elif choice == "4":  # Create folder
            folder = input("Enter folder name: ")
            try:
                os.mkdir(folder)
                print(f"✅ Folder '{folder}' created")
            except FileExistsError:
                print("❌ Already exists!")

        elif choice == "5":  # Delete folder
            folder = input("Enter folder name: ")
            try:
                shutil.rmtree(folder)
                print(f"🗑️ Folder '{folder}' deleted")
            except FileNotFoundError:
                print("❌ Not found!")

        elif choice == "6":  # Rename
            old = input("Enter old name: ")
            new = input("Enter new name: ")
            try:
                os.rename(old, new)
                print(f"✅ Renamed '{old}' to '{new}'")
            except FileNotFoundError:
                print("❌ File/Folder not found!")

        elif choice == "7":  # Path info
            path = input("Enter path: ")
            print("🔎 Exists?", os.path.exists(path))
            print("📄 Is File?", os.path.isfile(path))
            print("📁 Is Folder?", os.path.isdir(path))
            print("Base Name:", os.path.basename(path))
            print("Directory Name:", os.path.dirname(path))
            print("Absolute Path:", os.path.abspath(path))

        elif choice == "8":  # Create file + write
            filename = input("Enter filename: ")
            data = input("Enter text: ")
            with open(filename, "w", encoding="utf-8") as f:
                f.write(data)
            print(f"✅ File '{filename}' created")

        elif choice == "9":  # Read file
            filename = input("Enter filename: ")
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    print("📖 Content:\n", f.read())
            except FileNotFoundError:
                print("❌ File not found!")

        elif choice == "10":  # Delete file
            filename = input("Enter filename: ")
            try:
                os.remove(filename)
                print(f"🗑️ File '{filename}' deleted")
            except FileNotFoundError:
                print("❌ File not found!")

        elif choice == "11":  # Copy file/folder
            src = input("Enter source path: ")
            dst = input("Enter destination path: ")
            try:
                if os.path.isfile(src):
                    shutil.copy2(src, dst)
                else:
                    shutil.copytree(src, dst)
                print(f"✅ Copied '{src}' to '{dst}'")
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "12":  # Move file/folder
            src = input("Enter source path: ")
            dst = input("Enter destination path: ")
            try:
                shutil.move(src, dst)
                print(f"✅ Moved '{src}' to '{dst}'")
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "13":  # Backup folder as zip
            folder = input("Enter folder path: ")
            try:
                shutil.make_archive("backup", "zip", folder)
                print(f"✅ Backup created: backup.zip")
            except Exception as e:
                print("❌ Error:", e)

        elif choice == "14":  # Disk usage info
            path = input("Enter drive/folder path: ")
            usage = shutil.disk_usage(path)
            print("💾 Total:", usage.total // (1024**3), "GB")
            print("📂 Used:", usage.used // (1024**3), "GB")
            print("📭 Free:", usage.free // (1024**3), "GB")

        elif choice == "15":  # Exit
            print("👋 Exiting Pro File Manager. Goodbye!")
            break

        else:
            print("❌ Invalid choice, try again!")


if __name__ == "__main__":
    file_manager()
