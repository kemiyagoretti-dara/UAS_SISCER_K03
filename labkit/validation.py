
# ==========================================
# VALIDASI INPUT SISTEM LAB-KIT
# ==========================================

def validate_input(data):

    # Lima data yang wajib tersedia
    required_fields = [
        "authorized",
        "primary_display_ok",
        "backup_display_ok",
        "network_ok",
        "kit_available"
    ]

    # Memeriksa kelengkapan data
    for field in required_fields:
        if field not in data or data[field] is None:
            return False, f"Data {field} belum tersedia."

    # Memeriksa nilai harus berupa angka 0 atau 1
    for field in required_fields:
        if type(data[field]) is not int or data[field] not in (0, 1):
            return False, f"Nilai {field} harus 0 atau 1."

    # Jika seluruh data valid
    return True, "Input valid."
