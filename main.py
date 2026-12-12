
# ==========================================
# PROGRAM UTAMA SISTEM LAB-KIT
# ==========================================


import json
from pathlib import Path

from labkit.validation import validate_input
from labkit.planner import search_plan, replan
from labkit.explanation import explain_plan, explain_no_plan
# ==========================================
# DATA 10 SKENARIO PENGUJIAN
# ==========================================

TEST_CASES = {
    "1": {
        "name": "Semua fasilitas tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "2": {
        "name": "Layar utama rusak, layar cadangan tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 0,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "3": {
        "name": "Kedua layar tidak tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 0,
            "backup_display_ok": 0,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "4": {
        "name": "Tidak ada otorisasi",
        "data": {
            "authorized": 0,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "5": {
        "name": "Jaringan tidak tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 0,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "6": {
        "name": "Kit praktikum tidak tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 0
        },
        "mode": "initial"
    },
    "7": {
        "name": "Input tidak lengkap",
        "data": {
            "authorized": 1,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 1
        },
        "mode": "initial"
    },
    "8": {
        "name": "Input tidak valid",
        "data": {
            "authorized": 2,
            "primary_display_ok": 1,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "initial"
    },
    "9": {
        "name": "Replanning menggunakan layar cadangan",
        "data": {
            "authorized": 1,
            "primary_display_ok": 0,
            "backup_display_ok": 1,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "replanning"
    },
    "10": {
        "name": "Replanning, kedua layar tidak tersedia",
        "data": {
            "authorized": 1,
            "primary_display_ok": 0,
            "backup_display_ok": 0,
            "network_ok": 1,
            "kit_available": 1
        },
        "mode": "replanning"
    }
}

# ==========================================
# MEMBACA DATASET JSON
# ==========================================

def load_dataset():
    # Menentukan lokasi file dataset.json
    file_path = Path(__file__).parent / "data" / "dataset.json"

    # Membuka dan membaca file JSON
    with open(file_path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset


# Mengambil data dari dataset.json
DATASET = load_dataset()

# Memperbarui data skenario 1-6 menggunakan dataset
for item in DATASET:
    number = item["case_id"].replace("L", "")

    if number in TEST_CASES:
        TEST_CASES[number]["data"] = {
            key: value
            for key, value in item.items()
            if key != "case_id"
        }


# ==========================================
# MENAMPILKAN MENU PENGUJIAN
# ==========================================

def show_menu():

    print("\nSISTEM PERENCANAAN LAB-KIT")
    print("==========================")
    print("PILIH SKENARIO PENGUJIAN")
    print("--------------------------")

    for number, test in TEST_CASES.items():
        print(f"{number}. {test['name']}")

    print("0. Keluar")
    print("--------------------------")


# ==========================================
# MENJALANKAN PENGUJIAN
# ==========================================

def run_test(number):

    test = TEST_CASES[number]
    data = test["data"]
    mode = test["mode"]

    print("\n================================")
    print("PENGUJIAN:", test["name"])
    print("================================")

    # Validasi input
    valid, message = validate_input(data)

    print("\nValidasi:", message)

    if not valid:
        print("\nStatus: NOT READY")
        print("Pencarian rencana tidak dilakukan.")
        return

    # ======================================
    # MODE PERENCANAAN AWAL
    # ======================================

    if mode == "initial":

        print("\nMode: PERENCANAAN AWAL")

        plan, total_cost = search_plan(data)

        if plan is not None:

            print("\nStatus: READY")
            print("\nUrutan aksi:")

            for i, action in enumerate(plan, start=1):
                print(f"{i}. {action}")

            print("\nTotal biaya:", total_cost)

            explain_plan(plan, data)

        else:

            print("\nStatus: NOT READY")
            print("Alasan:", explain_no_plan(data))
            print("Tidak ditemukan rencana.")

    # ======================================
    # MODE REPLANNING
    # ======================================

    else:

        print("\nMode: REPLANNING")

        executed_actions = [
            "OPEN_ROOM",
            "POWER_ON"
        ]

        print("\nAksi yang sudah dilakukan:")

        for i, action in enumerate(executed_actions, start=1):
            print(f"{i}. {action}")

        print("\nGangguan: Layar utama tidak tersedia.")

        new_plan, total_cost, executed_cost = replan(
            data,
            executed_actions
        )

        if new_plan is not None:

            print("\nStatus: REPLANNING")
            print("\nRencana baru:")

            for i, action in enumerate(new_plan, start=1):
                print(f"{i}. {action}")

            print("\nBiaya aksi sebelumnya:", executed_cost)
            print("Total biaya keseluruhan:", total_cost)
            print("Status akhir: READY")

            explain_plan(new_plan, data)

        else:

            print("\nStatus: NOT READY")
            print("Alasan:", explain_no_plan(data))
            print("Tidak ditemukan rencana baru.")
            print("Biaya aksi sebelumnya:", executed_cost)
            print("Aksi lanjutan tidak dijalankan.")


# ==========================================
# PROGRAM UTAMA
# ==========================================

def main():

    while True:

        show_menu()

        choice = input("Pilih pengujian (0-10): ").strip()

        if choice == "0":
            print("\nProgram selesai. Terima kasih!")
            break

        if choice not in TEST_CASES:
            print("\nPilihan tidak valid. Silakan pilih 0-10.")
            continue

        run_test(choice)


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
