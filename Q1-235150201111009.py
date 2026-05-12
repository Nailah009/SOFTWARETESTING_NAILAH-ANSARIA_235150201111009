# Kuis Pengujian Perangkat Lunak - Black-Box Testing
# Studi Kasus: Sistem Peminjaman Ruang Diskusi Kampus
# Tester: Nailah Ansaria - 235150201111009

TESTER_NAME = "Nailah Ansaria"
NIM = "235150201111009"


# ============================================================
# FR-01: Validasi Durasi Pinjam
# ============================================================

def validate_duration(duration):
    """
    FR-01:
    Durasi peminjaman harus berada pada rentang 1-4 jam.
    Jika di luar rentang tersebut, sistem menolak.
    """
    if 1 <= duration <= 4:
        return True, "DURASI VALID: peminjaman diterima"
    return False, "DITOLAK: durasi harus 1-4 jam"


def run_duration_tests():
    print("\n=== FR-01: EP & BVA DURASI PINJAM ===")

    ep_tests = [
        ("EP-01", 0, "Invalid bawah"),
        ("EP-02", 2, "Valid"),
        ("EP-03", 5, "Invalid atas"),
    ]

    print("\n-- Equivalence Partitioning --")
    for tc_id, duration, kelas in ep_tests:
        result, message = validate_duration(duration)
        print(f"{tc_id} | duration={duration} jam | {kelas} => {result} | {message}")

    bva_tests = [
        ("BVA-01", 0, "min-1"),
        ("BVA-02", 1, "min"),
        ("BVA-03", 2, "min+1"),
        ("BVA-04", 3, "max-1"),
        ("BVA-05", 4, "max"),
        ("BVA-06", 5, "max+1"),
    ]

    print("\n-- Boundary Value Analysis --")
    for tc_id, duration, batas in bva_tests:
        result, message = validate_duration(duration)
        print(f"{tc_id} | duration={duration} jam | {batas} => {result} | {message}")


# ============================================================
# FR-02: Aturan Peminjaman Ruang - Decision Table
# ============================================================

def can_book(is_registered, no_violation, room_available):
    """
    FR-02:
    Mahasiswa boleh meminjam ruang jika:
    1. Mahasiswa terdaftar
    2. Tidak memiliki pelanggaran
    3. Ruang tersedia
    """
    if not is_registered:
        return False, "DITOLAK: MAHASISWA TIDAK TERDAFTAR"

    if not no_violation:
        return False, "DITOLAK: MAHASISWA MEMILIKI PELANGGARAN"

    if not room_available:
        return False, "DITOLAK: RUANG TIDAK TERSEDIA"

    return True, "BOOKING BERHASIL"


def run_decision_table_tests():
    print("\n=== FR-02: DECISION TABLE ATURAN PEMINJAMAN ===")

    print("\nMAPPING:")
    print("C1 = Mahasiswa terdaftar")
    print("C2 = Tidak memiliki pelanggaran")
    print("C3 = Ruang tersedia")

    decision_tests = [
        # TC ID, C1, C2, C3
        ("TC-DT-01", True, True, True),      # Booking berhasil
        ("TC-DT-02", True, True, False),     # Ruang tidak tersedia
        ("TC-DT-03", True, False, True),     # Memiliki pelanggaran
        ("TC-DT-04", False, True, True),     # Tidak terdaftar
    ]

    print("\n-- Decision Table Test --")
    for tc_id, registered, no_violation, available in decision_tests:
        result, message = can_book(registered, no_violation, available)
        print(
            f"{tc_id} | "
            f"(C1={registered}, C2={no_violation}, C3={available}) "
            f"=> {result} | {message}"
        )


# ============================================================
# FR-03: State Transition Testing - Status Ruang
# ============================================================

VALID_TRANSITIONS = {
    ("AVAILABLE", "REQUEST_BOOKING"): "RESERVED",
    ("RESERVED", "START_USE"): "IN_USE",
    ("IN_USE", "END_USE"): "COMPLETED",
}


def transition_status(current_state, event):
    """
    FR-03:
    Jika event valid, sistem berpindah ke next state.
    Jika event invalid, sistem menolak dan state tetap sama.
    """
    key = (current_state, event)

    if key in VALID_TRANSITIONS:
        next_state = VALID_TRANSITIONS[key]
        return True, next_state, "TRANSISI VALID"

    return False, current_state, "TRANSISI DITOLAK"


def run_state_transition_tests():
    print("\n=== FR-03: STATE TRANSITION STATUS RUANG ===")

    print("\nALUR VALID:")
    print("AVAILABLE -> RESERVED -> IN_USE -> COMPLETED")

    print("\n-- Valid Transition --")
    valid_tests = [
        ("TC-ST-01", "AVAILABLE", "REQUEST_BOOKING"),
        ("TC-ST-02", "RESERVED", "START_USE"),
        ("TC-ST-03", "IN_USE", "END_USE"),
    ]

    for tc_id, state, event in valid_tests:
        allowed, next_state, message = transition_status(state, event)
        print(
            f"{tc_id} | state={state}, event={event} "
            f"=> allowed={allowed}, next_state={next_state} | {message}"
        )

    print("\n-- Invalid Transition --")
    invalid_tests = [
        ("TC-ST-04", "AVAILABLE", "START_USE"),
        ("TC-ST-05", "AVAILABLE", "END_USE"),
        ("TC-ST-06", "RESERVED", "END_USE"),
        ("TC-ST-07", "IN_USE", "REQUEST_BOOKING"),
        ("TC-ST-08", "COMPLETED", "START_USE"),
    ]

    for tc_id, state, event in invalid_tests:
        allowed, next_state, message = transition_status(state, event)
        print(
            f"{tc_id} | state={state}, event={event} "
            f"=> allowed={allowed}, next_state={next_state} | {message}"
        )


# ============================================================
# Main Program
# ============================================================

if __name__ == "__main__":
    print("============================================================")
    print(f"Tester: {TESTER_NAME} - {NIM}")
    print("Kuis Pengujian Perangkat Lunak - Black-Box Testing")
    print("Studi Kasus: Sistem Peminjaman Ruang Diskusi Kampus")
    print("============================================================")

    run_duration_tests()
    run_decision_table_tests()
    run_state_transition_tests()
