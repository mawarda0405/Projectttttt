"""
PROGRAM NFA, DFA, DAN KONVERSI NFA KE DFA
Bahasa: Python 3
Catatan: Program ini menggunakan automata tanpa transisi epsilon (epsilon-free).
"""

from collections import deque

# ============================================================
# CONTOH NFA
# ============================================================
ALPHABET = {"0", "1"}
STATES = {"q0", "q1", "q2"}
START_STATE = "q0"
FINAL_STATES = {"q2"}

# Nilai transisi berupa himpunan state tujuan.
NFA_TRANSITIONS = {
    ("q0", "0"): {"q0", "q1"},
    ("q0", "1"): {"q0"},
    ("q1", "0"): set(),
    ("q1", "1"): {"q2"},
    ("q2", "0"): {"q2"},
    ("q2", "1"): {"q2"},
}


def run_nfa(string):
    """Menjalankan string pada NFA dengan simulasi himpunan state aktif."""
    current_states = {START_STATE}
    print(f"State awal NFA: {sorted(current_states)}")

    for symbol in string:
        if symbol not in ALPHABET:
            print(f"Simbol '{symbol}' tidak termasuk alfabet {sorted(ALPHABET)}.")
            return False

        next_states = set()
        for state in current_states:
            next_states.update(NFA_TRANSITIONS.get((state, symbol), set()))

        current_states = next_states
        print(f"Input '{symbol}' -> state aktif: {sorted(current_states)}")

        if not current_states:
            break

    accepted = bool(current_states.intersection(FINAL_STATES))
    print("HASIL NFA:", "DITERIMA" if accepted else "DITOLAK")
    return accepted


def convert_nfa_to_dfa():
    """Konversi NFA ke DFA menggunakan subset construction."""
    start_subset = frozenset({START_STATE})
    queue = deque([start_subset])
    discovered = {start_subset}
    dfa_transitions = {}

    while queue:
        subset = queue.popleft()

        for symbol in sorted(ALPHABET):
            destination = set()
            for state in subset:
                destination.update(NFA_TRANSITIONS.get((state, symbol), set()))

            destination_subset = frozenset(destination)
            dfa_transitions[(subset, symbol)] = destination_subset

            if destination_subset not in discovered:
                discovered.add(destination_subset)
                queue.append(destination_subset)

    dfa_final_states = {
        subset for subset in discovered
        if subset.intersection(FINAL_STATES)
    }
    return start_subset, discovered, dfa_final_states, dfa_transitions


def display_dfa(start, states, finals, transitions):
    """Menampilkan hasil konversi dalam bentuk tabel."""
    print("\n=== HASIL KONVERSI NFA KE DFA ===")
    print("State awal DFA:", format_subset(start))
    print("Final state DFA:", [format_subset(s) for s in sorted(states, key=format_subset)])
    print("\nTabel Transisi DFA:")
    print(f"{'State':<18} {'Input 0':<18} {'Input 1':<18}")
    print("-" * 54)

    for state in sorted(states, key=format_subset):
        zero = transitions[(state, "0")]
        one = transitions[(state, "1")]
        print(f"{format_subset(state):<18} {format_subset(zero):<18} {format_subset(one):<18}")


def format_subset(subset):
    if not subset:
        return "∅"
    return "{" + ",".join(sorted(subset)) + "}"


def run_dfa(string, start, states, finals, transitions):
    """Menjalankan string pada DFA hasil konversi."""
    current = start
    print(f"State awal DFA: {format_subset(current)}")

    for symbol in string:
        if symbol not in ALPHABET:
            print(f"Simbol '{symbol}' tidak termasuk alfabet {sorted(ALPHABET)}.")
            return False

        current = transitions[(current, symbol)]
        print(f"Input '{symbol}' -> {format_subset(current)}")

    accepted = current in finals
    print("HASIL DFA:", "DITERIMA" if accepted else "DITOLAK")
    return accepted


def main():
    print("=" * 58)
    print(" PROGRAM NFA, DFA, DAN KONVERSI NFA KE DFA")
    print("=" * 58)
    print("Alfabet:", sorted(ALPHABET))
    print("State:", sorted(STATES))
    print("State awal:", START_STATE)
    print("Final state NFA:", sorted(FINAL_STATES))

    start, dfa_states, dfa_finals, dfa_transitions = convert_nfa_to_dfa()

    while True:
        print("\nMENU")
        print("1. Uji string menggunakan NFA")
        print("2. Tampilkan hasil konversi NFA ke DFA")
        print("3. Uji string menggunakan DFA hasil konversi")
        print("4. Keluar")
        choice = input("Pilih menu (1-4): ").strip()

        if choice == "1":
            value = input("Masukkan string biner (0 dan 1): ").strip()
            run_nfa(value)
        elif choice == "2":
            display_dfa(start, dfa_states, dfa_finals, dfa_transitions)
        elif choice == "3":
            value = input("Masukkan string biner (0 dan 1): ").strip()
            run_dfa(value, start, dfa_states, dfa_finals, dfa_transitions)
        elif choice == "4":
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih 1 sampai 4.")


if __name__ == "__main__":
    main()
