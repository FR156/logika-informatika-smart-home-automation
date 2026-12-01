# Line-by-Line Guide

Panduan ini dibuat OTOMATIS oleh `tools/generate_line_guide.py` dari source code final, sehingga
nomor baris selalu cocok. **Jalankan ulang generator setiap kali source code berubah.**

Cara membaca: setiap entri berisi nomor baris, kode asli, dan penjelasan. Penjelasan disusun dari
struktur program (AST): jenis pernyataan, nama variabel/fungsi, parameter, ekspresi, serta tujuan
fungsi yang diambil dari docstring-nya. Setelah setiap fungsi/class ada paragraf *Hubungan antarbaris*.

Perintah: `python tools/generate_line_guide.py`

## boolean_operations.py

~~~~text
File: boolean_operations.py

Line 1:
Kode: """Modul operator Boolean.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menyediakan enam operator Boolean (AND, OR, NOT, XOR, NAND, NOR) sebagai
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     fungsi terpisah, ditambah utilitas tabel kebenaran dan nilai referensi
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     aritmetika 0/1 yang dipakai untuk validasi pada mini research.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: Semua modul lain WAJIB memakai fungsi di sini untuk keputusan logika sistem,
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode: sehingga seluruh logika Boolean proyek berada di satu tempat.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 10:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: from itertools import product
Penjelasan: Mengimpor product dari modul `itertools`.

Line 13:
Kode: from typing import Callable, Dict, List, Tuple
Penjelasan: Mengimpor Callable, Dict, List, Tuple dari modul `typing`.

Line 14:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 15:
Kode: OPERATOR_NAMES: Tuple[str, ...] = ("AND", "OR", "NOT", "XOR", "NAND", "NOR")
Penjelasan: Mendeklarasikan variabel `OPERATOR_NAMES` bertipe `Tuple[str, ...]` dengan nilai awal `("AND", "OR", "NOT", "XOR", "NAND", "NOR")`.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 18:
Kode: def boolean_and(a: bool, b: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_and` dengan parameter: a: bool, b: bool dan tipe kembalian `bool`. Tujuan: AND: TRUE hanya jika kedua masukan TRUE.

Line 19:
Kode:     """AND: TRUE hanya jika kedua masukan TRUE.
Penjelasan: Bagian docstring `boolean_and`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 20:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 21:
Kode:     Rumus: A AND B. Dipakai pada syarat alarm dan lampu otomatis.
Penjelasan: Bagian docstring `boolean_and`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 22:
Kode:     """
Penjelasan: Bagian docstring `boolean_and`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 23:
Kode:     return bool(a and b)
Penjelasan: Mengembalikan hasil ekspresi `bool(a and b)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `boolean_and`, baris 18-23): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: AND: TRUE hanya jika kedua masukan TRUE.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 26:
Kode: def boolean_or(a: bool, b: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_or` dengan parameter: a: bool, b: bool dan tipe kembalian `bool`. Tujuan: OR: TRUE jika minimal satu masukan TRUE.

Line 27:
Kode:     """OR: TRUE jika minimal satu masukan TRUE.
Penjelasan: Bagian docstring `boolean_or`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     Rumus: A OR B. Dipakai untuk mendeteksi aktivitas pintu ATAU gerak.
Penjelasan: Bagian docstring `boolean_or`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 30:
Kode:     """
Penjelasan: Bagian docstring `boolean_or`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 31:
Kode:     return bool(a or b)
Penjelasan: Mengembalikan hasil ekspresi `bool(a or b)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `boolean_or`, baris 26-31): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: OR: TRUE jika minimal satu masukan TRUE.

Line 32:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 33:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 34:
Kode: def boolean_not(a: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_not` dengan parameter: a: bool dan tipe kembalian `bool`. Tujuan: NOT: membalik nilai masukan (TRUE menjadi FALSE dan sebaliknya).

Line 35:
Kode:     """NOT: membalik nilai masukan (TRUE menjadi FALSE dan sebaliknya)."""
Penjelasan: Bagian docstring `boolean_not`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 36:
Kode:     return not a
Penjelasan: Mengembalikan hasil ekspresi `not a` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `boolean_not`, baris 34-36): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: NOT: membalik nilai masukan (TRUE menjadi FALSE dan sebaliknya).

Line 37:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode: def boolean_xor(a: bool, b: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_xor` dengan parameter: a: bool, b: bool dan tipe kembalian `bool`. Tujuan: XOR: TRUE jika kedua masukan BERBEDA.

Line 40:
Kode:     """XOR: TRUE jika kedua masukan BERBEDA.
Penjelasan: Bagian docstring `boolean_xor`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 41:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 42:
Kode:     Definisi: (A AND NOT B) OR (NOT A AND B), yang setara dengan A != B untuk bool.
Penjelasan: Bagian docstring `boolean_xor`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 43:
Kode:     Dipakai membandingkan dua sensor pintu redundan.
Penjelasan: Bagian docstring `boolean_xor`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 44:
Kode:     """
Penjelasan: Bagian docstring `boolean_xor`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 45:
Kode:     return bool(a) != bool(b)
Penjelasan: Mengembalikan hasil ekspresi `bool(a) != bool(b)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `boolean_xor`, baris 39-45): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: XOR: TRUE jika kedua masukan BERBEDA.

Line 46:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 47:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 48:
Kode: def boolean_nand(a: bool, b: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_nand` dengan parameter: a: bool, b: bool dan tipe kembalian `bool`. Tujuan: NAND: kebalikan AND; FALSE hanya jika kedua masukan TRUE.

Line 49:
Kode:     """NAND: kebalikan AND; FALSE hanya jika kedua masukan TRUE."""
Penjelasan: Bagian docstring `boolean_nand`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 50:
Kode:     return not (a and b)
Penjelasan: Mengembalikan hasil ekspresi `not (a and b)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `boolean_nand`, baris 48-50): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: NAND: kebalikan AND; FALSE hanya jika kedua masukan TRUE.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 53:
Kode: def boolean_nor(a: bool, b: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `boolean_nor` dengan parameter: a: bool, b: bool dan tipe kembalian `bool`. Tujuan: NOR: kebalikan OR; TRUE hanya jika kedua masukan FALSE.

Line 54:
Kode:     """NOR: kebalikan OR; TRUE hanya jika kedua masukan FALSE."""
Penjelasan: Bagian docstring `boolean_nor`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 55:
Kode:     return not (a or b)
Penjelasan: Mengembalikan hasil ekspresi `not (a or b)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `boolean_nor`, baris 53-55): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: NOR: kebalikan OR; TRUE hanya jika kedua masukan FALSE.

Line 56:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 57:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 58:
Kode: BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]] = {
Penjelasan: Mendeklarasikan variabel `BINARY_OPERATORS` bertipe `Dict[str, Callable[[bool, bool], bool]]` dengan nilai awal `{ "AND": boolean_and, "OR": boolean_or, "XOR": boolean_xor, "NAND": boolean_nand, "NOR": boolean_nor, }`.

Line 59:
Kode:     "AND": boolean_and,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 60:
Kode:     "OR": boolean_or,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 61:
Kode:     "XOR": boolean_xor,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 62:
Kode:     "NAND": boolean_nand,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 63:
Kode:     "NOR": boolean_nor,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 64:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 58 (`BINARY_OPERATORS: Dict[str, Callable[[bool, bool], bool]]...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 65:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 66:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 67:
Kode: def operator_arity(name: str) -> int:
Penjelasan: Mendefinisikan fungsi `operator_arity` dengan parameter: name: str dan tipe kembalian `int`. Tujuan: Mengembalikan jumlah masukan operator (1 untuk NOT, 2 untuk lainnya).

Line 68:
Kode:     """Mengembalikan jumlah masukan operator (1 untuk NOT, 2 untuk lainnya).
Penjelasan: Bagian docstring `operator_arity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 69:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 70:
Kode:     Raises:
Penjelasan: Bagian docstring `operator_arity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 71:
Kode:         ValueError: jika nama operator tidak dikenal.
Penjelasan: Bagian docstring `operator_arity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 72:
Kode:     """
Penjelasan: Bagian docstring `operator_arity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 73:
Kode:     key = name.strip().upper()
Penjelasan: Menetapkan variabel `key` dengan nilai `name.strip().upper()`.

Line 74:
Kode:     if key == "NOT":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `key == "NOT"` bernilai True.

Line 75:
Kode:         return 1
Penjelasan: Mengembalikan hasil ekspresi `1` kepada pemanggil fungsi.

Line 76:
Kode:     if key in BINARY_OPERATORS:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `key in BINARY_OPERATORS` bernilai True.

Line 77:
Kode:         return 2
Penjelasan: Mengembalikan hasil ekspresi `2` kepada pemanggil fungsi.

Line 78:
Kode:     raise ValueError(f"Operator tidak dikenal: {name!r}")
Penjelasan: Melempar exception `ValueError(f"Operator tidak dikenal: {name!r}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Hubungan antarbaris (fungsi `operator_arity`, baris 67-78): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengembalikan jumlah masukan operator (1 untuk NOT, 2 untuk lainnya).

Line 79:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 80:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 81:
Kode: def evaluate_operator(name: str, *inputs: bool) -> bool:
Penjelasan: Mendefinisikan fungsi `evaluate_operator` dengan parameter: name: str, *inputs: bool dan tipe kembalian `bool`. Tujuan: Menjalankan operator berdasarkan nama.

Line 82:
Kode:     """Menjalankan operator berdasarkan nama.
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 83:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 84:
Kode:     Args:
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 85:
Kode:         name: nama operator (AND, OR, NOT, XOR, NAND, NOR).
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 86:
Kode:         *inputs: nilai bool; jumlahnya harus sesuai arity operator.
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 87:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 88:
Kode:     Raises:
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 89:
Kode:         ValueError: nama tidak dikenal atau jumlah masukan salah.
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 90:
Kode:     """
Penjelasan: Bagian docstring `evaluate_operator`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 91:
Kode:     key = name.strip().upper()
Penjelasan: Menetapkan variabel `key` dengan nilai `name.strip().upper()`.

Line 92:
Kode:     if len(inputs) != operator_arity(key):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `len(inputs) != operator_arity(key)` bernilai True.

Line 93:
Kode:         raise ValueError(f"Operator {key} membutuhkan {operator_arity(key)} masukan.")
Penjelasan: Melempar exception `ValueError(f"Operator {key} membutuhkan {operator_arity(key)} masukan.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 94:
Kode:     if key == "NOT":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `key == "NOT"` bernilai True.

Line 95:
Kode:         return boolean_not(inputs[0])
Penjelasan: Mengembalikan hasil ekspresi `boolean_not(inputs[0])` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator NOT dari boolean_operations.py.

Line 96:
Kode:     return BINARY_OPERATORS[key](inputs[0], inputs[1])
Penjelasan: Mengembalikan hasil ekspresi `BINARY_OPERATORS[key](inputs[0], inputs[1])` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `evaluate_operator`, baris 81-96): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menjalankan operator berdasarkan nama.

Line 97:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 98:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 99:
Kode: def reference_result(name: str, inputs: Tuple[bool, ...]) -> bool:
Penjelasan: Mendefinisikan fungsi `reference_result` dengan parameter: name: str, inputs: Tuple[bool, ...] dan tipe kembalian `bool`. Tujuan: Nilai referensi independen memakai aritmetika bilangan bulat 0/1.

Line 100:
Kode:     """Nilai referensi independen memakai aritmetika bilangan bulat 0/1.
Penjelasan: Bagian docstring `reference_result`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 101:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 102:
Kode:     Dipakai sebagai 'jawaban benar' pada validasi, sengaja TIDAK memakai
Penjelasan: Bagian docstring `reference_result`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 103:
Kode:     operator Python and/or/not agar validasi tidak membandingkan kode dengan dirinya sendiri.
Penjelasan: Bagian docstring `reference_result`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 104:
Kode:     """
Penjelasan: Bagian docstring `reference_result`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 105:
Kode:     key = name.strip().upper()
Penjelasan: Menetapkan variabel `key` dengan nilai `name.strip().upper()`.

Line 106:
Kode:     bits = [int(x) for x in inputs]
Penjelasan: Menetapkan variabel `bits` dengan nilai `[int(x) for x in inputs]`.

Line 107:
Kode:     if key == "NOT":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `key == "NOT"` bernilai True.

Line 108:
Kode:         return (1 - bits[0]) == 1
Penjelasan: Mengembalikan hasil ekspresi `(1 - bits[0]) == 1` kepada pemanggil fungsi.

Line 109:
Kode:     a, b = bits
Penjelasan: Menetapkan variabel `(a, b)` dengan nilai `bits`.

Line 110:
Kode:     table = {
Penjelasan: Menetapkan variabel `table` dengan nilai `{ "AND": a * b, "OR": min(1, a + b), "XOR": (a + b) % 2, "NAND": 1 - a * b, "NOR": 1 - min(1, a + b), }`.

Line 111:
Kode:         "AND": a * b,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 112:
Kode:         "OR": min(1, a + b),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 113:
Kode:         "XOR": (a + b) % 2,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 114:
Kode:         "NAND": 1 - a * b,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 115:
Kode:         "NOR": 1 - min(1, a + b),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 116:
Kode:     }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 110 (`table = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 117:
Kode:     return table[key] == 1
Penjelasan: Mengembalikan hasil ekspresi `table[key] == 1` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `reference_result`, baris 99-117): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Nilai referensi independen memakai aritmetika bilangan bulat 0/1.

Line 118:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 119:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 120:
Kode: def input_combinations(name: str) -> List[Tuple[bool, ...]]:
Penjelasan: Mendefinisikan fungsi `input_combinations` dengan parameter: name: str dan tipe kembalian `List[Tuple[bool, ...]]`. Tujuan: Seluruh kombinasi masukan operator, urut dari (False, ...) ke (True, ...).

Line 121:
Kode:     """Seluruh kombinasi masukan operator, urut dari (False, ...) ke (True, ...)."""
Penjelasan: Bagian docstring `input_combinations`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 122:
Kode:     return list(product([False, True], repeat=operator_arity(name)))
Penjelasan: Mengembalikan hasil ekspresi `list(product([False, True], repeat=operator_arity(name)))` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `input_combinations`, baris 120-122): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Seluruh kombinasi masukan operator, urut dari (False, ...) ke (True, ...).

Line 123:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 124:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 125:
Kode: def truth_table(name: str) -> List[Tuple[Tuple[bool, ...], bool]]:
Penjelasan: Mendefinisikan fungsi `truth_table` dengan parameter: name: str dan tipe kembalian `List[Tuple[Tuple[bool, ...], bool]]`. Tujuan: Tabel kebenaran operator: daftar pasangan (masukan, keluaran).

Line 126:
Kode:     """Tabel kebenaran operator: daftar pasangan (masukan, keluaran)."""
Penjelasan: Bagian docstring `truth_table`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 127:
Kode:     return [(inputs, evaluate_operator(name, *inputs)) for inputs in input_combinations(name)]
Penjelasan: Mengembalikan hasil ekspresi `[(inputs, evaluate_operator(name, *inputs)) for inputs in input_combinations(name)]` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `truth_table`, baris 125-127): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Tabel kebenaran operator: daftar pasangan (masukan, keluaran).

Line 128:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 129:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 130:
Kode: def format_truth_table(name: str) -> str:
Penjelasan: Mendefinisikan fungsi `format_truth_table` dengan parameter: name: str dan tipe kembalian `str`. Tujuan: Membuat teks tabel kebenaran (1 = TRUE, 0 = FALSE) untuk dicetak di terminal.

Line 131:
Kode:     """Membuat teks tabel kebenaran (1 = TRUE, 0 = FALSE) untuk dicetak di terminal."""
Penjelasan: Bagian docstring `format_truth_table`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 132:
Kode:     key = name.strip().upper()
Penjelasan: Menetapkan variabel `key` dengan nilai `name.strip().upper()`.

Line 133:
Kode:     heads = ["A"] if operator_arity(key) == 1 else ["A", "B"]
Penjelasan: Menetapkan variabel `heads` dengan nilai `["A"] if operator_arity(key) == 1 else ["A", "B"]`.

Line 134:
Kode:     lines = [" ".join(heads) + f" | {key}", "-" * (2 * len(heads) + 3 + len(key))]
Penjelasan: Menetapkan variabel `lines` dengan nilai `[" ".join(heads) + f" | {key}", "-" * (2 * len(heads) + 3 + len(key))]`.

Line 135:
Kode:     for inputs, output in truth_table(key):
Penjelasan: Perulangan for: variabel `(inputs, output)` mengambil tiap elemen dari `truth_table(key)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 136:
Kode:         lines.append(" ".join(str(int(x)) for x in inputs) + f" | {int(output)}")
Penjelasan: Memanggil `lines.append(" ".join(str(int(x)) for x in inputs) + f" | {int(output)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 137:
Kode:     return "\n".join(lines)
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `format_truth_table`, baris 130-137): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membuat teks tabel kebenaran (1 = TRUE, 0 = FALSE) untuk dicetak di terminal.

~~~~

## config.py

~~~~text
File: config.py

Line 1:
Kode: """Konfigurasi sistem: kategori, daftar perangkat, daya, dan batas penggunaan.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Memusatkan semua angka asumsi simulasi supaya mudah diubah tanpa menyentuh
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     logika. Nilai default dapat ditimpa oleh data/config.json. Semua daya dan
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     batas di sini adalah ASUMSI simulasi, bukan spesifikasi perangkat nyata.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: import json
Penjelasan: Mengimpor modul: json.

Line 10:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 11:
Kode: from pathlib import Path
Penjelasan: Mengimpor Path dari modul `pathlib`.

Line 12:
Kode: from typing import Any, Dict, List, Optional
Penjelasan: Mengimpor Any, Dict, List, Optional dari modul `typing`.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: BASE_DIR: Path = Path(__file__).resolve().parent
Penjelasan: Mendeklarasikan variabel `BASE_DIR` bertipe `Path` dengan nilai awal `Path(__file__).resolve().parent`.

Line 15:
Kode: CONFIG_PATH: Path = BASE_DIR / "data" / "config.json"
Penjelasan: Mendeklarasikan variabel `CONFIG_PATH` bertipe `Path` dengan nilai awal `BASE_DIR / "data" / "config.json"`.

Line 16:
Kode: CSV_PATH: Path = BASE_DIR / "data" / "research_results.csv"
Penjelasan: Mendeklarasikan variabel `CSV_PATH` bertipe `Path` dengan nilai awal `BASE_DIR / "data" / "research_results.csv"`.

Line 17:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 18:
Kode: CATEGORY_ESSENTIAL = "Essential"
Penjelasan: Menetapkan konstanta/variabel modul `CATEGORY_ESSENTIAL` dengan nilai `"Essential"`.

Line 19:
Kode: CATEGORY_CONDITIONAL = "Conditional"
Penjelasan: Menetapkan konstanta/variabel modul `CATEGORY_CONDITIONAL` dengan nilai `"Conditional"`.

Line 20:
Kode: CATEGORY_NON_ESSENTIAL = "Non-essential"
Penjelasan: Menetapkan konstanta/variabel modul `CATEGORY_NON_ESSENTIAL` dengan nilai `"Non-essential"`.

Line 21:
Kode: VALID_CATEGORIES = (CATEGORY_ESSENTIAL, CATEGORY_CONDITIONAL, CATEGORY_NON_ESSENTIAL)
Penjelasan: Menetapkan konstanta/variabel modul `VALID_CATEGORIES` dengan nilai `(CATEGORY_ESSENTIAL, CATEGORY_CONDITIONAL, CATEGORY_NON_ESSENTIAL)`.

Line 22:
Kode: VALID_CONDITIONS = (None, "lamp", "occupied")
Penjelasan: Menetapkan konstanta/variabel modul `VALID_CONDITIONS` dengan nilai `(None, "lamp", "occupied")`.

Line 23:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 26:
Kode: class UsageLimits:
Penjelasan: Mendefinisikan class `UsageLimits` dengan dekorator @dataclass(frozen=True). Tujuan: Batas penggunaan satu perangkat (None = tidak dibatasi).

Line 27:
Kode:     """Batas penggunaan satu perangkat (None = tidak dibatasi).
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     Attributes:
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 30:
Kode:         max_daily_minutes: batas DURASI total menit ON per hari.
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 31:
Kode:         max_daily_activations: batas FREKUENSI jumlah penyalaan per hari.
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 32:
Kode:         inactivity_timeout_minutes: batas menit tanpa aktivitas pengguna saat ON.
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 33:
Kode:     """
Penjelasan: Bagian docstring `UsageLimits`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 34:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 35:
Kode:     max_daily_minutes: Optional[int] = None
Penjelasan: Mendeklarasikan atribut class `max_daily_minutes` bertipe `Optional[int]` dengan nilai awal `None`.

Line 36:
Kode:     max_daily_activations: Optional[int] = None
Penjelasan: Mendeklarasikan atribut class `max_daily_activations` bertipe `Optional[int]` dengan nilai awal `None`.

Line 37:
Kode:     inactivity_timeout_minutes: Optional[int] = None
Penjelasan: Mendeklarasikan atribut class `inactivity_timeout_minutes` bertipe `Optional[int]` dengan nilai awal `None`.

Hubungan antarbaris (class `UsageLimits`, baris 26-37): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Batas penggunaan satu perangkat (None = tidak dibatasi).

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 40:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 41:
Kode: class DeviceSpec:
Penjelasan: Mendefinisikan class `DeviceSpec` dengan dekorator @dataclass(frozen=True). Tujuan: Spesifikasi statis perangkat.

Line 42:
Kode:     """Spesifikasi statis perangkat.
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode:     Attributes:
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 45:
Kode:         name: nama unik perangkat.
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 46:
Kode:         category: salah satu VALID_CATEGORIES.
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 47:
Kode:         power_w: daya asumsi dalam Watt (tidak negatif).
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 48:
Kode:         condition: kondisi operasi untuk Conditional ("lamp", "occupied", atau None).
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 49:
Kode:         limits: batas penggunaan (hanya dipakai kebijakan untuk Non-essential).
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 50:
Kode:     """
Penjelasan: Bagian docstring `DeviceSpec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode:     name: str
Penjelasan: Mendeklarasikan atribut class `name` bertipe `str`.

Line 53:
Kode:     category: str
Penjelasan: Mendeklarasikan atribut class `category` bertipe `str`.

Line 54:
Kode:     power_w: float
Penjelasan: Mendeklarasikan atribut class `power_w` bertipe `float`.

Line 55:
Kode:     condition: Optional[str] = None
Penjelasan: Mendeklarasikan atribut class `condition` bertipe `Optional[str]` dengan nilai awal `None`.

Line 56:
Kode:     limits: UsageLimits = UsageLimits()
Penjelasan: Mendeklarasikan atribut class `limits` bertipe `UsageLimits` dengan nilai awal `UsageLimits()`.

Hubungan antarbaris (class `DeviceSpec`, baris 41-56): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Spesifikasi statis perangkat.

Line 57:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 58:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 59:
Kode: @dataclass
Penjelasan: Dekorator `@dataclass`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 60:
Kode: class AppConfig:
Penjelasan: Mendefinisikan class `AppConfig` dengan dekorator @dataclass. Tujuan: Konfigurasi aplikasi: daftar perangkat dan saklar dua strategi hemat energi.

Line 61:
Kode:     """Konfigurasi aplikasi: daftar perangkat dan saklar dua strategi hemat energi."""
Penjelasan: Bagian docstring `AppConfig`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 62:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 63:
Kode:     devices: List[DeviceSpec]
Penjelasan: Mendeklarasikan atribut class `devices` bertipe `List[DeviceSpec]`.

Line 64:
Kode:     shutdown_enabled: bool = True
Penjelasan: Mendeklarasikan atribut class `shutdown_enabled` bertipe `bool` dengan nilai awal `True`.

Line 65:
Kode:     limits_enabled: bool = True
Penjelasan: Mendeklarasikan atribut class `limits_enabled` bertipe `bool` dengan nilai awal `True`.

Hubungan antarbaris (class `AppConfig`, baris 60-65): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Konfigurasi aplikasi: daftar perangkat dan saklar dua strategi hemat energi.

Line 66:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 67:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 68:
Kode: DEFAULT_DEVICES: List[DeviceSpec] = [
Penjelasan: Mendeklarasikan variabel `DEFAULT_DEVICES` bertipe `List[DeviceSpec]` dengan nilai awal `[ DeviceSpec("Refrigerator", CATEGORY_ESSENTIAL, 150.0), DeviceSpec("Main Lighting", CATEGORY_CONDITIONAL, ...`.

Line 69:
Kode:     DeviceSpec("Refrigerator", CATEGORY_ESSENTIAL, 150.0),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 70:
Kode:     DeviceSpec("Main Lighting", CATEGORY_CONDITIONAL, 12.0, condition="lamp"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 71:
Kode:     DeviceSpec("Fan", CATEGORY_CONDITIONAL, 45.0, condition="occupied"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 72:
Kode:     DeviceSpec("Television", CATEGORY_NON_ESSENTIAL, 80.0,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 73:
Kode:                limits=UsageLimits(240, 6, 120)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 74:
Kode:     DeviceSpec("Decorative Lighting", CATEGORY_NON_ESSENTIAL, 20.0,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 75:
Kode:                limits=UsageLimits(240, None, 60)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 76:
Kode: ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 68 (`DEFAULT_DEVICES: List[DeviceSpec] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 77:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 78:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 79:
Kode: def default_config() -> AppConfig:
Penjelasan: Mendefinisikan fungsi `default_config` dengan parameter: (tanpa parameter) dan tipe kembalian `AppConfig`. Tujuan: Mengembalikan konfigurasi default (salinan baru setiap dipanggil).

Line 80:
Kode:     """Mengembalikan konfigurasi default (salinan baru setiap dipanggil)."""
Penjelasan: Bagian docstring `default_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 81:
Kode:     return AppConfig(devices=list(DEFAULT_DEVICES))
Penjelasan: Mengembalikan hasil ekspresi `AppConfig(devices=list(DEFAULT_DEVICES))` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `default_config`, baris 79-81): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengembalikan konfigurasi default (salinan baru setiap dipanggil).

Line 82:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 83:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 84:
Kode: def validate_device_spec(spec: DeviceSpec) -> None:
Penjelasan: Mendefinisikan fungsi `validate_device_spec` dengan parameter: spec: DeviceSpec dan tipe kembalian `None`. Tujuan: Memeriksa satu spesifikasi perangkat.

Line 85:
Kode:     """Memeriksa satu spesifikasi perangkat.
Penjelasan: Bagian docstring `validate_device_spec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 86:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 87:
Kode:     Raises:
Penjelasan: Bagian docstring `validate_device_spec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 88:
Kode:         ValueError: nama kosong, kategori/kondisi tidak valid, daya negatif,
Penjelasan: Bagian docstring `validate_device_spec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 89:
Kode:             atau batas penggunaan bukan bilangan bulat positif.
Penjelasan: Bagian docstring `validate_device_spec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 90:
Kode:     """
Penjelasan: Bagian docstring `validate_device_spec`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 91:
Kode:     if not spec.name.strip():
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not spec.name.strip()` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 92:
Kode:         raise ValueError("Nama perangkat tidak boleh kosong.")
Penjelasan: Melempar exception `ValueError("Nama perangkat tidak boleh kosong.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 93:
Kode:     if spec.category not in VALID_CATEGORIES:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `spec.category not in VALID_CATEGORIES` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 94:
Kode:         raise ValueError(f"Kategori tidak valid untuk {spec.name}: {spec.category!r}")
Penjelasan: Melempar exception `ValueError(f"Kategori tidak valid untuk {spec.name}: {spec.category!r}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 95:
Kode:     if spec.condition not in VALID_CONDITIONS:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `spec.condition not in VALID_CONDITIONS` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 96:
Kode:         raise ValueError(f"Kondisi tidak valid untuk {spec.name}: {spec.condition!r}")
Penjelasan: Melempar exception `ValueError(f"Kondisi tidak valid untuk {spec.name}: {spec.condition!r}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 97:
Kode:     if spec.power_w < 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `spec.power_w < 0` bernilai True.

Line 98:
Kode:         raise ValueError(f"Daya {spec.name} tidak boleh negatif.")
Penjelasan: Melempar exception `ValueError(f"Daya {spec.name} tidak boleh negatif.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 99:
Kode:     for label, value in (("max_daily_minutes", spec.limits.max_daily_minutes),
Penjelasan: Perulangan for: variabel `(label, value)` mengambil tiap elemen dari `(("max_daily_minutes", spec.limits.max_daily_minutes), ("max_daily_activations", spec.limits.max_daily_acti...`, dan blok di bawahnya diulang untuk tiap elemen.

Line 100:
Kode:                          ("max_daily_activations", spec.limits.max_daily_activations),
Penjelasan: Lanjutan header yang dimulai pada baris 99: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 101:
Kode:                          ("inactivity_timeout_minutes", spec.limits.inactivity_timeout_minutes)):
Penjelasan: Lanjutan header yang dimulai pada baris 99: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 102:
Kode:         if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value <= 0):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value is not None and (isinstance(value, bool) or not isinstance(value, int) or value <= 0)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 103:
Kode:             raise ValueError(f"{label} untuk {spec.name} harus bilangan bulat positif atau null.")
Penjelasan: Melempar exception `ValueError(f"{label} untuk {spec.name} harus bilangan bulat positif atau null.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Hubungan antarbaris (fungsi `validate_device_spec`, baris 84-103): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memeriksa satu spesifikasi perangkat.

Line 104:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 105:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 106:
Kode: def validate_config(config: AppConfig) -> None:
Penjelasan: Mendefinisikan fungsi `validate_config` dengan parameter: config: AppConfig dan tipe kembalian `None`. Tujuan: Memeriksa seluruh konfigurasi (spesifikasi valid dan nama perangkat unik).

Line 107:
Kode:     """Memeriksa seluruh konfigurasi (spesifikasi valid dan nama perangkat unik)."""
Penjelasan: Bagian docstring `validate_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 108:
Kode:     names = [d.name.strip().lower() for d in config.devices]
Penjelasan: Menetapkan variabel `names` dengan nilai `[d.name.strip().lower() for d in config.devices]`.

Line 109:
Kode:     if len(names) != len(set(names)):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `len(names) != len(set(names))` bernilai True.

Line 110:
Kode:         raise ValueError("Nama perangkat harus unik.")
Penjelasan: Melempar exception `ValueError("Nama perangkat harus unik.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 111:
Kode:     for spec in config.devices:
Penjelasan: Perulangan for: variabel `spec` mengambil tiap elemen dari `config.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 112:
Kode:         validate_device_spec(spec)
Penjelasan: Memanggil `validate_device_spec(spec)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `validate_config`, baris 106-112): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memeriksa seluruh konfigurasi (spesifikasi valid dan nama perangkat unik).

Line 113:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 114:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 115:
Kode: def config_to_dict(config: AppConfig) -> Dict[str, Any]:
Penjelasan: Mendefinisikan fungsi `config_to_dict` dengan parameter: config: AppConfig dan tipe kembalian `Dict[str, Any]`. Tujuan: Mengubah AppConfig menjadi dict yang dapat disimpan sebagai JSON.

Line 116:
Kode:     """Mengubah AppConfig menjadi dict yang dapat disimpan sebagai JSON."""
Penjelasan: Bagian docstring `config_to_dict`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 117:
Kode:     return {
Penjelasan: Mengembalikan hasil ekspresi `{ "shutdown_enabled": config.shutdown_enabled, "limits_enabled": config.limits_enabled, "devices": [ { "nam...` kepada pemanggil fungsi.

Line 118:
Kode:         "shutdown_enabled": config.shutdown_enabled,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 119:
Kode:         "limits_enabled": config.limits_enabled,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 120:
Kode:         "devices": [
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 121:
Kode:             {
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 122:
Kode:                 "name": d.name, "category": d.category, "power_w": d.power_w,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 123:
Kode:                 "condition": d.condition,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 124:
Kode:                 "limits": {
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 125:
Kode:                     "max_daily_minutes": d.limits.max_daily_minutes,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 126:
Kode:                     "max_daily_activations": d.limits.max_daily_activations,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 127:
Kode:                     "inactivity_timeout_minutes": d.limits.inactivity_timeout_minutes,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 128:
Kode:                 },
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 129:
Kode:             }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 130:
Kode:             for d in config.devices
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 131:
Kode:         ],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 132:
Kode:     }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`return {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `config_to_dict`, baris 115-132): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah AppConfig menjadi dict yang dapat disimpan sebagai JSON.

Line 133:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 134:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 135:
Kode: def config_from_dict(data: Dict[str, Any]) -> AppConfig:
Penjelasan: Mendefinisikan fungsi `config_from_dict` dengan parameter: data: Dict[str, Any] dan tipe kembalian `AppConfig`. Tujuan: Membangun AppConfig dari dict JSON dan memvalidasinya.

Line 136:
Kode:     """Membangun AppConfig dari dict JSON dan memvalidasinya.
Penjelasan: Bagian docstring `config_from_dict`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 137:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 138:
Kode:     Raises:
Penjelasan: Bagian docstring `config_from_dict`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 139:
Kode:         ValueError: struktur atau nilai konfigurasi tidak valid.
Penjelasan: Bagian docstring `config_from_dict`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 140:
Kode:     """
Penjelasan: Bagian docstring `config_from_dict`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 141:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 142:
Kode:         devices = [
Penjelasan: Menetapkan variabel `devices` dengan nilai `[ DeviceSpec( name=str(item["name"]), category=str(item["category"]), power_w=float(item["power_w"]), condi...`.

Line 143:
Kode:             DeviceSpec(
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 144:
Kode:                 name=str(item["name"]), category=str(item["category"]),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 145:
Kode:                 power_w=float(item["power_w"]), condition=item.get("condition"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 146:
Kode:                 limits=UsageLimits(**item.get("limits", {})),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 147:
Kode:             )
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 148:
Kode:             for item in data["devices"]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 149:
Kode:         ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`devices = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 150:
Kode:         config = AppConfig(devices, bool(data.get("shutdown_enabled", True)),
Penjelasan: Menetapkan variabel `config` dengan nilai `AppConfig(devices, bool(data.get("shutdown_enabled", True)), bool(data.get("limits_enabled", True)))`.

Line 151:
Kode:                            bool(data.get("limits_enabled", True)))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 150 (`config = AppConfig(devices, bool(data.get("shutdown_enabl...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 152:
Kode:     except (KeyError, TypeError) as error:
Penjelasan: Penangkap kesalahan `except (KeyError, TypeError) as error:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 153:
Kode:         raise ValueError(f"Struktur konfigurasi tidak valid: {error}") from error
Penjelasan: Melempar exception `ValueError(f"Struktur konfigurasi tidak valid: {error}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 154:
Kode:     validate_config(config)
Penjelasan: Memanggil `validate_config(config)` (hasilnya tidak disimpan; yang penting efeknya).

Line 155:
Kode:     return config
Penjelasan: Mengembalikan hasil ekspresi `config` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `config_from_dict`, baris 135-155): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membangun AppConfig dari dict JSON dan memvalidasinya.

Line 156:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 157:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 158:
Kode: def load_config(path: Path = CONFIG_PATH) -> AppConfig:
Penjelasan: Mendefinisikan fungsi `load_config` dengan parameter: path: Path=CONFIG_PATH dan tipe kembalian `AppConfig`. Tujuan: Memuat konfigurasi dari JSON; jika file belum ada, memakai default.

Line 159:
Kode:     """Memuat konfigurasi dari JSON; jika file belum ada, memakai default.
Penjelasan: Bagian docstring `load_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 160:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 161:
Kode:     Raises:
Penjelasan: Bagian docstring `load_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 162:
Kode:         ValueError: file ada tetapi isinya bukan JSON/konfigurasi yang valid.
Penjelasan: Bagian docstring `load_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 163:
Kode:     """
Penjelasan: Bagian docstring `load_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 164:
Kode:     if not path.exists():
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not path.exists()` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 165:
Kode:         return default_config()
Penjelasan: Mengembalikan hasil ekspresi `default_config()` kepada pemanggil fungsi.

Line 166:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 167:
Kode:         data = json.loads(path.read_text(encoding="utf-8"))
Penjelasan: Menetapkan variabel `data` dengan nilai `json.loads(path.read_text(encoding="utf-8"))`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 168:
Kode:     except json.JSONDecodeError as error:
Penjelasan: Penangkap kesalahan `except json.JSONDecodeError as error:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 169:
Kode:         raise ValueError(f"File konfigurasi bukan JSON valid: {error}") from error
Penjelasan: Melempar exception `ValueError(f"File konfigurasi bukan JSON valid: {error}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 170:
Kode:     return config_from_dict(data)
Penjelasan: Mengembalikan hasil ekspresi `config_from_dict(data)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `load_config`, baris 158-170): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memuat konfigurasi dari JSON; jika file belum ada, memakai default.

Line 171:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 172:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 173:
Kode: def save_config(config: AppConfig, path: Path = CONFIG_PATH) -> None:
Penjelasan: Mendefinisikan fungsi `save_config` dengan parameter: config: AppConfig, path: Path=CONFIG_PATH dan tipe kembalian `None`. Tujuan: Menyimpan konfigurasi ke JSON setelah divalidasi.

Line 174:
Kode:     """Menyimpan konfigurasi ke JSON setelah divalidasi."""
Penjelasan: Bagian docstring `save_config`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 175:
Kode:     validate_config(config)
Penjelasan: Memanggil `validate_config(config)` (hasilnya tidak disimpan; yang penting efeknya).

Line 176:
Kode:     path.parent.mkdir(parents=True, exist_ok=True)
Penjelasan: Memanggil `path.parent.mkdir(parents=True, exist_ok=True)` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 177:
Kode:     path.write_text(json.dumps(config_to_dict(config), indent=2), encoding="utf-8")
Penjelasan: Memanggil `path.write_text(json.dumps(config_to_dict(config), indent=2), encoding="utf-8")` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Hubungan antarbaris (fungsi `save_config`, baris 173-177): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyimpan konfigurasi ke JSON setelah divalidasi.

~~~~

## sensors.py

~~~~text
File: sensors.py

Line 1:
Kode: """Simulasi status sensor dan diagnostik sensor.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menyimpan keadaan sensor/kondisi rumah sebagai nilai Boolean yang diubah
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     oleh pengguna (tanpa perangkat keras), serta menghitung tiga diagnostik
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     memakai XOR, NOR, dan NAND.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 10:
Kode: from typing import Optional
Penjelasan: Mengimpor Optional dari modul `typing`.

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: from boolean_operations import boolean_nand, boolean_nor, boolean_not, boolean_xor
Penjelasan: Mengimpor boolean_nand, boolean_nor, boolean_not, boolean_xor dari modul `boolean_operations`.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: TRUE_WORDS = {"1", "y", "yes", "ya", "on", "true", "t", "open", "detected", "dark", "gelap"}
Penjelasan: Menetapkan konstanta/variabel modul `TRUE_WORDS` dengan nilai `{"1", "y", "yes", "ya", "on", "true", "t", "open", "detected", "dark", "gelap"}`.

Line 15:
Kode: FALSE_WORDS = {"0", "n", "no", "tidak", "off", "false", "f", "closed", "close", "none",
Penjelasan: Menetapkan konstanta/variabel modul `FALSE_WORDS` dengan nilai `{"0", "n", "no", "tidak", "off", "false", "f", "closed", "close", "none", "light", "terang"}`.

Line 16:
Kode:                "light", "terang"}
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 15 (`FALSE_WORDS = {"0", "n", "no", "tidak", "off", "false", "...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 17:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 18:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 19:
Kode: @dataclass
Penjelasan: Dekorator `@dataclass`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 20:
Kode: class SensorState:
Penjelasan: Mendefinisikan class `SensorState` dengan dekorator @dataclass. Tujuan: Keadaan seluruh sensor dan kondisi rumah (semua bool).

Line 21:
Kode:     """Keadaan seluruh sensor dan kondisi rumah (semua bool).
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode:     Attributes:
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 24:
Kode:         security_mode: mode keamanan aktif.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 25:
Kode:         door_open: sensor pintu utama mendeteksi pintu terbuka.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 26:
Kode:         door_open_redundant: sensor pintu redundan (hanya untuk diagnostik XOR).
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 27:
Kode:         motion_detected: sensor gerak mendeteksi gerakan.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 28:
Kode:         motion_sensor_online: sensor gerak merespons uji diagnostik.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 29:
Kode:         occupied: rumah/ruangan ditempati.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 30:
Kode:         dark: ruangan gelap.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 31:
Kode:         energy_saving_mode: mode hemat energi aktif.
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 32:
Kode:     """
Penjelasan: Bagian docstring `SensorState`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 33:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 34:
Kode:     security_mode: bool = False
Penjelasan: Mendeklarasikan atribut class `security_mode` bertipe `bool` dengan nilai awal `False`.

Line 35:
Kode:     door_open: bool = False
Penjelasan: Mendeklarasikan atribut class `door_open` bertipe `bool` dengan nilai awal `False`.

Line 36:
Kode:     door_open_redundant: bool = False
Penjelasan: Mendeklarasikan atribut class `door_open_redundant` bertipe `bool` dengan nilai awal `False`.

Line 37:
Kode:     motion_detected: bool = False
Penjelasan: Mendeklarasikan atribut class `motion_detected` bertipe `bool` dengan nilai awal `False`.

Line 38:
Kode:     motion_sensor_online: bool = True
Penjelasan: Mendeklarasikan atribut class `motion_sensor_online` bertipe `bool` dengan nilai awal `True`.

Line 39:
Kode:     occupied: bool = True
Penjelasan: Mendeklarasikan atribut class `occupied` bertipe `bool` dengan nilai awal `True`.

Line 40:
Kode:     dark: bool = False
Penjelasan: Mendeklarasikan atribut class `dark` bertipe `bool` dengan nilai awal `False`.

Line 41:
Kode:     energy_saving_mode: bool = False
Penjelasan: Mendeklarasikan atribut class `energy_saving_mode` bertipe `bool` dengan nilai awal `False`.

Hubungan antarbaris (class `SensorState`, baris 20-41): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Keadaan seluruh sensor dan kondisi rumah (semua bool).

Line 42:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode: def parse_bool(text: str) -> Optional[bool]:
Penjelasan: Mendefinisikan fungsi `parse_bool` dengan parameter: text: str dan tipe kembalian `Optional[bool]`. Tujuan: Mengubah teks pengguna menjadi bool.

Line 45:
Kode:     """Mengubah teks pengguna menjadi bool.
Penjelasan: Bagian docstring `parse_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 46:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 47:
Kode:     Returns:
Penjelasan: Bagian docstring `parse_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 48:
Kode:         True/False bila dikenali, None bila tidak dikenali (pemanggil menampilkan
Penjelasan: Bagian docstring `parse_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 49:
Kode:         pesan kesalahan). Tidak melempar exception agar CLI tidak berhenti.
Penjelasan: Bagian docstring `parse_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 50:
Kode:     """
Penjelasan: Bagian docstring `parse_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 51:
Kode:     word = text.strip().lower()
Penjelasan: Menetapkan variabel `word` dengan nilai `text.strip().lower()`.

Line 52:
Kode:     if word in TRUE_WORDS:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `word in TRUE_WORDS` bernilai True.

Line 53:
Kode:         return True
Penjelasan: Mengembalikan hasil ekspresi `True` kepada pemanggil fungsi.

Line 54:
Kode:     if word in FALSE_WORDS:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `word in FALSE_WORDS` bernilai True.

Line 55:
Kode:         return False
Penjelasan: Mengembalikan hasil ekspresi `False` kepada pemanggil fungsi.

Line 56:
Kode:     return None
Penjelasan: Mengembalikan hasil ekspresi `None` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `parse_bool`, baris 44-56): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah teks pengguna menjadi bool.

Line 57:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 58:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 59:
Kode: def door_mismatch(state: SensorState) -> bool:
Penjelasan: Mendefinisikan fungsi `door_mismatch` dengan parameter: state: SensorState dan tipe kembalian `bool`. Tujuan: XOR: TRUE bila sensor pintu utama dan redundan memberi hasil BERBEDA.

Line 60:
Kode:     """XOR: TRUE bila sensor pintu utama dan redundan memberi hasil BERBEDA.
Penjelasan: Bagian docstring `door_mismatch`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 61:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 62:
Kode:     Ketidaksesuaian hanya tanda untuk diperiksa; tidak membuktikan sensor tertentu rusak.
Penjelasan: Bagian docstring `door_mismatch`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 63:
Kode:     """
Penjelasan: Bagian docstring `door_mismatch`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 64:
Kode:     return boolean_xor(state.door_open, state.door_open_redundant)
Penjelasan: Mengembalikan hasil ekspresi `boolean_xor(state.door_open, state.door_open_redundant)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator XOR dari boolean_operations.py.

Hubungan antarbaris (fungsi `door_mismatch`, baris 59-64): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: XOR: TRUE bila sensor pintu utama dan redundan memberi hasil BERBEDA.

Line 65:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 66:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 67:
Kode: def no_activity(state: SensorState) -> bool:
Penjelasan: Mendefinisikan fungsi `no_activity` dengan parameter: state: SensorState dan tipe kembalian `bool`. Tujuan: NOR: TRUE bila pintu tidak terbuka DAN tidak ada gerakan.

Line 68:
Kode:     """NOR: TRUE bila pintu tidak terbuka DAN tidak ada gerakan."""
Penjelasan: Bagian docstring `no_activity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 69:
Kode:     return boolean_nor(state.door_open, state.motion_detected)
Penjelasan: Mengembalikan hasil ekspresi `boolean_nor(state.door_open, state.motion_detected)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator NOR dari boolean_operations.py.

Hubungan antarbaris (fungsi `no_activity`, baris 67-69): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: NOR: TRUE bila pintu tidak terbuka DAN tidak ada gerakan.

Line 70:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 71:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 72:
Kode: def diagnostics_incomplete(state: SensorState) -> bool:
Penjelasan: Mendefinisikan fungsi `diagnostics_incomplete` dengan parameter: state: SensorState dan tipe kembalian `bool`. Tujuan: NAND: TRUE bila TIDAK SEMUA kondisi diagnostik terpenuhi.

Line 73:
Kode:     """NAND: TRUE bila TIDAK SEMUA kondisi diagnostik terpenuhi.
Penjelasan: Bagian docstring `diagnostics_incomplete`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 74:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 75:
Kode:     Kondisi diagnostik: kedua sensor pintu konsisten DAN sensor gerak online.
Penjelasan: Bagian docstring `diagnostics_incomplete`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 76:
Kode:     """
Penjelasan: Bagian docstring `diagnostics_incomplete`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 77:
Kode:     door_consistent = boolean_not(door_mismatch(state))
Penjelasan: Menetapkan variabel `door_consistent` dengan nilai `boolean_not(door_mismatch(state))`. Ekspresi Boolean: memakai operator NOT dari boolean_operations.py.

Line 78:
Kode:     return boolean_nand(door_consistent, state.motion_sensor_online)
Penjelasan: Mengembalikan hasil ekspresi `boolean_nand(door_consistent, state.motion_sensor_online)` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator NAND dari boolean_operations.py.

Hubungan antarbaris (fungsi `diagnostics_incomplete`, baris 72-78): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: NAND: TRUE bila TIDAK SEMUA kondisi diagnostik terpenuhi.

Line 79:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 80:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 81:
Kode: def describe_state(state: SensorState) -> str:
Penjelasan: Mendefinisikan fungsi `describe_state` dengan parameter: state: SensorState dan tipe kembalian `str`. Tujuan: Teks ringkas status sensor untuk ditampilkan di terminal.

Line 82:
Kode:     """Teks ringkas status sensor untuk ditampilkan di terminal."""
Penjelasan: Bagian docstring `describe_state`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 83:
Kode:     def onoff(value: bool, yes: str, no: str) -> str:
Penjelasan: Mendefinisikan fungsi `onoff` dengan parameter: value: bool, yes: str, no: str dan tipe kembalian `str`.

Line 84:
Kode:         return yes if value else no
Penjelasan: Mengembalikan hasil ekspresi `yes if value else no` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `onoff`, baris 83-84): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 85:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 86:
Kode:     return "\n".join([
Penjelasan: Mengembalikan hasil ekspresi `"\n".join([ f"Mode keamanan : {onoff(state.security_mode, 'ON', 'OFF')}", f"Sensor pintu utama : {onoff(sta...` kepada pemanggil fungsi.

Line 87:
Kode:         f"Mode keamanan        : {onoff(state.security_mode, 'ON', 'OFF')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 88:
Kode:         f"Sensor pintu utama   : {onoff(state.door_open, 'OPEN', 'CLOSED')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 89:
Kode:         f"Sensor pintu redundan: {onoff(state.door_open_redundant, 'OPEN', 'CLOSED')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 90:
Kode:         f"Sensor gerak         : {onoff(state.motion_detected, 'DETECTED', 'NOT DETECTED')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 91:
Kode:         f"Sensor gerak online  : {onoff(state.motion_sensor_online, 'YES', 'NO')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 92:
Kode:         f"Ruangan ditempati    : {onoff(state.occupied, 'YES', 'NO')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 93:
Kode:         f"Ruangan gelap        : {onoff(state.dark, 'YES', 'NO')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 94:
Kode:         f"Mode hemat energi    : {onoff(state.energy_saving_mode, 'ON', 'OFF')}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 95:
Kode:     ])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`return "\n".join([`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `describe_state`, baris 81-95): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Teks ringkas status sensor untuk ditampilkan di terminal.

~~~~

## security.py

~~~~text
File: security.py

Line 1:
Kode: """Logika sistem keamanan.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menghitung status alarm dari mode keamanan, sensor pintu, dan sensor gerak,
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     lalu menjelaskan alasannya dalam kalimat.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 7:
Kode: Rumus: alarm_active = security_mode AND (door_open OR motion_detected)
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: from boolean_operations import boolean_and, boolean_or
Penjelasan: Mengimpor boolean_and, boolean_or dari modul `boolean_operations`.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 15:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 16:
Kode: class SecurityResult:
Penjelasan: Mendefinisikan class `SecurityResult` dengan dekorator @dataclass(frozen=True). Tujuan: Hasil evaluasi keamanan.

Line 17:
Kode:     """Hasil evaluasi keamanan.
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 18:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 19:
Kode:     Attributes:
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 20:
Kode:         alarm_active: status alarm hasil rumus.
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 21:
Kode:         activity_detected: hasil (door_open OR motion_detected).
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 22:
Kode:         reason: penjelasan alasan alarm aktif/tidak aktif.
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 23:
Kode:     """
Penjelasan: Bagian docstring `SecurityResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode:     alarm_active: bool
Penjelasan: Mendeklarasikan atribut class `alarm_active` bertipe `bool`.

Line 26:
Kode:     activity_detected: bool
Penjelasan: Mendeklarasikan atribut class `activity_detected` bertipe `bool`.

Line 27:
Kode:     reason: str
Penjelasan: Mendeklarasikan atribut class `reason` bertipe `str`.

Hubungan antarbaris (class `SecurityResult`, baris 16-27): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Hasil evaluasi keamanan.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 30:
Kode: def evaluate_security(security_mode: bool, door_open: bool, motion_detected: bool) -> SecurityResult:
Penjelasan: Mendefinisikan fungsi `evaluate_security` dengan parameter: security_mode: bool, door_open: bool, motion_detected: bool dan tipe kembalian `SecurityResult`. Tujuan: Mengevaluasi alarm.

Line 31:
Kode:     """Mengevaluasi alarm.
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 32:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 33:
Kode:     Langkah: (1) OR sensor -> activity_detected; (2) AND dengan security_mode ->
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 34:
Kode:     alarm_active. Urutan ini menjamin mode OFF selalu mematikan alarm.
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode:     Returns:
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 37:
Kode:         SecurityResult berisi status alarm dan alasan.
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 38:
Kode:     """
Penjelasan: Bagian docstring `evaluate_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 39:
Kode:     activity = boolean_or(door_open, motion_detected)
Penjelasan: Menetapkan variabel `activity` dengan nilai `boolean_or(door_open, motion_detected)`. Ekspresi Boolean: memakai operator OR dari boolean_operations.py.

Line 40:
Kode:     alarm = boolean_and(security_mode, activity)
Penjelasan: Menetapkan variabel `alarm` dengan nilai `boolean_and(security_mode, activity)`. Ekspresi Boolean: memakai operator AND dari boolean_operations.py.

Line 41:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 42:
Kode:     triggers = []
Penjelasan: Menetapkan variabel `triggers` dengan nilai `[]`.

Line 43:
Kode:     if door_open:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `door_open` bernilai True.

Line 44:
Kode:         triggers.append("pintu terbuka")
Penjelasan: Memanggil `triggers.append("pintu terbuka")` (hasilnya tidak disimpan; yang penting efeknya).

Line 45:
Kode:     if motion_detected:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `motion_detected` bernilai True.

Line 46:
Kode:         triggers.append("gerakan terdeteksi")
Penjelasan: Memanggil `triggers.append("gerakan terdeteksi")` (hasilnya tidak disimpan; yang penting efeknya).

Line 47:
Kode:     trigger_text = " dan ".join(triggers)
Penjelasan: Menetapkan variabel `trigger_text` dengan nilai `" dan ".join(triggers)`.

Line 48:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 49:
Kode:     if not security_mode:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not security_mode` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 50:
Kode:         extra = f" (walau {trigger_text})" if activity else ""
Penjelasan: Menetapkan variabel `extra` dengan nilai `f" (walau {trigger_text})" if activity else ""`.

Line 51:
Kode:         reason = f"Alarm MATI: mode keamanan OFF{extra}, sehingga alarm tidak boleh aktif."
Penjelasan: Menetapkan variabel `reason` dengan nilai `f"Alarm MATI: mode keamanan OFF{extra}, sehingga alarm tidak boleh aktif."`.

Line 52:
Kode:     elif activity:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `activity` bernilai True.

Line 53:
Kode:         reason = f"Alarm AKTIF: mode keamanan ON dan {trigger_text}."
Penjelasan: Menetapkan variabel `reason` dengan nilai `f"Alarm AKTIF: mode keamanan ON dan {trigger_text}."`.

Line 54:
Kode:     else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 55:
Kode:         reason = "Alarm MATI: mode keamanan ON tetapi pintu tertutup dan tidak ada gerakan."
Penjelasan: Menetapkan variabel `reason` dengan nilai `"Alarm MATI: mode keamanan ON tetapi pintu tertutup dan tidak ada gerakan."`.

Line 56:
Kode:     return SecurityResult(alarm, activity, reason)
Penjelasan: Mengembalikan hasil ekspresi `SecurityResult(alarm, activity, reason)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `evaluate_security`, baris 30-56): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengevaluasi alarm.

~~~~

## lighting.py

~~~~text
File: lighting.py

Line 1:
Kode: """Otomatisasi lampu dan manual override.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menentukan status lampu dari tiga keadaan kontrol (AUTO, ON, OFF).
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     Kondisi otomatis memakai Boolean:  lamp_on = occupied AND dark
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     AUTO/ON/OFF adalah TIGA keadaan kontrol (bukan Boolean); Boolean dipakai
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode:     hanya untuk keputusan otomatis di dalam mode AUTO.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 11:
Kode: from enum import Enum
Penjelasan: Mengimpor Enum dari modul `enum`.

Line 12:
Kode: from typing import Optional
Penjelasan: Mengimpor Optional dari modul `typing`.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: from boolean_operations import boolean_and
Penjelasan: Mengimpor boolean_and dari modul `boolean_operations`.

Line 15:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode: class LightingMode(Enum):
Penjelasan: Mendefinisikan class `LightingMode` turunan Enum. Tujuan: Mode pengendalian lampu.

Line 18:
Kode:     """Mode pengendalian lampu."""
Penjelasan: Bagian docstring `LightingMode`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 19:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 20:
Kode:     AUTO = "AUTO"
Penjelasan: Menetapkan variabel `AUTO` dengan nilai `"AUTO"`.

Line 21:
Kode:     ON = "ON"
Penjelasan: Menetapkan variabel `ON` dengan nilai `"ON"`.

Line 22:
Kode:     OFF = "OFF"
Penjelasan: Menetapkan variabel `OFF` dengan nilai `"OFF"`.

Hubungan antarbaris (class `LightingMode`, baris 17-22): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mode pengendalian lampu.

Line 23:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 26:
Kode: class LightingResult:
Penjelasan: Mendefinisikan class `LightingResult` dengan dekorator @dataclass(frozen=True). Tujuan: Hasil evaluasi lampu.

Line 27:
Kode:     """Hasil evaluasi lampu.
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     Attributes:
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 30:
Kode:         lamp_on: keputusan akhir lampu setelah mempertimbangkan override.
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 31:
Kode:         auto_decision: hasil occupied AND dark (selalu dihitung, untuk perbandingan).
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 32:
Kode:         reason: penjelasan keputusan.
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 33:
Kode:     """
Penjelasan: Bagian docstring `LightingResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 34:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 35:
Kode:     lamp_on: bool
Penjelasan: Mendeklarasikan atribut class `lamp_on` bertipe `bool`.

Line 36:
Kode:     auto_decision: bool
Penjelasan: Mendeklarasikan atribut class `auto_decision` bertipe `bool`.

Line 37:
Kode:     reason: str
Penjelasan: Mendeklarasikan atribut class `reason` bertipe `str`.

Hubungan antarbaris (class `LightingResult`, baris 26-37): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Hasil evaluasi lampu.

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 40:
Kode: def parse_lighting_mode(text: str) -> Optional[LightingMode]:
Penjelasan: Mendefinisikan fungsi `parse_lighting_mode` dengan parameter: text: str dan tipe kembalian `Optional[LightingMode]`. Tujuan: Mengubah teks (AUTO/ON/OFF atau 1/2/3) menjadi LightingMode; None bila tidak valid.

Line 41:
Kode:     """Mengubah teks (AUTO/ON/OFF atau 1/2/3) menjadi LightingMode; None bila tidak valid."""
Penjelasan: Bagian docstring `parse_lighting_mode`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 42:
Kode:     word = text.strip().upper()
Penjelasan: Menetapkan variabel `word` dengan nilai `text.strip().upper()`.

Line 43:
Kode:     aliases = {"1": LightingMode.AUTO, "2": LightingMode.ON, "3": LightingMode.OFF}
Penjelasan: Menetapkan variabel `aliases` dengan nilai `{"1": LightingMode.AUTO, "2": LightingMode.ON, "3": LightingMode.OFF}`.

Line 44:
Kode:     if word in aliases:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `word in aliases` bernilai True.

Line 45:
Kode:         return aliases[word]
Penjelasan: Mengembalikan hasil ekspresi `aliases[word]` kepada pemanggil fungsi.

Line 46:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 47:
Kode:         return LightingMode(word)
Penjelasan: Mengembalikan hasil ekspresi `LightingMode(word)` kepada pemanggil fungsi.

Line 48:
Kode:     except ValueError:
Penjelasan: Penangkap kesalahan `except ValueError:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 49:
Kode:         return None
Penjelasan: Mengembalikan hasil ekspresi `None` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `parse_lighting_mode`, baris 40-49): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah teks (AUTO/ON/OFF atau 1/2/3) menjadi LightingMode; None bila tidak valid.

Line 50:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode: def evaluate_lighting(mode: LightingMode, occupied: bool, dark: bool) -> LightingResult:
Penjelasan: Mendefinisikan fungsi `evaluate_lighting` dengan parameter: mode: LightingMode, occupied: bool, dark: bool dan tipe kembalian `LightingResult`. Tujuan: Menentukan status lampu.

Line 53:
Kode:     """Menentukan status lampu.
Penjelasan: Bagian docstring `evaluate_lighting`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 54:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 55:
Kode:     Manual override (ON/OFF) berprioritas atas keputusan otomatis.
Penjelasan: Bagian docstring `evaluate_lighting`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 56:
Kode:     """
Penjelasan: Bagian docstring `evaluate_lighting`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 57:
Kode:     auto = boolean_and(occupied, dark)
Penjelasan: Menetapkan variabel `auto` dengan nilai `boolean_and(occupied, dark)`. Ekspresi Boolean: memakai operator AND dari boolean_operations.py.

Line 58:
Kode:     if mode is LightingMode.ON:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `mode is LightingMode.ON` bernilai True.

Line 59:
Kode:         return LightingResult(True, auto, "Lampu ON: mode ON memaksa lampu menyala (override manual).")
Penjelasan: Mengembalikan hasil ekspresi `LightingResult(True, auto, "Lampu ON: mode ON memaksa lampu menyala (override manual).")` kepada pemanggil fungsi.

Line 60:
Kode:     if mode is LightingMode.OFF:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `mode is LightingMode.OFF` bernilai True.

Line 61:
Kode:         return LightingResult(False, auto, "Lampu OFF: mode OFF memaksa lampu mati (override manual).")
Penjelasan: Mengembalikan hasil ekspresi `LightingResult(False, auto, "Lampu OFF: mode OFF memaksa lampu mati (override manual).")` kepada pemanggil fungsi.

Line 62:
Kode:     if auto:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `auto` bernilai True.

Line 63:
Kode:         return LightingResult(True, auto, "Lampu ON: mode AUTO, ruangan ditempati dan gelap.")
Penjelasan: Mengembalikan hasil ekspresi `LightingResult(True, auto, "Lampu ON: mode AUTO, ruangan ditempati dan gelap.")` kepada pemanggil fungsi.

Line 64:
Kode:     if not occupied and not dark:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not occupied and not dark` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 65:
Kode:         why = "ruangan tidak ditempati dan tidak gelap"
Penjelasan: Menetapkan variabel `why` dengan nilai `"ruangan tidak ditempati dan tidak gelap"`.

Line 66:
Kode:     elif not occupied:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `not occupied` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 67:
Kode:         why = "ruangan tidak ditempati"
Penjelasan: Menetapkan variabel `why` dengan nilai `"ruangan tidak ditempati"`.

Line 68:
Kode:     else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 69:
Kode:         why = "ruangan tidak gelap"
Penjelasan: Menetapkan variabel `why` dengan nilai `"ruangan tidak gelap"`.

Line 70:
Kode:     return LightingResult(False, auto, f"Lampu OFF: mode AUTO, {why}.")
Penjelasan: Mengembalikan hasil ekspresi `LightingResult(False, auto, f"Lampu OFF: mode AUTO, {why}.")` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `evaluate_lighting`, baris 52-70): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menentukan status lampu.

~~~~

## appliances.py

~~~~text
File: appliances.py

Line 1:
Kode: """Pengelolaan perangkat rumah (status, hitungan waktu simulasi).
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menyimpan keadaan tiap perangkat (ON/OFF, menit pemakaian, jumlah aktivasi,
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     menit tidak aktif) dan menyediakan operasi dasar. File ini TIDAK memutuskan
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     boleh/tidaknya perangkat menyala; keputusan itu milik energy_manager.py
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode:     (separation of concerns).
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 11:
Kode: from typing import List, Sequence
Penjelasan: Mengimpor List, Sequence dari modul `typing`.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: from config import DeviceSpec
Penjelasan: Mengimpor DeviceSpec dari modul `config`.

Line 14:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 15:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 16:
Kode: @dataclass
Penjelasan: Dekorator `@dataclass`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 17:
Kode: class Appliance:
Penjelasan: Mendefinisikan class `Appliance` dengan dekorator @dataclass. Tujuan: Keadaan satu perangkat.

Line 18:
Kode:     """Keadaan satu perangkat.
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 19:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 20:
Kode:     Attributes:
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 21:
Kode:         spec: spesifikasi statis perangkat.
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 22:
Kode:         is_on: perangkat sedang menyala.
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 23:
Kode:         minutes_today: total menit ON pada hari simulasi ini.
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 24:
Kode:         activations_today: berapa kali perangkat dinyalakan hari ini.
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 25:
Kode:         idle_minutes: menit sejak aktivitas pengguna terakhir (hanya bertambah saat ON).
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 26:
Kode:     """
Penjelasan: Bagian docstring `Appliance`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 27:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 28:
Kode:     spec: DeviceSpec
Penjelasan: Mendeklarasikan atribut class `spec` bertipe `DeviceSpec`.

Line 29:
Kode:     is_on: bool = False
Penjelasan: Mendeklarasikan atribut class `is_on` bertipe `bool` dengan nilai awal `False`.

Line 30:
Kode:     minutes_today: int = 0
Penjelasan: Mendeklarasikan atribut class `minutes_today` bertipe `int` dengan nilai awal `0`.

Line 31:
Kode:     activations_today: int = 0
Penjelasan: Mendeklarasikan atribut class `activations_today` bertipe `int` dengan nilai awal `0`.

Line 32:
Kode:     idle_minutes: int = 0
Penjelasan: Mendeklarasikan atribut class `idle_minutes` bertipe `int` dengan nilai awal `0`.

Hubungan antarbaris (class `Appliance`, baris 17-32): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Keadaan satu perangkat.

Line 33:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 34:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 35:
Kode: class ApplianceManager:
Penjelasan: Mendefinisikan class `ApplianceManager`. Tujuan: Kumpulan perangkat dan operasi dasarnya.

Line 36:
Kode:     """Kumpulan perangkat dan operasi dasarnya."""
Penjelasan: Bagian docstring `ApplianceManager`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 37:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 38:
Kode:     def __init__(self, specs: Sequence[DeviceSpec]) -> None:
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, specs: Sequence[DeviceSpec] dan tipe kembalian `None`. Tujuan: Membuat perangkat dari spesifikasi; semua awalnya OFF.

Line 39:
Kode:         """Membuat perangkat dari spesifikasi; semua awalnya OFF.
Penjelasan: Bagian docstring `__init__`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 40:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 41:
Kode:         Raises:
Penjelasan: Bagian docstring `__init__`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 42:
Kode:             ValueError: bila nama perangkat tidak unik.
Penjelasan: Bagian docstring `__init__`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 43:
Kode:         """
Penjelasan: Bagian docstring `__init__`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 44:
Kode:         names = [s.name.lower() for s in specs]
Penjelasan: Menetapkan variabel `names` dengan nilai `[s.name.lower() for s in specs]`.

Line 45:
Kode:         if len(names) != len(set(names)):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `len(names) != len(set(names))` bernilai True.

Line 46:
Kode:             raise ValueError("Nama perangkat harus unik.")
Penjelasan: Melempar exception `ValueError("Nama perangkat harus unik.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 47:
Kode:         self.devices: List[Appliance] = [Appliance(spec) for spec in specs]
Penjelasan: Mendeklarasikan variabel `self.devices` bertipe `List[Appliance]` dengan nilai awal `[Appliance(spec) for spec in specs]`.

Hubungan antarbaris (fungsi `__init__`, baris 38-47): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membuat perangkat dari spesifikasi; semua awalnya OFF.

Line 48:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 49:
Kode:     def find(self, key: str) -> Appliance:
Penjelasan: Mendefinisikan fungsi `find` dengan parameter: self, key: str dan tipe kembalian `Appliance`. Tujuan: Mencari perangkat berdasarkan nomor urut (mulai 1) atau nama (tak peka huruf besar).

Line 50:
Kode:         """Mencari perangkat berdasarkan nomor urut (mulai 1) atau nama (tak peka huruf besar).
Penjelasan: Bagian docstring `find`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode:         Raises:
Penjelasan: Bagian docstring `find`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 53:
Kode:             ValueError: bila tidak ditemukan.
Penjelasan: Bagian docstring `find`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 54:
Kode:         """
Penjelasan: Bagian docstring `find`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 55:
Kode:         text = key.strip()
Penjelasan: Menetapkan variabel `text` dengan nilai `key.strip()`.

Line 56:
Kode:         if text.isdigit():
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `text.isdigit()` bernilai True.

Line 57:
Kode:             index = int(text) - 1
Penjelasan: Menetapkan variabel `index` dengan nilai `int(text) - 1`.

Line 58:
Kode:             if 0 <= index < len(self.devices):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `0 <= index < len(self.devices)` bernilai True.

Line 59:
Kode:                 return self.devices[index]
Penjelasan: Mengembalikan hasil ekspresi `self.devices[index]` kepada pemanggil fungsi.

Line 60:
Kode:         for device in self.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 61:
Kode:             if device.spec.name.lower() == text.lower():
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.name.lower() == text.lower()` bernilai True.

Line 62:
Kode:                 return device
Penjelasan: Mengembalikan hasil ekspresi `device` kepada pemanggil fungsi.

Line 63:
Kode:         raise ValueError(f"Perangkat tidak ditemukan: {key!r}")
Penjelasan: Melempar exception `ValueError(f"Perangkat tidak ditemukan: {key!r}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Hubungan antarbaris (fungsi `find`, baris 49-63): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mencari perangkat berdasarkan nomor urut (mulai 1) atau nama (tak peka huruf besar).

Line 64:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 65:
Kode:     def turn_on(self, key: str) -> bool:
Penjelasan: Mendefinisikan fungsi `turn_on` dengan parameter: self, key: str dan tipe kembalian `bool`. Tujuan: Menyalakan perangkat (operasi mentah, tanpa cek kebijakan).

Line 66:
Kode:         """Menyalakan perangkat (operasi mentah, tanpa cek kebijakan).
Penjelasan: Bagian docstring `turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 67:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 68:
Kode:         Returns:
Penjelasan: Bagian docstring `turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 69:
Kode:             True bila status berubah dari OFF ke ON. Penyalaan menambah
Penjelasan: Bagian docstring `turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 70:
Kode:             activations_today dan mereset idle_minutes (dianggap aktivitas baru).
Penjelasan: Bagian docstring `turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 71:
Kode:         """
Penjelasan: Bagian docstring `turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 72:
Kode:         device = self.find(key)
Penjelasan: Menetapkan variabel `device` dengan nilai `self.find(key)`.

Line 73:
Kode:         if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 74:
Kode:             return False
Penjelasan: Mengembalikan hasil ekspresi `False` kepada pemanggil fungsi.

Line 75:
Kode:         device.is_on = True
Penjelasan: Menetapkan variabel `device.is_on` dengan nilai `True`.

Line 76:
Kode:         device.activations_today += 1
Penjelasan: Memperbarui `device.activations_today` dengan operasi `Add` terhadap `1`.

Line 77:
Kode:         device.idle_minutes = 0
Penjelasan: Menetapkan variabel `device.idle_minutes` dengan nilai `0`.

Line 78:
Kode:         return True
Penjelasan: Mengembalikan hasil ekspresi `True` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `turn_on`, baris 65-78): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyalakan perangkat (operasi mentah, tanpa cek kebijakan).

Line 79:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 80:
Kode:     def turn_off(self, key: str) -> bool:
Penjelasan: Mendefinisikan fungsi `turn_off` dengan parameter: self, key: str dan tipe kembalian `bool`. Tujuan: Mematikan perangkat (operasi mentah). Returns True bila status berubah.

Line 81:
Kode:         """Mematikan perangkat (operasi mentah). Returns True bila status berubah."""
Penjelasan: Bagian docstring `turn_off`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 82:
Kode:         device = self.find(key)
Penjelasan: Menetapkan variabel `device` dengan nilai `self.find(key)`.

Line 83:
Kode:         if not device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not device.is_on` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 84:
Kode:             return False
Penjelasan: Mengembalikan hasil ekspresi `False` kepada pemanggil fungsi.

Line 85:
Kode:         device.is_on = False
Penjelasan: Menetapkan variabel `device.is_on` dengan nilai `False`.

Line 86:
Kode:         return True
Penjelasan: Mengembalikan hasil ekspresi `True` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `turn_off`, baris 80-86): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mematikan perangkat (operasi mentah). Returns True bila status berubah.

Line 87:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 88:
Kode:     def touch(self, key: str) -> None:
Penjelasan: Mendefinisikan fungsi `touch` dengan parameter: self, key: str dan tipe kembalian `None`. Tujuan: Mencatat aktivitas pengguna pada perangkat (mereset idle_minutes).

Line 89:
Kode:         """Mencatat aktivitas pengguna pada perangkat (mereset idle_minutes)."""
Penjelasan: Bagian docstring `touch`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 90:
Kode:         self.find(key).idle_minutes = 0
Penjelasan: Menetapkan variabel `self.find(key).idle_minutes` dengan nilai `0`.

Hubungan antarbaris (fungsi `touch`, baris 88-90): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mencatat aktivitas pengguna pada perangkat (mereset idle_minutes).

Line 91:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 92:
Kode:     def advance_minutes(self, minutes: int) -> None:
Penjelasan: Mendefinisikan fungsi `advance_minutes` dengan parameter: self, minutes: int dan tipe kembalian `None`. Tujuan: Memajukan waktu simulasi; perangkat ON menambah menit pakai dan menit tidak aktif.

Line 93:
Kode:         """Memajukan waktu simulasi; perangkat ON menambah menit pakai dan menit tidak aktif.
Penjelasan: Bagian docstring `advance_minutes`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 94:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 95:
Kode:         Raises:
Penjelasan: Bagian docstring `advance_minutes`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 96:
Kode:             ValueError: bila minutes bukan bilangan bulat tidak negatif.
Penjelasan: Bagian docstring `advance_minutes`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 97:
Kode:         """
Penjelasan: Bagian docstring `advance_minutes`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 98:
Kode:         if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 99:
Kode:             raise ValueError("Menit harus bilangan bulat tidak negatif.")
Penjelasan: Melempar exception `ValueError("Menit harus bilangan bulat tidak negatif.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 100:
Kode:         for device in self.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 101:
Kode:             if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 102:
Kode:                 device.minutes_today += minutes
Penjelasan: Memperbarui `device.minutes_today` dengan operasi `Add` terhadap `minutes`.

Line 103:
Kode:                 device.idle_minutes += minutes
Penjelasan: Memperbarui `device.idle_minutes` dengan operasi `Add` terhadap `minutes`.

Hubungan antarbaris (fungsi `advance_minutes`, baris 92-103): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memajukan waktu simulasi; perangkat ON menambah menit pakai dan menit tidak aktif.

Line 104:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 105:
Kode:     def reset_day(self) -> None:
Penjelasan: Mendefinisikan fungsi `reset_day` dengan parameter: self dan tipe kembalian `None`. Tujuan: Memulai hari simulasi baru: semua penghitung harian di-nol-kan (status ON/OFF tetap).

Line 106:
Kode:         """Memulai hari simulasi baru: semua penghitung harian di-nol-kan (status ON/OFF tetap)."""
Penjelasan: Bagian docstring `reset_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 107:
Kode:         for device in self.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 108:
Kode:             device.minutes_today = 0
Penjelasan: Menetapkan variabel `device.minutes_today` dengan nilai `0`.

Line 109:
Kode:             device.activations_today = 0
Penjelasan: Menetapkan variabel `device.activations_today` dengan nilai `0`.

Line 110:
Kode:             device.idle_minutes = 0
Penjelasan: Menetapkan variabel `device.idle_minutes` dengan nilai `0`.

Hubungan antarbaris (fungsi `reset_day`, baris 105-110): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memulai hari simulasi baru: semua penghitung harian di-nol-kan (status ON/OFF tetap).

~~~~

## energy_manager.py

~~~~text
File: energy_manager.py

Line 1:
Kode: """Kebijakan hemat energi dan perhitungan konsumsi.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menentukan apakah suatu perangkat boleh beroperasi (dengan alasan), serta
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     menghitung energi (kWh). Mengimplementasikan dua strategi:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 7:
Kode:     Strategy 1 (Non-essential Shutdown):
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode:         nonessential_allowed = occupied AND NOT energy_saving_mode
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode:     Strategy 2 (Usage-based Restriction), semua hasil numerik dikonversi ke Boolean:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 10:
Kode:         duration_limit_reached  = minutes_today >= max_daily_minutes
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 11:
Kode:         frequency_limit_reached = activations_today >= max_daily_activations
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 12:
Kode:         inactivity_exceeded     = idle_minutes >= inactivity_timeout_minutes
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 13:
Kode:         usage_blocked = duration OR frequency OR inactivity
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 14:
Kode:     Non-essential boleh ON = nonessential_allowed AND NOT usage_blocked
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 15:
Kode:     Essential tidak pernah dibatasi; Conditional mengikuti kondisinya sendiri.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode:     Energi: kWh = Daya (W) x Waktu (jam) / 1000
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 18:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 19:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 20:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 21:
Kode: from typing import List, Optional, Tuple
Penjelasan: Mengimpor List, Optional, Tuple dari modul `typing`.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode: from appliances import Appliance, ApplianceManager
Penjelasan: Mengimpor Appliance, ApplianceManager dari modul `appliances`.

Line 24:
Kode: from boolean_operations import boolean_and, boolean_not, boolean_or
Penjelasan: Mengimpor boolean_and, boolean_not, boolean_or dari modul `boolean_operations`.

Line 25:
Kode: from config import CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL
Penjelasan: Mengimpor CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL dari modul `config`.

Line 26:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 27:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 28:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 29:
Kode: class Context:
Penjelasan: Mendefinisikan class `Context` dengan dekorator @dataclass(frozen=True). Tujuan: Kondisi rumah saat keputusan dibuat (semua bool).

Line 30:
Kode:     """Kondisi rumah saat keputusan dibuat (semua bool)."""
Penjelasan: Bagian docstring `Context`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 31:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 32:
Kode:     occupied: bool
Penjelasan: Mendeklarasikan atribut class `occupied` bertipe `bool`.

Line 33:
Kode:     energy_saving_mode: bool
Penjelasan: Mendeklarasikan atribut class `energy_saving_mode` bertipe `bool`.

Line 34:
Kode:     lamp_on: bool
Penjelasan: Mendeklarasikan atribut class `lamp_on` bertipe `bool`.

Hubungan antarbaris (class `Context`, baris 29-34): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Kondisi rumah saat keputusan dibuat (semua bool).

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 37:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 38:
Kode: class Decision:
Penjelasan: Mendefinisikan class `Decision` dengan dekorator @dataclass(frozen=True). Tujuan: Keputusan kebijakan: allowed + alasan dalam kalimat.

Line 39:
Kode:     """Keputusan kebijakan: allowed + alasan dalam kalimat."""
Penjelasan: Bagian docstring `Decision`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 40:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 41:
Kode:     allowed: bool
Penjelasan: Mendeklarasikan atribut class `allowed` bertipe `bool`.

Line 42:
Kode:     reason: str
Penjelasan: Mendeklarasikan atribut class `reason` bertipe `str`.

Hubungan antarbaris (class `Decision`, baris 38-42): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Keputusan kebijakan: allowed + alasan dalam kalimat.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 45:
Kode: @dataclass
Penjelasan: Dekorator `@dataclass`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 46:
Kode: class EnergyPolicy:
Penjelasan: Mendefinisikan class `EnergyPolicy` dengan dekorator @dataclass. Tujuan: Saklar strategi: shutdown_enabled (Strategy 1), limits_enabled (Strategy 2).

Line 47:
Kode:     """Saklar strategi: shutdown_enabled (Strategy 1), limits_enabled (Strategy 2)."""
Penjelasan: Bagian docstring `EnergyPolicy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 48:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 49:
Kode:     shutdown_enabled: bool = True
Penjelasan: Mendeklarasikan atribut class `shutdown_enabled` bertipe `bool` dengan nilai awal `True`.

Line 50:
Kode:     limits_enabled: bool = True
Penjelasan: Mendeklarasikan atribut class `limits_enabled` bertipe `bool` dengan nilai awal `True`.

Hubungan antarbaris (class `EnergyPolicy`, baris 46-50): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Saklar strategi: shutdown_enabled (Strategy 1), limits_enabled (Strategy 2).

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 53:
Kode: def nonessential_allowed(context: Context, policy: EnergyPolicy) -> bool:
Penjelasan: Mendefinisikan fungsi `nonessential_allowed` dengan parameter: context: Context, policy: EnergyPolicy dan tipe kembalian `bool`. Tujuan: Strategy 1: occupied AND NOT energy_saving_mode (selalu TRUE bila strategi dimatikan).

Line 54:
Kode:     """Strategy 1: occupied AND NOT energy_saving_mode (selalu TRUE bila strategi dimatikan)."""
Penjelasan: Bagian docstring `nonessential_allowed`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 55:
Kode:     if not policy.shutdown_enabled:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not policy.shutdown_enabled` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 56:
Kode:         return True
Penjelasan: Mengembalikan hasil ekspresi `True` kepada pemanggil fungsi.

Line 57:
Kode:     return boolean_and(context.occupied, boolean_not(context.energy_saving_mode))
Penjelasan: Mengembalikan hasil ekspresi `boolean_and(context.occupied, boolean_not(context.energy_saving_mode))` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator AND, NOT dari boolean_operations.py.

Hubungan antarbaris (fungsi `nonessential_allowed`, baris 53-57): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Strategy 1: occupied AND NOT energy_saving_mode (selalu TRUE bila strategi dimatikan).

Line 58:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 59:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 60:
Kode: def condition_met(condition: Optional[str], context: Context) -> bool:
Penjelasan: Mendefinisikan fungsi `condition_met` dengan parameter: condition: Optional[str], context: Context dan tipe kembalian `bool`. Tujuan: Memeriksa kondisi operasi perangkat Conditional ("lamp", "occupied", atau None).

Line 61:
Kode:     """Memeriksa kondisi operasi perangkat Conditional ("lamp", "occupied", atau None).
Penjelasan: Bagian docstring `condition_met`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 62:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 63:
Kode:     Raises:
Penjelasan: Bagian docstring `condition_met`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 64:
Kode:         ValueError: kondisi tidak dikenal.
Penjelasan: Bagian docstring `condition_met`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 65:
Kode:     """
Penjelasan: Bagian docstring `condition_met`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 66:
Kode:     if condition is None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `condition is None` bernilai True.

Line 67:
Kode:         return True
Penjelasan: Mengembalikan hasil ekspresi `True` kepada pemanggil fungsi.

Line 68:
Kode:     if condition == "lamp":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `condition == "lamp"` bernilai True.

Line 69:
Kode:         return context.lamp_on
Penjelasan: Mengembalikan hasil ekspresi `context.lamp_on` kepada pemanggil fungsi.

Line 70:
Kode:     if condition == "occupied":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `condition == "occupied"` bernilai True.

Line 71:
Kode:         return context.occupied
Penjelasan: Mengembalikan hasil ekspresi `context.occupied` kepada pemanggil fungsi.

Line 72:
Kode:     raise ValueError(f"Kondisi tidak dikenal: {condition!r}")
Penjelasan: Melempar exception `ValueError(f"Kondisi tidak dikenal: {condition!r}")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Hubungan antarbaris (fungsi `condition_met`, baris 60-72): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memeriksa kondisi operasi perangkat Conditional ("lamp", "occupied", atau None).

Line 73:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 74:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 75:
Kode: def usage_flags(device: Appliance, activation: bool) -> Tuple[bool, bool, bool]:
Penjelasan: Mendefinisikan fungsi `usage_flags` dengan parameter: device: Appliance, activation: bool dan tipe kembalian `Tuple[bool, bool, bool]`. Tujuan: Mengubah data numerik pemakaian menjadi tiga Boolean (durasi, frekuensi, inaktivitas).

Line 76:
Kode:     """Mengubah data numerik pemakaian menjadi tiga Boolean (durasi, frekuensi, inaktivitas).
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 77:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 78:
Kode:     Args:
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 79:
Kode:         device: perangkat yang dievaluasi.
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 80:
Kode:         activation: TRUE bila evaluasi untuk PERMINTAAN menyalakan, FALSE bila perangkat sedang ON.
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 81:
Kode:             Frekuensi hanya memblokir permintaan aktivasi baru; inaktivitas hanya relevan saat ON.
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 82:
Kode:     """
Penjelasan: Bagian docstring `usage_flags`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 83:
Kode:     limits = device.spec.limits
Penjelasan: Menetapkan variabel `limits` dengan nilai `device.spec.limits`.

Line 84:
Kode:     duration = (limits.max_daily_minutes is not None
Penjelasan: Menetapkan variabel `duration` dengan nilai `limits.max_daily_minutes is not None and device.minutes_today >= limits.max_daily_minutes`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 85:
Kode:                 and device.minutes_today >= limits.max_daily_minutes)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 84 (`duration = (limits.max_daily_minutes is not None`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 86:
Kode:     frequency = (activation and limits.max_daily_activations is not None
Penjelasan: Menetapkan variabel `frequency` dengan nilai `activation and limits.max_daily_activations is not None and device.activations_today >= limits.max_daily_ac...`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 87:
Kode:                  and device.activations_today >= limits.max_daily_activations)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 86 (`frequency = (activation and limits.max_daily_activations ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 88:
Kode:     inactivity = ((not activation) and limits.inactivity_timeout_minutes is not None
Penjelasan: Menetapkan variabel `inactivity` dengan nilai `(not activation) and limits.inactivity_timeout_minutes is not None and device.idle_minutes >= limits.inacti...`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 89:
Kode:                   and device.idle_minutes >= limits.inactivity_timeout_minutes)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 88 (`inactivity = ((not activation) and limits.inactivity_time...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 90:
Kode:     return duration, frequency, inactivity
Penjelasan: Mengembalikan hasil ekspresi `duration, frequency, inactivity` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `usage_flags`, baris 75-90): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah data numerik pemakaian menjadi tiga Boolean (durasi, frekuensi, inaktivitas).

Line 91:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 92:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 93:
Kode: def evaluate_device(device: Appliance, context: Context, policy: EnergyPolicy,
Penjelasan: Mendefinisikan fungsi `evaluate_device` dengan parameter: device: Appliance, context: Context, policy: EnergyPolicy, activation: bool dan tipe kembalian `Decision`. Tujuan: Memutuskan apakah perangkat boleh beroperasi, beserta alasannya.

Line 94:
Kode:                     activation: bool) -> Decision:
Penjelasan: Lanjutan header yang dimulai pada baris 93: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 95:
Kode:     """Memutuskan apakah perangkat boleh beroperasi, beserta alasannya."""
Penjelasan: Bagian docstring `evaluate_device`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 96:
Kode:     category = device.spec.category
Penjelasan: Menetapkan variabel `category` dengan nilai `device.spec.category`.

Line 97:
Kode:     if category == CATEGORY_ESSENTIAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `category == CATEGORY_ESSENTIAL` bernilai True.

Line 98:
Kode:         return Decision(True, "Diizinkan: perangkat esensial dikecualikan dari kebijakan hemat energi.")
Penjelasan: Mengembalikan hasil ekspresi `Decision(True, "Diizinkan: perangkat esensial dikecualikan dari kebijakan hemat energi.")` kepada pemanggil fungsi.

Line 99:
Kode:     if category == CATEGORY_CONDITIONAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `category == CATEGORY_CONDITIONAL` bernilai True.

Line 100:
Kode:         if condition_met(device.spec.condition, context):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `condition_met(device.spec.condition, context)` bernilai True.

Line 101:
Kode:             return Decision(True, f"Diizinkan: kondisi '{device.spec.condition}' terpenuhi.")
Penjelasan: Mengembalikan hasil ekspresi `Decision(True, f"Diizinkan: kondisi '{device.spec.condition}' terpenuhi.")` kepada pemanggil fungsi.

Line 102:
Kode:         return Decision(False, f"Tidak diizinkan: kondisi '{device.spec.condition}' tidak terpenuhi.")
Penjelasan: Mengembalikan hasil ekspresi `Decision(False, f"Tidak diizinkan: kondisi '{device.spec.condition}' tidak terpenuhi.")` kepada pemanggil fungsi.

Line 103:
Kode:     if not nonessential_allowed(context, policy):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not nonessential_allowed(context, policy)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 104:
Kode:         return Decision(False, "Tidak diizinkan (Strategy 1): "
Penjelasan: Mengembalikan hasil ekspresi `Decision(False, "Tidak diizinkan (Strategy 1): " f"occupied={context.occupied}, energy_saving_mode={context...` kepada pemanggil fungsi.

Line 105:
Kode:                         f"occupied={context.occupied}, energy_saving_mode={context.energy_saving_mode}.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 104 (`return Decision(False, "Tidak diizinkan (Strategy 1): "`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 106:
Kode:     if policy.limits_enabled:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `policy.limits_enabled` bernilai True.

Line 107:
Kode:         duration, frequency, inactivity = usage_flags(device, activation)
Penjelasan: Menetapkan variabel `(duration, frequency, inactivity)` dengan nilai `usage_flags(device, activation)`.

Line 108:
Kode:         if boolean_or(boolean_or(duration, frequency), inactivity):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `boolean_or(boolean_or(duration, frequency), inactivity)` bernilai True. Ekspresi Boolean: memakai operator OR dari boolean_operations.py.

Line 109:
Kode:             parts = []
Penjelasan: Menetapkan variabel `parts` dengan nilai `[]`.

Line 110:
Kode:             if duration:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `duration` bernilai True.

Line 111:
Kode:                 parts.append("batas durasi harian tercapai")
Penjelasan: Memanggil `parts.append("batas durasi harian tercapai")` (hasilnya tidak disimpan; yang penting efeknya).

Line 112:
Kode:             if frequency:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `frequency` bernilai True.

Line 113:
Kode:                 parts.append("batas frekuensi aktivasi tercapai")
Penjelasan: Memanggil `parts.append("batas frekuensi aktivasi tercapai")` (hasilnya tidak disimpan; yang penting efeknya).

Line 114:
Kode:             if inactivity:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `inactivity` bernilai True.

Line 115:
Kode:                 parts.append("inactivity timeout terlampaui")
Penjelasan: Memanggil `parts.append("inactivity timeout terlampaui")` (hasilnya tidak disimpan; yang penting efeknya).

Line 116:
Kode:             return Decision(False, "Tidak diizinkan (Strategy 2): " + ", ".join(parts) + ".")
Penjelasan: Mengembalikan hasil ekspresi `Decision(False, "Tidak diizinkan (Strategy 2): " + ", ".join(parts) + ".")` kepada pemanggil fungsi.

Line 117:
Kode:     return Decision(True, "Diizinkan: lolos Strategy 1 dan Strategy 2.")
Penjelasan: Mengembalikan hasil ekspresi `Decision(True, "Diizinkan: lolos Strategy 1 dan Strategy 2.")` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `evaluate_device`, baris 93-117): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memutuskan apakah perangkat boleh beroperasi, beserta alasannya.

Line 118:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 119:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 120:
Kode: def enforce_policy(manager: ApplianceManager, context: Context, policy: EnergyPolicy) -> List[str]:
Penjelasan: Mendefinisikan fungsi `enforce_policy` dengan parameter: manager: ApplianceManager, context: Context, policy: EnergyPolicy dan tipe kembalian `List[str]`. Tujuan: Mematikan perangkat ON yang tidak lagi diizinkan.

Line 121:
Kode:     """Mematikan perangkat ON yang tidak lagi diizinkan.
Penjelasan: Bagian docstring `enforce_policy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 122:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 123:
Kode:     Returns:
Penjelasan: Bagian docstring `enforce_policy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 124:
Kode:         Daftar pesan untuk setiap perangkat yang dimatikan (Essential tidak pernah termasuk).
Penjelasan: Bagian docstring `enforce_policy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 125:
Kode:     """
Penjelasan: Bagian docstring `enforce_policy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 126:
Kode:     messages: List[str] = []
Penjelasan: Mendeklarasikan variabel `messages` bertipe `List[str]` dengan nilai awal `[]`.

Line 127:
Kode:     for device in manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 128:
Kode:         if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 129:
Kode:             decision = evaluate_device(device, context, policy, activation=False)
Penjelasan: Menetapkan variabel `decision` dengan nilai `evaluate_device(device, context, policy, activation=False)`.

Line 130:
Kode:             if not decision.allowed:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not decision.allowed` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 131:
Kode:                 manager.turn_off(device.spec.name)
Penjelasan: Memanggil `manager.turn_off(device.spec.name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 132:
Kode:                 messages.append(f"{device.spec.name} dimatikan. {decision.reason}")
Penjelasan: Memanggil `messages.append(f"{device.spec.name} dimatikan. {decision.reason}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 133:
Kode:     return messages
Penjelasan: Mengembalikan hasil ekspresi `messages` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `enforce_policy`, baris 120-133): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mematikan perangkat ON yang tidak lagi diizinkan.

Line 134:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 135:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 136:
Kode: def request_turn_on(manager: ApplianceManager, key: str, context: Context,
Penjelasan: Mendefinisikan fungsi `request_turn_on` dengan parameter: manager: ApplianceManager, key: str, context: Context, policy: EnergyPolicy dan tipe kembalian `Decision`. Tujuan: Meminta menyalakan perangkat; hanya menyala bila kebijakan mengizinkan.

Line 137:
Kode:                     policy: EnergyPolicy) -> Decision:
Penjelasan: Lanjutan header yang dimulai pada baris 136: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 138:
Kode:     """Meminta menyalakan perangkat; hanya menyala bila kebijakan mengizinkan."""
Penjelasan: Bagian docstring `request_turn_on`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 139:
Kode:     device = manager.find(key)
Penjelasan: Menetapkan variabel `device` dengan nilai `manager.find(key)`.

Line 140:
Kode:     if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 141:
Kode:         return Decision(True, "Perangkat sudah menyala.")
Penjelasan: Mengembalikan hasil ekspresi `Decision(True, "Perangkat sudah menyala.")` kepada pemanggil fungsi.

Line 142:
Kode:     decision = evaluate_device(device, context, policy, activation=True)
Penjelasan: Menetapkan variabel `decision` dengan nilai `evaluate_device(device, context, policy, activation=True)`.

Line 143:
Kode:     if decision.allowed:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `decision.allowed` bernilai True.

Line 144:
Kode:         manager.turn_on(device.spec.name)
Penjelasan: Memanggil `manager.turn_on(device.spec.name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 145:
Kode:     return decision
Penjelasan: Mengembalikan hasil ekspresi `decision` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `request_turn_on`, baris 136-145): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Meminta menyalakan perangkat; hanya menyala bila kebijakan mengizinkan.

Line 146:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 147:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 148:
Kode: def energy_kwh(power_w: float, hours: float) -> float:
Penjelasan: Mendefinisikan fungsi `energy_kwh` dengan parameter: power_w: float, hours: float dan tipe kembalian `float`. Tujuan: Energi (kWh) = Daya (W) x Waktu (jam) / 1000.

Line 149:
Kode:     """Energi (kWh) = Daya (W) x Waktu (jam) / 1000.
Penjelasan: Bagian docstring `energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 150:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 151:
Kode:     Raises:
Penjelasan: Bagian docstring `energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 152:
Kode:         ValueError: daya atau jam negatif.
Penjelasan: Bagian docstring `energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 153:
Kode:     """
Penjelasan: Bagian docstring `energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 154:
Kode:     if power_w < 0 or hours < 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `power_w < 0 or hours < 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 155:
Kode:         raise ValueError("Daya dan waktu tidak boleh negatif.")
Penjelasan: Melempar exception `ValueError("Daya dan waktu tidak boleh negatif.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 156:
Kode:     return power_w * hours / 1000.0
Penjelasan: Mengembalikan hasil ekspresi `power_w * hours / 1000.0` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `energy_kwh`, baris 148-156): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Energi (kWh) = Daya (W) x Waktu (jam) / 1000.

Line 157:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 158:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 159:
Kode: def device_energy_kwh(device: Appliance) -> float:
Penjelasan: Mendefinisikan fungsi `device_energy_kwh` dengan parameter: device: Appliance dan tipe kembalian `float`. Tujuan: Energi hari simulasi satu perangkat; perangkat yang tidak pernah ON bernilai 0.

Line 160:
Kode:     """Energi hari simulasi satu perangkat; perangkat yang tidak pernah ON bernilai 0."""
Penjelasan: Bagian docstring `device_energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 161:
Kode:     return energy_kwh(device.spec.power_w, device.minutes_today / 60.0)
Penjelasan: Mengembalikan hasil ekspresi `energy_kwh(device.spec.power_w, device.minutes_today / 60.0)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `device_energy_kwh`, baris 159-161): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Energi hari simulasi satu perangkat; perangkat yang tidak pernah ON bernilai 0.

Line 162:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 163:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 164:
Kode: def total_energy_kwh(manager: ApplianceManager) -> float:
Penjelasan: Mendefinisikan fungsi `total_energy_kwh` dengan parameter: manager: ApplianceManager dan tipe kembalian `float`. Tujuan: Total energi seluruh perangkat, termasuk perangkat esensial.

Line 165:
Kode:     """Total energi seluruh perangkat, termasuk perangkat esensial."""
Penjelasan: Bagian docstring `total_energy_kwh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 166:
Kode:     return sum(device_energy_kwh(d) for d in manager.devices)
Penjelasan: Mengembalikan hasil ekspresi `sum(device_energy_kwh(d) for d in manager.devices)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `total_energy_kwh`, baris 164-166): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Total energi seluruh perangkat, termasuk perangkat esensial.

Line 167:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 168:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 169:
Kode: def compute_savings(baseline_kwh: float, scenario_kwh: float) -> Tuple[float, float]:
Penjelasan: Mendefinisikan fungsi `compute_savings` dengan parameter: baseline_kwh: float, scenario_kwh: float dan tipe kembalian `Tuple[float, float]`. Tujuan: Penghematan (kWh) dan persentasenya terhadap baseline.

Line 170:
Kode:     """Penghematan (kWh) dan persentasenya terhadap baseline.
Penjelasan: Bagian docstring `compute_savings`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 171:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 172:
Kode:     Raises:
Penjelasan: Bagian docstring `compute_savings`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 173:
Kode:         ValueError: bila skenario memakai energi LEBIH BESAR dari baseline (indikasi logika salah),
Penjelasan: Bagian docstring `compute_savings`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 174:
Kode:             atau nilai negatif.
Penjelasan: Bagian docstring `compute_savings`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 175:
Kode:     """
Penjelasan: Bagian docstring `compute_savings`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 176:
Kode:     if baseline_kwh < 0 or scenario_kwh < 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `baseline_kwh < 0 or scenario_kwh < 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 177:
Kode:         raise ValueError("Energi tidak boleh negatif.")
Penjelasan: Melempar exception `ValueError("Energi tidak boleh negatif.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 178:
Kode:     if scenario_kwh > baseline_kwh + 1e-9:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `scenario_kwh > baseline_kwh + 1e-9` bernilai True.

Line 179:
Kode:         raise ValueError("Skenario otomatis memakai energi lebih besar dari baseline.")
Penjelasan: Melempar exception `ValueError("Skenario otomatis memakai energi lebih besar dari baseline.")` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 180:
Kode:     saving = baseline_kwh - scenario_kwh
Penjelasan: Menetapkan variabel `saving` dengan nilai `baseline_kwh - scenario_kwh`.

Line 181:
Kode:     percent = 0.0 if baseline_kwh == 0 else saving / baseline_kwh * 100.0
Penjelasan: Menetapkan variabel `percent` dengan nilai `0.0 if baseline_kwh == 0 else saving / baseline_kwh * 100.0`.

Line 182:
Kode:     return saving, percent
Penjelasan: Mengembalikan hasil ekspresi `saving, percent` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `compute_savings`, baris 169-182): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Penghematan (kWh) dan persentasenya terhadap baseline.

Line 183:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 184:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 185:
Kode: def percent_change(baseline_kwh: float, scenario_kwh: float) -> float:
Penjelasan: Mendefinisikan fungsi `percent_change` dengan parameter: baseline_kwh: float, scenario_kwh: float dan tipe kembalian `float`. Tujuan: Persentase perubahan konsumsi: (skenario - baseline) / baseline x 100 (negatif = lebih hemat).

Line 186:
Kode:     """Persentase perubahan konsumsi: (skenario - baseline) / baseline x 100 (negatif = lebih hemat)."""
Penjelasan: Bagian docstring `percent_change`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 187:
Kode:     if baseline_kwh == 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `baseline_kwh == 0` bernilai True.

Line 188:
Kode:         return 0.0
Penjelasan: Mengembalikan hasil ekspresi `0.0` kepada pemanggil fungsi.

Line 189:
Kode:     return (scenario_kwh - baseline_kwh) / baseline_kwh * 100.0
Penjelasan: Mengembalikan hasil ekspresi `(scenario_kwh - baseline_kwh) / baseline_kwh * 100.0` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `percent_change`, baris 185-189): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Persentase perubahan konsumsi: (skenario - baseline) / baseline x 100 (negatif = lebih hemat).

~~~~

## research.py

~~~~text
File: research.py

Line 1:
Kode: """Mini research: tiga eksperimen dan penyimpanan CSV.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Experiment 1: validasi enam operator Boolean terhadap referensi aritmetika 0/1.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     Experiment 2: delapan kombinasi skenario keamanan.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     Experiment 3: simulasi energi sehari (1440 menit) pada tiga skenario.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: DATA ASUMSI  : daya perangkat, batas penggunaan (config.py) dan profil jam di bawah.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 9:
Kode: INPUT SIMULASI: profil hunian, gelap, dan kebiasaan pengguna per jam (konstanta di bawah).
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 10:
Kode: HASIL PENGUJIAN: hanya nilai yang dihasilkan fungsi di file ini saat dijalankan.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 11:
Kode: Semua hasil energi adalah SIMULASI, bukan pengukuran listrik nyata.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 12:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: import csv
Penjelasan: Mengimpor modul: csv.

Line 15:
Kode: from dataclasses import dataclass
Penjelasan: Mengimpor dataclass dari modul `dataclasses`.

Line 16:
Kode: from itertools import product
Penjelasan: Mengimpor product dari modul `itertools`.

Line 17:
Kode: from pathlib import Path
Penjelasan: Mengimpor Path dari modul `pathlib`.

Line 18:
Kode: from typing import Dict, List, Optional, Set, Tuple
Penjelasan: Mengimpor Dict, List, Optional, Set, Tuple dari modul `typing`.

Line 19:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 20:
Kode: from appliances import ApplianceManager
Penjelasan: Mengimpor ApplianceManager dari modul `appliances`.

Line 21:
Kode: from boolean_operations import OPERATOR_NAMES, evaluate_operator, input_combinations, reference_result
Penjelasan: Mengimpor OPERATOR_NAMES, evaluate_operator, input_combinations, reference_result dari modul `boolean_operations`.

Line 22:
Kode: from config import CATEGORY_NON_ESSENTIAL, CSV_PATH, AppConfig, default_config
Penjelasan: Mengimpor CATEGORY_NON_ESSENTIAL, CSV_PATH, AppConfig, default_config dari modul `config`.

Line 23:
Kode: from energy_manager import (Context, EnergyPolicy, compute_savings, device_energy_kwh,
Penjelasan: Mengimpor Context, EnergyPolicy, compute_savings, device_energy_kwh, enforce_policy, percent_change, request_turn_on, total_energy_kwh dari modul `energy_manager`.

Line 24:
Kode:                             enforce_policy, percent_change, request_turn_on, total_energy_kwh)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`from energy_manager import (Context, EnergyPolicy, comput...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 25:
Kode: from lighting import LightingMode, evaluate_lighting
Penjelasan: Mengimpor LightingMode, evaluate_lighting dari modul `lighting`.

Line 26:
Kode: from security import evaluate_security
Penjelasan: Mengimpor evaluate_security dari modul `security`.

Line 27:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 28:
Kode: MINUTES_PER_DAY = 1440
Penjelasan: Menetapkan konstanta/variabel modul `MINUTES_PER_DAY` dengan nilai `1440`.

Line 29:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 30:
Kode: # --- INPUT SIMULASI (asumsi profil satu hari) ---
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 31:
Kode: OCCUPIED_HOURS: Set[int] = set(range(0, 8)) | set(range(18, 24))   # rumah kosong jam 08-17
Penjelasan: Mendeklarasikan variabel `OCCUPIED_HOURS` bertipe `Set[int]` dengan nilai awal `set(range(0, 8)) | set(range(18, 24))`.

Line 32:
Kode: DARK_HOURS: Set[int] = set(range(0, 6)) | set(range(18, 24))       # gelap jam 18-05
Penjelasan: Mendeklarasikan variabel `DARK_HOURS` bertipe `Set[int]` dengan nilai awal `set(range(0, 6)) | set(range(18, 24))`.

Line 33:
Kode: ECO_HOURS: Set[int] = set(range(0, 6))                              # mode hemat aktif jam 00-05
Penjelasan: Mendeklarasikan variabel `ECO_HOURS` bertipe `Set[int]` dengan nilai awal `set(range(0, 6))`.

Line 34:
Kode: USER_WANTS_HOURS: Dict[str, Set[int]] = {                           # kebiasaan tanpa otomatisasi
Penjelasan: Mendeklarasikan variabel `USER_WANTS_HOURS` bertipe `Dict[str, Set[int]]` dengan nilai awal `{ # kebiasaan tanpa otomatisasi "Refrigerator": set(range(0, 24)), "Main Lighting": set(range(17, 24)) | se...`.

Line 35:
Kode:     "Refrigerator": set(range(0, 24)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 36:
Kode:     "Main Lighting": set(range(17, 24)) | set(range(0, 8)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 37:
Kode:     "Fan": set(range(10, 24)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 38:
Kode:     "Television": set(range(12, 24)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 39:
Kode:     "Decorative Lighting": set(range(17, 24)) | set(range(0, 3)),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 40:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 34 (`USER_WANTS_HOURS: Dict[str, Set[int]] = { # kebiasaan tan...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 41:
Kode: INTERACTION_INTERVAL_MINUTES: Dict[str, int] = {"Television": 30}   # pengguna menyentuh TV tiap 30 menit
Penjelasan: Mendeklarasikan variabel `INTERACTION_INTERVAL_MINUTES` bertipe `Dict[str, int]` dengan nilai awal `{"Television": 30}`.

Line 42:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 43:
Kode: # Ekspektasi manual untuk Experiment 2: (security_mode, door_open, motion_detected) -> alarm.
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 44:
Kode: EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {
Penjelasan: Mendeklarasikan variabel `EXPECTED_ALARM` bertipe `Dict[Tuple[bool, bool, bool], bool]` dengan nilai awal `{ (False, False, False): False, (False, False, True): False, (False, True, False): False, (False, True, Tru...`.

Line 45:
Kode:     (False, False, False): False, (False, False, True): False,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 44 (`EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 46:
Kode:     (False, True, False): False, (False, True, True): False,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 44 (`EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 47:
Kode:     (True, False, False): False, (True, False, True): True,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 44 (`EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 48:
Kode:     (True, True, False): True, (True, True, True): True,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 44 (`EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 49:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 44 (`EXPECTED_ALARM: Dict[Tuple[bool, bool, bool], bool] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 50:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 53:
Kode: class Scenario:
Penjelasan: Mendefinisikan class `Scenario` dengan dekorator @dataclass(frozen=True). Tujuan: Pengaturan satu skenario energi (automation, shutdown, limits, saving).

Line 54:
Kode:     """Pengaturan satu skenario energi (automation, shutdown, limits, saving)."""
Penjelasan: Bagian docstring `Scenario`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 55:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 56:
Kode:     name: str
Penjelasan: Mendeklarasikan atribut class `name` bertipe `str`.

Line 57:
Kode:     automation: bool
Penjelasan: Mendeklarasikan atribut class `automation` bertipe `bool`.

Line 58:
Kode:     shutdown: bool
Penjelasan: Mendeklarasikan atribut class `shutdown` bertipe `bool`.

Line 59:
Kode:     limits: bool
Penjelasan: Mendeklarasikan atribut class `limits` bertipe `bool`.

Line 60:
Kode:     saving: bool
Penjelasan: Mendeklarasikan atribut class `saving` bertipe `bool`.

Hubungan antarbaris (class `Scenario`, baris 53-60): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Pengaturan satu skenario energi (automation, shutdown, limits, saving).

Line 61:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 62:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 63:
Kode: SCENARIOS: Tuple[Scenario, ...] = (
Penjelasan: Mendeklarasikan variabel `SCENARIOS` bertipe `Tuple[Scenario, ...]` dengan nilai awal `( Scenario("A_tanpa_otomatisasi", False, False, False, False), Scenario("B_otomatisasi", True, True, False,...`.

Line 64:
Kode:     Scenario("A_tanpa_otomatisasi", False, False, False, False),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 63 (`SCENARIOS: Tuple[Scenario, ...] = (`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 65:
Kode:     Scenario("B_otomatisasi", True, True, False, False),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 63 (`SCENARIOS: Tuple[Scenario, ...] = (`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 66:
Kode:     Scenario("C_otomatisasi_hemat_dan_batas", True, True, True, True),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 63 (`SCENARIOS: Tuple[Scenario, ...] = (`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 67:
Kode: )
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 63 (`SCENARIOS: Tuple[Scenario, ...] = (`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 68:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 69:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 70:
Kode: @dataclass(frozen=True)
Penjelasan: Dekorator `@dataclass(frozen=True)`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 71:
Kode: class ScenarioResult:
Penjelasan: Mendefinisikan class `ScenarioResult` dengan dekorator @dataclass(frozen=True). Tujuan: Hasil simulasi satu skenario: baris per perangkat (nama, menit ON, kWh) dan total kWh.

Line 72:
Kode:     """Hasil simulasi satu skenario: baris per perangkat (nama, menit ON, kWh) dan total kWh."""
Penjelasan: Bagian docstring `ScenarioResult`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 73:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 74:
Kode:     scenario: Scenario
Penjelasan: Mendeklarasikan atribut class `scenario` bertipe `Scenario`.

Line 75:
Kode:     rows: Tuple[Tuple[str, int, float], ...]
Penjelasan: Mendeklarasikan atribut class `rows` bertipe `Tuple[Tuple[str, int, float], ...]`.

Line 76:
Kode:     total_kwh: float
Penjelasan: Mendeklarasikan atribut class `total_kwh` bertipe `float`.

Hubungan antarbaris (class `ScenarioResult`, baris 71-76): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Hasil simulasi satu skenario: baris per perangkat (nama, menit ON, kWh) dan total kWh.

Line 77:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 78:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 79:
Kode: def run_experiment_1() -> List[Tuple[str, int, int, float]]:
Penjelasan: Mendefinisikan fungsi `run_experiment_1` dengan parameter: (tanpa parameter) dan tipe kembalian `List[Tuple[str, int, int, float]]`. Tujuan: Validasi Boolean. Returns daftar (operator, total, benar, akurasi%).

Line 80:
Kode:     """Validasi Boolean. Returns daftar (operator, total, benar, akurasi%)."""
Penjelasan: Bagian docstring `run_experiment_1`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 81:
Kode:     results = []
Penjelasan: Menetapkan variabel `results` dengan nilai `[]`.

Line 82:
Kode:     for name in OPERATOR_NAMES:
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `OPERATOR_NAMES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 83:
Kode:         total = correct = 0
Penjelasan: Menetapkan variabel `total, correct` dengan nilai `0`.

Line 84:
Kode:         for inputs in input_combinations(name):
Penjelasan: Perulangan for: variabel `inputs` mengambil tiap elemen dari `input_combinations(name)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 85:
Kode:             total += 1
Penjelasan: Memperbarui `total` dengan operasi `Add` terhadap `1`.

Line 86:
Kode:             if evaluate_operator(name, *inputs) == reference_result(name, inputs):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `evaluate_operator(name, *inputs) == reference_result(name, inputs)` bernilai True.

Line 87:
Kode:                 correct += 1
Penjelasan: Memperbarui `correct` dengan operasi `Add` terhadap `1`.

Line 88:
Kode:         results.append((name, total, correct, correct / total * 100.0))
Penjelasan: Memanggil `results.append((name, total, correct, correct / total * 100.0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 89:
Kode:     return results
Penjelasan: Mengembalikan hasil ekspresi `results` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `run_experiment_1`, baris 79-89): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Validasi Boolean. Returns daftar (operator, total, benar, akurasi%).

Line 90:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 91:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 92:
Kode: def run_experiment_2() -> List[Tuple[bool, bool, bool, bool, bool]]:
Penjelasan: Mendefinisikan fungsi `run_experiment_2` dengan parameter: (tanpa parameter) dan tipe kembalian `List[Tuple[bool, bool, bool, bool, bool]]`. Tujuan: Uji 8 kombinasi keamanan. Returns (mode, door, motion, ekspektasi, aktual).

Line 93:
Kode:     """Uji 8 kombinasi keamanan. Returns (mode, door, motion, ekspektasi, aktual)."""
Penjelasan: Bagian docstring `run_experiment_2`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 94:
Kode:     rows = []
Penjelasan: Menetapkan variabel `rows` dengan nilai `[]`.

Line 95:
Kode:     for mode, door, motion in product([False, True], repeat=3):
Penjelasan: Perulangan for: variabel `(mode, door, motion)` mengambil tiap elemen dari `product([False, True], repeat=3)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 96:
Kode:         actual = evaluate_security(mode, door, motion).alarm_active
Penjelasan: Menetapkan variabel `actual` dengan nilai `evaluate_security(mode, door, motion).alarm_active`.

Line 97:
Kode:         rows.append((mode, door, motion, EXPECTED_ALARM[(mode, door, motion)], actual))
Penjelasan: Memanggil `rows.append((mode, door, motion, EXPECTED_ALARM[(mode, door, motion)], actual))` (hasilnya tidak disimpan; yang penting efeknya).

Line 98:
Kode:     return rows
Penjelasan: Mengembalikan hasil ekspresi `rows` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `run_experiment_2`, baris 92-98): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Uji 8 kombinasi keamanan. Returns (mode, door, motion, ekspektasi, aktual).

Line 99:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 100:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 101:
Kode: def simulate_day(scenario: Scenario, config: Optional[AppConfig] = None) -> ScenarioResult:
Penjelasan: Mendefinisikan fungsi `simulate_day` dengan parameter: scenario: Scenario, config: Optional[AppConfig]=None dan tipe kembalian `ScenarioResult`. Tujuan: Mensimulasikan satu hari menit demi menit memakai logika sistem yang sebenarnya.

Line 102:
Kode:     """Mensimulasikan satu hari menit demi menit memakai logika sistem yang sebenarnya.
Penjelasan: Bagian docstring `simulate_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 103:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 104:
Kode:     Skenario A: perangkat ON mengikuti kebiasaan pengguna tanpa kebijakan.
Penjelasan: Bagian docstring `simulate_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 105:
Kode:     Skenario B/C: permintaan penyalaan melewati request_turn_on dan enforce_policy.
Penjelasan: Bagian docstring `simulate_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 106:
Kode:     Permintaan Non-essential hanya dibuat di awal jam (pengguna menekan tombol).
Penjelasan: Bagian docstring `simulate_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 107:
Kode:     """
Penjelasan: Bagian docstring `simulate_day`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 108:
Kode:     cfg = config or default_config()
Penjelasan: Menetapkan variabel `cfg` dengan nilai `config or default_config()`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 109:
Kode:     manager = ApplianceManager(cfg.devices)
Penjelasan: Menetapkan variabel `manager` dengan nilai `ApplianceManager(cfg.devices)`.

Line 110:
Kode:     policy = EnergyPolicy(scenario.shutdown, scenario.limits)
Penjelasan: Menetapkan variabel `policy` dengan nilai `EnergyPolicy(scenario.shutdown, scenario.limits)`.

Line 111:
Kode:     for minute in range(MINUTES_PER_DAY):
Penjelasan: Perulangan for: variabel `minute` mengambil tiap elemen dari `range(MINUTES_PER_DAY)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 112:
Kode:         hour = minute // 60
Penjelasan: Menetapkan variabel `hour` dengan nilai `minute // 60`.

Line 113:
Kode:         occupied = hour in OCCUPIED_HOURS
Penjelasan: Menetapkan variabel `occupied` dengan nilai `hour in OCCUPIED_HOURS`.

Line 114:
Kode:         lamp_on = evaluate_lighting(LightingMode.AUTO, occupied, hour in DARK_HOURS).lamp_on
Penjelasan: Menetapkan variabel `lamp_on` dengan nilai `evaluate_lighting(LightingMode.AUTO, occupied, hour in DARK_HOURS).lamp_on`.

Line 115:
Kode:         context = Context(occupied, scenario.saving and hour in ECO_HOURS, lamp_on)
Penjelasan: Menetapkan variabel `context` dengan nilai `Context(occupied, scenario.saving and hour in ECO_HOURS, lamp_on)`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 116:
Kode:         for device in manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 117:
Kode:             name = device.spec.name
Penjelasan: Menetapkan variabel `name` dengan nilai `device.spec.name`.

Line 118:
Kode:             wants = hour in USER_WANTS_HOURS.get(name, set())
Penjelasan: Menetapkan variabel `wants` dengan nilai `hour in USER_WANTS_HOURS.get(name, set())`.

Line 119:
Kode:             if not scenario.automation:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not scenario.automation` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 120:
Kode:                 if wants:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `wants` bernilai True.

Line 121:
Kode:                     manager.turn_on(name)
Penjelasan: Memanggil `manager.turn_on(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 122:
Kode:                 else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 123:
Kode:                     manager.turn_off(name)
Penjelasan: Memanggil `manager.turn_off(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 124:
Kode:             elif wants and not device.is_on:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `wants and not device.is_on` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 125:
Kode:                 if device.spec.category != CATEGORY_NON_ESSENTIAL or minute % 60 == 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.category != CATEGORY_NON_ESSENTIAL or minute % 60 == 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 126:
Kode:                     request_turn_on(manager, name, context, policy)
Penjelasan: Memanggil `request_turn_on(manager, name, context, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 127:
Kode:             elif not wants and device.is_on:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `not wants and device.is_on` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 128:
Kode:                 manager.turn_off(name)
Penjelasan: Memanggil `manager.turn_off(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 129:
Kode:             elif device.is_on:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 130:
Kode:                 interval = INTERACTION_INTERVAL_MINUTES.get(name)
Penjelasan: Menetapkan variabel `interval` dengan nilai `INTERACTION_INTERVAL_MINUTES.get(name)`.

Line 131:
Kode:                 if interval and minute % interval == 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `interval and minute % interval == 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 132:
Kode:                     manager.touch(name)
Penjelasan: Memanggil `manager.touch(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 133:
Kode:         if scenario.automation:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `scenario.automation` bernilai True.

Line 134:
Kode:             enforce_policy(manager, context, policy)
Penjelasan: Memanggil `enforce_policy(manager, context, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 135:
Kode:         manager.advance_minutes(1)
Penjelasan: Memanggil `manager.advance_minutes(1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 136:
Kode:     rows = tuple((d.spec.name, d.minutes_today, device_energy_kwh(d)) for d in manager.devices)
Penjelasan: Menetapkan variabel `rows` dengan nilai `tuple((d.spec.name, d.minutes_today, device_energy_kwh(d)) for d in manager.devices)`.

Line 137:
Kode:     return ScenarioResult(scenario, rows, total_energy_kwh(manager))
Penjelasan: Mengembalikan hasil ekspresi `ScenarioResult(scenario, rows, total_energy_kwh(manager))` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `simulate_day`, baris 101-137): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mensimulasikan satu hari menit demi menit memakai logika sistem yang sebenarnya.

Line 138:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 139:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 140:
Kode: def run_experiment_3(config: Optional[AppConfig] = None) -> List[ScenarioResult]:
Penjelasan: Mendefinisikan fungsi `run_experiment_3` dengan parameter: config: Optional[AppConfig]=None dan tipe kembalian `List[ScenarioResult]`. Tujuan: Menjalankan tiga skenario energi dan mengembalikan hasilnya.

Line 141:
Kode:     """Menjalankan tiga skenario energi dan mengembalikan hasilnya."""
Penjelasan: Bagian docstring `run_experiment_3`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 142:
Kode:     return [simulate_day(s, config) for s in SCENARIOS]
Penjelasan: Mengembalikan hasil ekspresi `[simulate_day(s, config) for s in SCENARIOS]` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `run_experiment_3`, baris 140-142): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menjalankan tiga skenario energi dan mengembalikan hasilnya.

Line 143:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 144:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 145:
Kode: def format_experiment_1(results: List[Tuple[str, int, int, float]]) -> str:
Penjelasan: Mendefinisikan fungsi `format_experiment_1` dengan parameter: results: List[Tuple[str, int, int, float]] dan tipe kembalian `str`. Tujuan: Teks tabel hasil Experiment 1 termasuk akurasi keseluruhan.

Line 146:
Kode:     """Teks tabel hasil Experiment 1 termasuk akurasi keseluruhan."""
Penjelasan: Bagian docstring `format_experiment_1`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 147:
Kode:     lines = ["Operator | Total | Benar | Salah | Akurasi", "-" * 44]
Penjelasan: Menetapkan variabel `lines` dengan nilai `["Operator | Total | Benar | Salah | Akurasi", "-" * 44]`.

Line 148:
Kode:     for name, total, correct, accuracy in results:
Penjelasan: Perulangan for: variabel `(name, total, correct, accuracy)` mengambil tiap elemen dari `results`, dan blok di bawahnya diulang untuk tiap elemen.

Line 149:
Kode:         lines.append(f"{name:<8} | {total:>5} | {correct:>5} | {total - correct:>5} | {accuracy:6.1f}%")
Penjelasan: Memanggil `lines.append(f"{name:<8} | {total:>5} | {correct:>5} | {total - correct:>5} | {accuracy:6.1f}%")` (hasilnya tidak disimpan; yang penting efeknya).

Line 150:
Kode:     all_total = sum(r[1] for r in results)
Penjelasan: Menetapkan variabel `all_total` dengan nilai `sum(r[1] for r in results)`.

Line 151:
Kode:     all_correct = sum(r[2] for r in results)
Penjelasan: Menetapkan variabel `all_correct` dengan nilai `sum(r[2] for r in results)`.

Line 152:
Kode:     lines.append(f"TOTAL    | {all_total:>5} | {all_correct:>5} | {all_total - all_correct:>5} | "
Penjelasan: Memanggil `lines.append(f"TOTAL | {all_total:>5} | {all_correct:>5} | {all_total - all_correct:>5} | " f"{all_correct ...` (hasilnya tidak disimpan; yang penting efeknya).

Line 153:
Kode:                  f"{all_correct / all_total * 100:6.1f}%")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 152 (`lines.append(f"TOTAL | {all_total:>5} | {all_correct:>5} ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 154:
Kode:     return "\n".join(lines)
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `format_experiment_1`, baris 145-154): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Teks tabel hasil Experiment 1 termasuk akurasi keseluruhan.

Line 155:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 156:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 157:
Kode: def format_experiment_2(rows: List[Tuple[bool, bool, bool, bool, bool]]) -> str:
Penjelasan: Mendefinisikan fungsi `format_experiment_2` dengan parameter: rows: List[Tuple[bool, bool, bool, bool, bool]] dan tipe kembalian `str`. Tujuan: Teks tabel hasil Experiment 2 (ekspektasi vs aktual).

Line 158:
Kode:     """Teks tabel hasil Experiment 2 (ekspektasi vs aktual)."""
Penjelasan: Bagian docstring `format_experiment_2`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 159:
Kode:     def t(v: bool) -> str:
Penjelasan: Mendefinisikan fungsi `t` dengan parameter: v: bool dan tipe kembalian `str`.

Line 160:
Kode:         return "1" if v else "0"
Penjelasan: Mengembalikan hasil ekspresi `"1" if v else "0"` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `t`, baris 159-160): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 161:
Kode:     lines = ["Mode Door Motion | Ekspektasi Aktual Status", "-" * 46]
Penjelasan: Menetapkan variabel `lines` dengan nilai `["Mode Door Motion | Ekspektasi Aktual Status", "-" * 46]`.

Line 162:
Kode:     for mode, door, motion, expected, actual in rows:
Penjelasan: Perulangan for: variabel `(mode, door, motion, expected, actual)` mengambil tiap elemen dari `rows`, dan blok di bawahnya diulang untuk tiap elemen.

Line 163:
Kode:         status = "PASS" if expected == actual else "FAIL"
Penjelasan: Menetapkan variabel `status` dengan nilai `"PASS" if expected == actual else "FAIL"`.

Line 164:
Kode:         lines.append(f"  {t(mode)}    {t(door)}     {t(motion)}   |     {t(expected)}        {t(actual)}    {status}")
Penjelasan: Memanggil `lines.append(f" {t(mode)} {t(door)} {t(motion)} | {t(expected)} {t(actual)} {status}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 165:
Kode:     passed = sum(1 for r in rows if r[3] == r[4])
Penjelasan: Menetapkan variabel `passed` dengan nilai `sum(1 for r in rows if r[3] == r[4])`.

Line 166:
Kode:     lines.append(f"Lulus {passed}/{len(rows)} skenario")
Penjelasan: Memanggil `lines.append(f"Lulus {passed}/{len(rows)} skenario")` (hasilnya tidak disimpan; yang penting efeknya).

Line 167:
Kode:     return "\n".join(lines)
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `format_experiment_2`, baris 157-167): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Teks tabel hasil Experiment 2 (ekspektasi vs aktual).

Line 168:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 169:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 170:
Kode: def format_experiment_3(results: List[ScenarioResult]) -> str:
Penjelasan: Mendefinisikan fungsi `format_experiment_3` dengan parameter: results: List[ScenarioResult] dan tipe kembalian `str`. Tujuan: Teks hasil Experiment 3 (SIMULASI, bukan pengukuran nyata).

Line 171:
Kode:     """Teks hasil Experiment 3 (SIMULASI, bukan pengukuran nyata)."""
Penjelasan: Bagian docstring `format_experiment_3`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 172:
Kode:     baseline = results[0].total_kwh
Penjelasan: Menetapkan variabel `baseline` dengan nilai `results[0].total_kwh`.

Line 173:
Kode:     lines = ["[SIMULASI - bukan pengukuran listrik nyata]"]
Penjelasan: Menetapkan variabel `lines` dengan nilai `["[SIMULASI - bukan pengukuran listrik nyata]"]`.

Line 174:
Kode:     for result in results:
Penjelasan: Perulangan for: variabel `result` mengambil tiap elemen dari `results`, dan blok di bawahnya diulang untuk tiap elemen.

Line 175:
Kode:         lines.append(f"\nSkenario {result.scenario.name}")
Penjelasan: Memanggil `lines.append(f"\nSkenario {result.scenario.name}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 176:
Kode:         for name, minutes, kwh in result.rows:
Penjelasan: Perulangan for: variabel `(name, minutes, kwh)` mengambil tiap elemen dari `result.rows`, dan blok di bawahnya diulang untuk tiap elemen.

Line 177:
Kode:             lines.append(f"  {name:<20} {minutes:>5} menit ({minutes / 60:5.2f} jam)  {kwh:7.3f} kWh")
Penjelasan: Memanggil `lines.append(f" {name:<20} {minutes:>5} menit ({minutes / 60:5.2f} jam) {kwh:7.3f} kWh")` (hasilnya tidak disimpan; yang penting efeknya).

Line 178:
Kode:         lines.append(f"  {'TOTAL':<20} {'':>25}{result.total_kwh:7.3f} kWh")
Penjelasan: Memanggil `lines.append(f" {'TOTAL':<20} {'':>25}{result.total_kwh:7.3f} kWh")` (hasilnya tidak disimpan; yang penting efeknya).

Line 179:
Kode:         if result is not results[0]:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `result is not results[0]` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 180:
Kode:             saving, pct = compute_savings(baseline, result.total_kwh)
Penjelasan: Menetapkan variabel `(saving, pct)` dengan nilai `compute_savings(baseline, result.total_kwh)`.

Line 181:
Kode:             lines.append(f"  Penghematan vs A: {saving:.3f} kWh ({pct:.2f}%), "
Penjelasan: Memanggil `lines.append(f" Penghematan vs A: {saving:.3f} kWh ({pct:.2f}%), " f"perubahan konsumsi {percent_change(bas...` (hasilnya tidak disimpan; yang penting efeknya).

Line 182:
Kode:                          f"perubahan konsumsi {percent_change(baseline, result.total_kwh):+.2f}%")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 181 (`lines.append(f" Penghematan vs A: {saving:.3f} kWh ({pct:...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 183:
Kode:     return "\n".join(lines)
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `format_experiment_3`, baris 170-183): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Teks hasil Experiment 3 (SIMULASI, bukan pengukuran nyata).

Line 184:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 185:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 186:
Kode: def build_csv_rows(exp1, exp2, exp3: List[ScenarioResult]) -> List[List[str]]:
Penjelasan: Mendefinisikan fungsi `build_csv_rows` dengan parameter: exp1, exp2, exp3: List[ScenarioResult] dan tipe kembalian `List[List[str]]`. Tujuan: Menyusun baris CSV format panjang: experiment, case, item, metric, value, unit, data_type.

Line 187:
Kode:     """Menyusun baris CSV format panjang: experiment, case, item, metric, value, unit, data_type."""
Penjelasan: Bagian docstring `build_csv_rows`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 188:
Kode:     rows: List[List[str]] = []
Penjelasan: Mendeklarasikan variabel `rows` bertipe `List[List[str]]` dengan nilai awal `[]`.

Line 189:
Kode:     for name, total, correct, accuracy in exp1:
Penjelasan: Perulangan for: variabel `(name, total, correct, accuracy)` mengambil tiap elemen dari `exp1`, dan blok di bawahnya diulang untuk tiap elemen.

Line 190:
Kode:         rows += [["1_boolean_validation", name, "all_inputs", "total_tests", str(total), "count", "hasil_pengujian"],
Penjelasan: Memperbarui `rows` dengan operasi `Add` terhadap `[["1_boolean_validation", name, "all_inputs", "total_tests", str(total), "count", "hasil_pengujian"], ["1_b...`.

Line 191:
Kode:                  ["1_boolean_validation", name, "all_inputs", "correct", str(correct), "count", "hasil_pengujian"],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 190 (`rows += [["1_boolean_validation", name, "all_inputs", "to...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 192:
Kode:                  ["1_boolean_validation", name, "all_inputs", "accuracy", f"{accuracy:.1f}", "percent", "hasil_pengujian"]]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 190 (`rows += [["1_boolean_validation", name, "all_inputs", "to...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 193:
Kode:     for mode, door, motion, expected, actual in exp2:
Penjelasan: Perulangan for: variabel `(mode, door, motion, expected, actual)` mengambil tiap elemen dari `exp2`, dan blok di bawahnya diulang untuk tiap elemen.

Line 194:
Kode:         case = f"mode={int(mode)};door={int(door)};motion={int(motion)}"
Penjelasan: Menetapkan variabel `case` dengan nilai `f"mode={int(mode)};door={int(door)};motion={int(motion)}"`.

Line 195:
Kode:         rows += [["2_security_scenarios", case, "alarm", "expected", str(int(expected)), "bool", "asumsi_ekspektasi"],
Penjelasan: Memperbarui `rows` dengan operasi `Add` terhadap `[["2_security_scenarios", case, "alarm", "expected", str(int(expected)), "bool", "asumsi_ekspektasi"], ["2_...`.

Line 196:
Kode:                  ["2_security_scenarios", case, "alarm", "actual", str(int(actual)), "bool", "hasil_pengujian"]]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 195 (`rows += [["2_security_scenarios", case, "alarm", "expecte...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 197:
Kode:     baseline = exp3[0].total_kwh
Penjelasan: Menetapkan variabel `baseline` dengan nilai `exp3[0].total_kwh`.

Line 198:
Kode:     for result in exp3:
Penjelasan: Perulangan for: variabel `result` mengambil tiap elemen dari `exp3`, dan blok di bawahnya diulang untuk tiap elemen.

Line 199:
Kode:         for name, minutes, kwh in result.rows:
Penjelasan: Perulangan for: variabel `(name, minutes, kwh)` mengambil tiap elemen dari `result.rows`, dan blok di bawahnya diulang untuk tiap elemen.

Line 200:
Kode:             rows += [["3_energy_simulation", result.scenario.name, name, "on_minutes", str(minutes), "minute", "hasil_simulasi"],
Penjelasan: Memperbarui `rows` dengan operasi `Add` terhadap `[["3_energy_simulation", result.scenario.name, name, "on_minutes", str(minutes), "minute", "hasil_simulasi"...`.

Line 201:
Kode:                      ["3_energy_simulation", result.scenario.name, name, "energy", f"{kwh:.4f}", "kWh", "hasil_simulasi"]]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 200 (`rows += [["3_energy_simulation", result.scenario.name, na...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 202:
Kode:         rows.append(["3_energy_simulation", result.scenario.name, "TOTAL", "energy", f"{result.total_kwh:.4f}", "kWh", "hasil_simulasi"])
Penjelasan: Memanggil `rows.append(["3_energy_simulation", result.scenario.name, "TOTAL", "energy", f"{result.total_kwh:.4f}", "kW...` (hasilnya tidak disimpan; yang penting efeknya).

Line 203:
Kode:         saving, pct = compute_savings(baseline, result.total_kwh)
Penjelasan: Menetapkan variabel `(saving, pct)` dengan nilai `compute_savings(baseline, result.total_kwh)`.

Line 204:
Kode:         rows += [["3_energy_simulation", result.scenario.name, "TOTAL", "saving_vs_A", f"{saving:.4f}", "kWh", "hasil_simulasi"],
Penjelasan: Memperbarui `rows` dengan operasi `Add` terhadap `[["3_energy_simulation", result.scenario.name, "TOTAL", "saving_vs_A", f"{saving:.4f}", "kWh", "hasil_simul...`.

Line 205:
Kode:                  ["3_energy_simulation", result.scenario.name, "TOTAL", "saving_percent", f"{pct:.2f}", "percent", "hasil_simulasi"]]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 204 (`rows += [["3_energy_simulation", result.scenario.name, "T...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 206:
Kode:     for spec in default_config().devices:
Penjelasan: Perulangan for: variabel `spec` mengambil tiap elemen dari `default_config().devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 207:
Kode:         rows.append(["3_energy_simulation", "assumption", spec.name, "power", f"{spec.power_w:g}", "W", "asumsi"])
Penjelasan: Memanggil `rows.append(["3_energy_simulation", "assumption", spec.name, "power", f"{spec.power_w:g}", "W", "asumsi"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 208:
Kode:     return rows
Penjelasan: Mengembalikan hasil ekspresi `rows` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `build_csv_rows`, baris 186-208): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyusun baris CSV format panjang: experiment, case, item, metric, value, unit, data_type.

Line 209:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 210:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 211:
Kode: def save_results_csv(exp1, exp2, exp3, path: Path = CSV_PATH) -> Path:
Penjelasan: Mendefinisikan fungsi `save_results_csv` dengan parameter: exp1, exp2, exp3, path: Path=CSV_PATH dan tipe kembalian `Path`. Tujuan: Menyimpan seluruh hasil eksperimen ke CSV dan mengembalikan path-nya.

Line 212:
Kode:     """Menyimpan seluruh hasil eksperimen ke CSV dan mengembalikan path-nya."""
Penjelasan: Bagian docstring `save_results_csv`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 213:
Kode:     path.parent.mkdir(parents=True, exist_ok=True)
Penjelasan: Memanggil `path.parent.mkdir(parents=True, exist_ok=True)` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 214:
Kode:     with path.open("w", newline="", encoding="utf-8") as handle:
Penjelasan: Blok with: membuka konteks `path.open('w', newline='', encoding='utf-8') as handle` dan menutupnya otomatis setelah blok selesai. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 215:
Kode:         writer = csv.writer(handle)
Penjelasan: Menetapkan variabel `writer` dengan nilai `csv.writer(handle)`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 216:
Kode:         writer.writerow(["experiment", "case", "item", "metric", "value", "unit", "data_type"])
Penjelasan: Memanggil `writer.writerow(["experiment", "case", "item", "metric", "value", "unit", "data_type"])` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 217:
Kode:         writer.writerows(build_csv_rows(exp1, exp2, exp3))
Penjelasan: Memanggil `writer.writerows(build_csv_rows(exp1, exp2, exp3))` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 218:
Kode:     return path
Penjelasan: Mengembalikan hasil ekspresi `path` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `save_results_csv`, baris 211-218): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyimpan seluruh hasil eksperimen ke CSV dan mengembalikan path-nya.

Line 219:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 220:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 221:
Kode: def run_all(config: Optional[AppConfig] = None, csv_path: Path = CSV_PATH) -> str:
Penjelasan: Mendefinisikan fungsi `run_all` dengan parameter: config: Optional[AppConfig]=None, csv_path: Path=CSV_PATH dan tipe kembalian `str`. Tujuan: Menjalankan ketiga eksperimen, menyimpan CSV, dan mengembalikan laporan teks.

Line 222:
Kode:     """Menjalankan ketiga eksperimen, menyimpan CSV, dan mengembalikan laporan teks."""
Penjelasan: Bagian docstring `run_all`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 223:
Kode:     exp1, exp2, exp3 = run_experiment_1(), run_experiment_2(), run_experiment_3(config)
Penjelasan: Menetapkan variabel `(exp1, exp2, exp3)` dengan nilai `run_experiment_1(), run_experiment_2(), run_experiment_3(config)`.

Line 224:
Kode:     saved = save_results_csv(exp1, exp2, exp3, csv_path)
Penjelasan: Menetapkan variabel `saved` dengan nilai `save_results_csv(exp1, exp2, exp3, csv_path)`.

Line 225:
Kode:     return "\n".join(["=== EXPERIMENT 1: Boolean Logic Validation ===", format_experiment_1(exp1),
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(["=== EXPERIMENT 1: Boolean Logic Validation ===", format_experiment_1(exp1), "", "=== EXPERIMENT...` kepada pemanggil fungsi.

Line 226:
Kode:                       "", "=== EXPERIMENT 2: Security Scenario Testing ===", format_experiment_2(exp2),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 225 (`return "\n".join(["=== EXPERIMENT 1: Boolean Logic Valida...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 227:
Kode:                       "", "=== EXPERIMENT 3: Energy Consumption Simulation ===", format_experiment_3(exp3),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 225 (`return "\n".join(["=== EXPERIMENT 1: Boolean Logic Valida...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 228:
Kode:                       "", f"Hasil disimpan ke: {saved}"])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 225 (`return "\n".join(["=== EXPERIMENT 1: Boolean Logic Valida...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `run_all`, baris 221-228): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menjalankan ketiga eksperimen, menyimpan CSV, dan mengembalikan laporan teks.

~~~~

## main.py

~~~~text
File: main.py

Line 1:
Kode: """Entry point CLI: navigasi menu dan integrasi seluruh modul.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Jalankan dengan:  python main.py
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode: Semua input divalidasi; input salah menampilkan pesan dan meminta ulang.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode: Mengetik 0 pada sub-menu kembali ke menu sebelumnya. Hasil energi adalah SIMULASI.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: from typing import List, Optional
Penjelasan: Mengimpor List, Optional dari modul `typing`.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: import research
Penjelasan: Mengimpor modul: research.

Line 11:
Kode: from appliances import ApplianceManager
Penjelasan: Mengimpor ApplianceManager dari modul `appliances`.

Line 12:
Kode: from boolean_operations import OPERATOR_NAMES, evaluate_operator, format_truth_table, operator_arity
Penjelasan: Mengimpor OPERATOR_NAMES, evaluate_operator, format_truth_table, operator_arity dari modul `boolean_operations`.

Line 13:
Kode: from config import (CATEGORY_ESSENTIAL, CONFIG_PATH, AppConfig, DeviceSpec, UsageLimits,
Penjelasan: Mengimpor CATEGORY_ESSENTIAL, CONFIG_PATH, AppConfig, DeviceSpec, UsageLimits, default_config, load_config, save_config, validate_device_spec dari modul `config`.

Line 14:
Kode:                     default_config, load_config, save_config, validate_device_spec)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 13 (`from config import (CATEGORY_ESSENTIAL, CONFIG_PATH, AppC...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 15:
Kode: from energy_manager import (Context, EnergyPolicy, device_energy_kwh, enforce_policy,
Penjelasan: Mengimpor Context, EnergyPolicy, device_energy_kwh, enforce_policy, evaluate_device, nonessential_allowed, request_turn_on, total_energy_kwh dari modul `energy_manager`.

Line 16:
Kode:                             evaluate_device, nonessential_allowed, request_turn_on, total_energy_kwh)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 15 (`from energy_manager import (Context, EnergyPolicy, device...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 17:
Kode: from lighting import LightingMode, evaluate_lighting, parse_lighting_mode
Penjelasan: Mengimpor LightingMode, evaluate_lighting, parse_lighting_mode dari modul `lighting`.

Line 18:
Kode: from security import evaluate_security
Penjelasan: Mengimpor evaluate_security dari modul `security`.

Line 19:
Kode: from sensors import (SensorState, describe_state, diagnostics_incomplete, door_mismatch,
Penjelasan: Mengimpor SensorState, describe_state, diagnostics_incomplete, door_mismatch, no_activity, parse_bool dari modul `sensors`.

Line 20:
Kode:                      no_activity, parse_bool)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 19 (`from sensors import (SensorState, describe_state, diagnos...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 21:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 22:
Kode: LINE = "=" * 40
Penjelasan: Menetapkan konstanta/variabel modul `LINE` dengan nilai `"=" * 40`.

Line 23:
Kode: THIN = "-" * 40
Penjelasan: Menetapkan konstanta/variabel modul `THIN` dengan nilai `"-" * 40`.

Line 24:
Kode: FIELDS = {
Penjelasan: Menetapkan konstanta/variabel modul `FIELDS` dengan nilai `{ "security_mode": "Mode keamanan (ON/OFF)", "door_open": "Sensor pintu utama (OPEN/CLOSED)", "door_open_re...`.

Line 25:
Kode:     "security_mode": "Mode keamanan (ON/OFF)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 26:
Kode:     "door_open": "Sensor pintu utama (OPEN/CLOSED)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 27:
Kode:     "door_open_redundant": "Sensor pintu redundan (OPEN/CLOSED)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 28:
Kode:     "motion_detected": "Sensor gerak (DETECTED/NOT DETECTED)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 29:
Kode:     "motion_sensor_online": "Sensor gerak online (YES/NO)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 30:
Kode:     "occupied": "Ruangan ditempati (YES/NO)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 31:
Kode:     "dark": "Ruangan gelap (YES/NO)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 32:
Kode:     "energy_saving_mode": "Mode hemat energi (ON/OFF)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 33:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 24 (`FIELDS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 34:
Kode: SECURITY_FIELDS = ["security_mode", "door_open", "motion_detected", "door_open_redundant"]
Penjelasan: Menetapkan konstanta/variabel modul `SECURITY_FIELDS` dengan nilai `["security_mode", "door_open", "motion_detected", "door_open_redundant"]`.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 37:
Kode: def title(text: str) -> None:
Penjelasan: Mendefinisikan fungsi `title` dengan parameter: text: str dan tipe kembalian `None`. Tujuan: Mencetak judul bagian dengan pemisah.

Line 38:
Kode:     """Mencetak judul bagian dengan pemisah."""
Penjelasan: Bagian docstring `title`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 39:
Kode:     print(f"\n{LINE}\n  {text}\n{LINE}")
Penjelasan: Memanggil `print(f"\n{LINE}\n {text}\n{LINE}")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `title`, baris 37-39): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mencetak judul bagian dengan pemisah.

Line 40:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 41:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 42:
Kode: def read_text(prompt: str) -> str:
Penjelasan: Mendefinisikan fungsi `read_text` dengan parameter: prompt: str dan tipe kembalian `str`. Tujuan: Membaca satu baris input. Saat input berakhir (EOF/Ctrl+C), program keluar dengan rapi.

Line 43:
Kode:     """Membaca satu baris input. Saat input berakhir (EOF/Ctrl+C), program keluar dengan rapi."""
Penjelasan: Bagian docstring `read_text`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 44:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 45:
Kode:         return input(prompt).strip()
Penjelasan: Mengembalikan hasil ekspresi `input(prompt).strip()` kepada pemanggil fungsi.

Line 46:
Kode:     except (EOFError, KeyboardInterrupt):
Penjelasan: Penangkap kesalahan `except (EOFError, KeyboardInterrupt):`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 47:
Kode:         print("\nInput dihentikan. Sampai jumpa.")
Penjelasan: Memanggil `print("\nInput dihentikan. Sampai jumpa.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 48:
Kode:         raise SystemExit(0)
Penjelasan: Melempar exception `SystemExit(0)` untuk melaporkan kondisi tidak valid. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Hubungan antarbaris (fungsi `read_text`, baris 42-48): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membaca satu baris input. Saat input berakhir (EOF/Ctrl+C), program keluar dengan rapi.

Line 49:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 50:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 51:
Kode: def read_choice(prompt: str, valid: List[str]) -> str:
Penjelasan: Mendefinisikan fungsi `read_choice` dengan parameter: prompt: str, valid: List[str] dan tipe kembalian `str`. Tujuan: Meminta pilihan sampai salah satu nilai valid dimasukkan.

Line 52:
Kode:     """Meminta pilihan sampai salah satu nilai valid dimasukkan."""
Penjelasan: Bagian docstring `read_choice`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 53:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 54:
Kode:         value = read_text(prompt)
Penjelasan: Menetapkan variabel `value` dengan nilai `read_text(prompt)`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 55:
Kode:         if value in valid:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value in valid` bernilai True.

Line 56:
Kode:             return value
Penjelasan: Mengembalikan hasil ekspresi `value` kepada pemanggil fungsi.

Line 57:
Kode:         print(f"Pilihan tidak valid. Pilih salah satu: {', '.join(valid)}")
Penjelasan: Memanggil `print(f"Pilihan tidak valid. Pilih salah satu: {', '.join(valid)}")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `read_choice`, baris 51-57): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Meminta pilihan sampai salah satu nilai valid dimasukkan.

Line 58:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 59:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 60:
Kode: def read_bool(prompt: str) -> Optional[bool]:
Penjelasan: Mendefinisikan fungsi `read_bool` dengan parameter: prompt: str dan tipe kembalian `Optional[bool]`. Tujuan: Meminta nilai bool (mis. on/off, yes/no, open/closed). Kosong = batal (None).

Line 61:
Kode:     """Meminta nilai bool (mis. on/off, yes/no, open/closed). Kosong = batal (None)."""
Penjelasan: Bagian docstring `read_bool`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 62:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 63:
Kode:         value = read_text(prompt + " [kosong = batal]: ")
Penjelasan: Menetapkan variabel `value` dengan nilai `read_text(prompt + " [kosong = batal]: ")`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 64:
Kode:         if value == "":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value == ""` bernilai True.

Line 65:
Kode:             return None
Penjelasan: Mengembalikan hasil ekspresi `None` kepada pemanggil fungsi.

Line 66:
Kode:         parsed = parse_bool(value)
Penjelasan: Menetapkan variabel `parsed` dengan nilai `parse_bool(value)`.

Line 67:
Kode:         if parsed is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `parsed is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 68:
Kode:             return parsed
Penjelasan: Mengembalikan hasil ekspresi `parsed` kepada pemanggil fungsi.

Line 69:
Kode:         print("Masukan tidak dikenali. Gunakan 1/0, on/off, yes/no, true/false, open/closed.")
Penjelasan: Memanggil `print("Masukan tidak dikenali. Gunakan 1/0, on/off, yes/no, true/false, open/closed.")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `read_bool`, baris 60-69): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Meminta nilai bool (mis. on/off, yes/no, open/closed). Kosong = batal (None).

Line 70:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 71:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 72:
Kode: def read_int(prompt: str, minimum: int = 0) -> Optional[int]:
Penjelasan: Mendefinisikan fungsi `read_int` dengan parameter: prompt: str, minimum: int=0 dan tipe kembalian `Optional[int]`. Tujuan: Meminta bilangan bulat >= minimum. Kosong = batal (None).

Line 73:
Kode:     """Meminta bilangan bulat >= minimum. Kosong = batal (None)."""
Penjelasan: Bagian docstring `read_int`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 74:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 75:
Kode:         value = read_text(prompt + " [kosong = batal]: ")
Penjelasan: Menetapkan variabel `value` dengan nilai `read_text(prompt + " [kosong = batal]: ")`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 76:
Kode:         if value == "":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value == ""` bernilai True.

Line 77:
Kode:             return None
Penjelasan: Mengembalikan hasil ekspresi `None` kepada pemanggil fungsi.

Line 78:
Kode:         if value.isdigit() and int(value) >= minimum:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value.isdigit() and int(value) >= minimum` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 79:
Kode:             return int(value)
Penjelasan: Mengembalikan hasil ekspresi `int(value)` kepada pemanggil fungsi.

Line 80:
Kode:         print(f"Masukkan bilangan bulat >= {minimum}.")
Penjelasan: Memanggil `print(f"Masukkan bilangan bulat >= {minimum}.")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `read_int`, baris 72-80): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Meminta bilangan bulat >= minimum. Kosong = batal (None).

Line 81:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 82:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 83:
Kode: class SmartHome:
Penjelasan: Mendefinisikan class `SmartHome`. Tujuan: Keadaan aplikasi: sensor, mode lampu, perangkat, dan kebijakan energi.

Line 84:
Kode:     """Keadaan aplikasi: sensor, mode lampu, perangkat, dan kebijakan energi."""
Penjelasan: Bagian docstring `SmartHome`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 85:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 86:
Kode:     def __init__(self, config: AppConfig) -> None:
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, config: AppConfig dan tipe kembalian `None`. Tujuan: Membuat keadaan awal; perangkat Essential langsung ON.

Line 87:
Kode:         """Membuat keadaan awal; perangkat Essential langsung ON."""
Penjelasan: Bagian docstring `__init__`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 88:
Kode:         self.config = config
Penjelasan: Menetapkan variabel `self.config` dengan nilai `config`.

Line 89:
Kode:         self.state = SensorState()
Penjelasan: Menetapkan variabel `self.state` dengan nilai `SensorState()`.

Line 90:
Kode:         self.mode = LightingMode.AUTO
Penjelasan: Menetapkan variabel `self.mode` dengan nilai `LightingMode.AUTO`.

Line 91:
Kode:         self.manager = ApplianceManager(config.devices)
Penjelasan: Menetapkan variabel `self.manager` dengan nilai `ApplianceManager(config.devices)`.

Line 92:
Kode:         self.policy = EnergyPolicy(config.shutdown_enabled, config.limits_enabled)
Penjelasan: Menetapkan variabel `self.policy` dengan nilai `EnergyPolicy(config.shutdown_enabled, config.limits_enabled)`.

Line 93:
Kode:         for device in self.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 94:
Kode:             if device.spec.category == CATEGORY_ESSENTIAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.category == CATEGORY_ESSENTIAL` bernilai True.

Line 95:
Kode:                 self.manager.turn_on(device.spec.name)
Penjelasan: Memanggil `self.manager.turn_on(device.spec.name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 96:
Kode:         self.refresh()
Penjelasan: Memanggil `self.refresh()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `__init__`, baris 86-96): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membuat keadaan awal; perangkat Essential langsung ON.

Line 97:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 98:
Kode:     def context(self) -> Context:
Penjelasan: Mendefinisikan fungsi `context` dengan parameter: self dan tipe kembalian `Context`. Tujuan: Membangun Context kebijakan dari keadaan sensor dan keputusan lampu.

Line 99:
Kode:         """Membangun Context kebijakan dari keadaan sensor dan keputusan lampu."""
Penjelasan: Bagian docstring `context`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 100:
Kode:         lamp = evaluate_lighting(self.mode, self.state.occupied, self.state.dark).lamp_on
Penjelasan: Menetapkan variabel `lamp` dengan nilai `evaluate_lighting(self.mode, self.state.occupied, self.state.dark).lamp_on`.

Line 101:
Kode:         return Context(self.state.occupied, self.state.energy_saving_mode, lamp)
Penjelasan: Mengembalikan hasil ekspresi `Context(self.state.occupied, self.state.energy_saving_mode, lamp)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `context`, baris 98-101): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membangun Context kebijakan dari keadaan sensor dan keputusan lampu.

Line 102:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 103:
Kode:     def refresh(self) -> List[str]:
Penjelasan: Mendefinisikan fungsi `refresh` dengan parameter: self dan tipe kembalian `List[str]`. Tujuan: Menyelaraskan perangkat dengan kondisi terbaru; mengembalikan pesan perubahan.

Line 104:
Kode:         """Menyelaraskan perangkat dengan kondisi terbaru; mengembalikan pesan perubahan."""
Penjelasan: Bagian docstring `refresh`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 105:
Kode:         ctx = self.context()
Penjelasan: Menetapkan variabel `ctx` dengan nilai `self.context()`.

Line 106:
Kode:         messages: List[str] = []
Penjelasan: Mendeklarasikan variabel `messages` bertipe `List[str]` dengan nilai awal `[]`.

Line 107:
Kode:         for device in self.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 108:
Kode:             if device.spec.condition == "lamp":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.condition == "lamp"` bernilai True.

Line 109:
Kode:                 if ctx.lamp_on and not device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `ctx.lamp_on and not device.is_on` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 110:
Kode:                     if request_turn_on(self.manager, device.spec.name, ctx, self.policy).allowed:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `request_turn_on(self.manager, device.spec.name, ctx, self.policy).allowed` bernilai True.

Line 111:
Kode:                         messages.append(f"{device.spec.name} dinyalakan otomatis (lampu ON).")
Penjelasan: Memanggil `messages.append(f"{device.spec.name} dinyalakan otomatis (lampu ON).")` (hasilnya tidak disimpan; yang penting efeknya).

Line 112:
Kode:                 elif not ctx.lamp_on and device.is_on:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `not ctx.lamp_on and device.is_on` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 113:
Kode:                     self.manager.turn_off(device.spec.name)
Penjelasan: Memanggil `self.manager.turn_off(device.spec.name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 114:
Kode:                     messages.append(f"{device.spec.name} dimatikan otomatis (lampu OFF).")
Penjelasan: Memanggil `messages.append(f"{device.spec.name} dimatikan otomatis (lampu OFF).")` (hasilnya tidak disimpan; yang penting efeknya).

Line 115:
Kode:         messages += enforce_policy(self.manager, ctx, self.policy)
Penjelasan: Memperbarui `messages` dengan operasi `Add` terhadap `enforce_policy(self.manager, ctx, self.policy)`.

Line 116:
Kode:         return messages
Penjelasan: Mengembalikan hasil ekspresi `messages` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `refresh`, baris 103-116): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyelaraskan perangkat dengan kondisi terbaru; mengembalikan pesan perubahan.

Line 117:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 118:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 119:
Kode: def show_messages(messages: List[str]) -> None:
Penjelasan: Mendefinisikan fungsi `show_messages` dengan parameter: messages: List[str] dan tipe kembalian `None`. Tujuan: Mencetak pesan perubahan otomatis, bila ada.

Line 120:
Kode:     """Mencetak pesan perubahan otomatis, bila ada."""
Penjelasan: Bagian docstring `show_messages`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 121:
Kode:     for message in messages:
Penjelasan: Perulangan for: variabel `message` mengambil tiap elemen dari `messages`, dan blok di bawahnya diulang untuk tiap elemen.

Line 122:
Kode:         print(f"  * {message}")
Penjelasan: Memanggil `print(f" * {message}")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `show_messages`, baris 119-122): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mencetak pesan perubahan otomatis, bila ada.

Line 123:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 124:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 125:
Kode: def edit_fields(home: SmartHome, keys: List[str]) -> None:
Penjelasan: Mendefinisikan fungsi `edit_fields` dengan parameter: home: SmartHome, keys: List[str] dan tipe kembalian `None`. Tujuan: Sub-menu mengubah field sensor yang dipilih.

Line 126:
Kode:     """Sub-menu mengubah field sensor yang dipilih."""
Penjelasan: Bagian docstring `edit_fields`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 127:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 128:
Kode:         print()
Penjelasan: Memanggil `print()` (hasilnya tidak disimpan; yang penting efeknya).

Line 129:
Kode:         for number, key in enumerate(keys, 1):
Penjelasan: Perulangan for: variabel `(number, key)` mengambil tiap elemen dari `enumerate(keys, 1)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 130:
Kode:             print(f"{number}. {FIELDS[key]:<42} = {getattr(home.state, key)}")
Penjelasan: Memanggil `print(f"{number}. {FIELDS[key]:<42} = {getattr(home.state, key)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 131:
Kode:         print("0. Kembali")
Penjelasan: Memanggil `print("0. Kembali")` (hasilnya tidak disimpan; yang penting efeknya).

Line 132:
Kode:         choice = read_choice("Pilih yang diubah: ", [str(i) for i in range(len(keys) + 1)])
Penjelasan: Menetapkan variabel `choice` dengan nilai `read_choice("Pilih yang diubah: ", [str(i) for i in range(len(keys) + 1)])`.

Line 133:
Kode:         if choice == "0":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "0"` bernilai True.

Line 134:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 135:
Kode:         key = keys[int(choice) - 1]
Penjelasan: Menetapkan variabel `key` dengan nilai `keys[int(choice) - 1]`.

Line 136:
Kode:         value = read_bool(f"Nilai baru untuk '{FIELDS[key]}'")
Penjelasan: Menetapkan variabel `value` dengan nilai `read_bool(f"Nilai baru untuk '{FIELDS[key]}'")`.

Line 137:
Kode:         if value is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 138:
Kode:             setattr(home.state, key, value)
Penjelasan: Memanggil `setattr(home.state, key, value)` (hasilnya tidak disimpan; yang penting efeknya).

Line 139:
Kode:             print(f"Diubah: {FIELDS[key]} -> {value}")
Penjelasan: Memanggil `print(f"Diubah: {FIELDS[key]} -> {value}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 140:
Kode:             show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `edit_fields`, baris 125-140): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Sub-menu mengubah field sensor yang dipilih.

Line 141:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 142:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 143:
Kode: def menu_sensors(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_sensors` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 1: konfigurasi seluruh sensor dan kondisi rumah.

Line 144:
Kode:     """Menu 1: konfigurasi seluruh sensor dan kondisi rumah."""
Penjelasan: Bagian docstring `menu_sensors`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 145:
Kode:     title("HOME SENSOR CONFIGURATION")
Penjelasan: Memanggil `title("HOME SENSOR CONFIGURATION")` (hasilnya tidak disimpan; yang penting efeknya).

Line 146:
Kode:     print(describe_state(home.state))
Penjelasan: Memanggil `print(describe_state(home.state))` (hasilnya tidak disimpan; yang penting efeknya).

Line 147:
Kode:     edit_fields(home, list(FIELDS))
Penjelasan: Memanggil `edit_fields(home, list(FIELDS))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_sensors`, baris 143-147): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 1: konfigurasi seluruh sensor dan kondisi rumah.

Line 148:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 149:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 150:
Kode: def menu_security(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_security` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 2: sistem keamanan, dengan diagnostik XOR/NOR/NAND.

Line 151:
Kode:     """Menu 2: sistem keamanan, dengan diagnostik XOR/NOR/NAND."""
Penjelasan: Bagian docstring `menu_security`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 152:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 153:
Kode:         title("SECURITY SYSTEM")
Penjelasan: Memanggil `title("SECURITY SYSTEM")` (hasilnya tidak disimpan; yang penting efeknya).

Line 154:
Kode:         s = home.state
Penjelasan: Menetapkan variabel `s` dengan nilai `home.state`.

Line 155:
Kode:         result = evaluate_security(s.security_mode, s.door_open, s.motion_detected)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_security(s.security_mode, s.door_open, s.motion_detected)`.

Line 156:
Kode:         print("Rumus: alarm_active = security_mode AND (door_open OR motion_detected)")
Penjelasan: Memanggil `print("Rumus: alarm_active = security_mode AND (door_open OR motion_detected)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 157:
Kode:         print(f"security_mode={s.security_mode} door_open={s.door_open} motion_detected={s.motion_detected}")
Penjelasan: Memanggil `print(f"security_mode={s.security_mode} door_open={s.door_open} motion_detected={s.motion_detected}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 158:
Kode:         print(f"Aktivitas terdeteksi (OR): {result.activity_detected}")
Penjelasan: Memanggil `print(f"Aktivitas terdeteksi (OR): {result.activity_detected}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 159:
Kode:         print(f"STATUS ALARM: {'AKTIF' if result.alarm_active else 'MATI'}")
Penjelasan: Memanggil `print(f"STATUS ALARM: {'AKTIF' if result.alarm_active else 'MATI'}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 160:
Kode:         print(f"Alasan: {result.reason}")
Penjelasan: Memanggil `print(f"Alasan: {result.reason}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 161:
Kode:         print(THIN)
Penjelasan: Memanggil `print(THIN)` (hasilnya tidak disimpan; yang penting efeknya).

Line 162:
Kode:         print("Diagnostik sensor:")
Penjelasan: Memanggil `print("Diagnostik sensor:")` (hasilnya tidak disimpan; yang penting efeknya).

Line 163:
Kode:         print(f"  XOR  pintu utama vs redundan berbeda : {door_mismatch(s)}"
Penjelasan: Memanggil `print(f" XOR pintu utama vs redundan berbeda : {door_mismatch(s)}" + (" (periksa sensor; belum tentu ada ya...` (hasilnya tidak disimpan; yang penting efeknya).

Line 164:
Kode:               + ("  (periksa sensor; belum tentu ada yang rusak)" if door_mismatch(s) else ""))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 163 (`print(f" XOR pintu utama vs redundan berbeda : {door_mism...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 165:
Kode:         print(f"  NOR  tidak ada aktivitas             : {no_activity(s)}")
Penjelasan: Memanggil `print(f" NOR tidak ada aktivitas : {no_activity(s)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 166:
Kode:         print(f"  NAND diagnostik tidak lengkap        : {diagnostics_incomplete(s)}")
Penjelasan: Memanggil `print(f" NAND diagnostik tidak lengkap : {diagnostics_incomplete(s)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 167:
Kode:         print(THIN)
Penjelasan: Memanggil `print(THIN)` (hasilnya tidak disimpan; yang penting efeknya).

Line 168:
Kode:         print("1. Ubah sensor / mode keamanan\n0. Kembali ke menu utama")
Penjelasan: Memanggil `print("1. Ubah sensor / mode keamanan\n0. Kembali ke menu utama")` (hasilnya tidak disimpan; yang penting efeknya).

Line 169:
Kode:         if read_choice("Pilih: ", ["0", "1"]) == "0":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `read_choice("Pilih: ", ["0", "1"]) == "0"` bernilai True.

Line 170:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 171:
Kode:         edit_fields(home, SECURITY_FIELDS)
Penjelasan: Memanggil `edit_fields(home, SECURITY_FIELDS)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_security`, baris 150-171): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 2: sistem keamanan, dengan diagnostik XOR/NOR/NAND.

Line 172:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 173:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 174:
Kode: def menu_lighting(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_lighting` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 3: otomatisasi lampu dengan mode AUTO/ON/OFF.

Line 175:
Kode:     """Menu 3: otomatisasi lampu dengan mode AUTO/ON/OFF."""
Penjelasan: Bagian docstring `menu_lighting`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 176:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 177:
Kode:         title("LIGHTING AUTOMATION")
Penjelasan: Memanggil `title("LIGHTING AUTOMATION")` (hasilnya tidak disimpan; yang penting efeknya).

Line 178:
Kode:         result = evaluate_lighting(home.mode, home.state.occupied, home.state.dark)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_lighting(home.mode, home.state.occupied, home.state.dark)`.

Line 179:
Kode:         print("Rumus AUTO: lamp_on = occupied AND dark")
Penjelasan: Memanggil `print("Rumus AUTO: lamp_on = occupied AND dark")` (hasilnya tidak disimpan; yang penting efeknya).

Line 180:
Kode:         print(f"Mode kontrol: {home.mode.value} | occupied={home.state.occupied} dark={home.state.dark}")
Penjelasan: Memanggil `print(f"Mode kontrol: {home.mode.value} | occupied={home.state.occupied} dark={home.state.dark}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 181:
Kode:         print(f"Keputusan otomatis (occupied AND dark): {result.auto_decision}")
Penjelasan: Memanggil `print(f"Keputusan otomatis (occupied AND dark): {result.auto_decision}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 182:
Kode:         print(f"STATUS LAMPU: {'ON' if result.lamp_on else 'OFF'}")
Penjelasan: Memanggil `print(f"STATUS LAMPU: {'ON' if result.lamp_on else 'OFF'}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 183:
Kode:         print(f"Alasan: {result.reason}")
Penjelasan: Memanggil `print(f"Alasan: {result.reason}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 184:
Kode:         print(THIN)
Penjelasan: Memanggil `print(THIN)` (hasilnya tidak disimpan; yang penting efeknya).

Line 185:
Kode:         print("1. Ganti mode (AUTO/ON/OFF)\n2. Ubah occupied/dark\n0. Kembali")
Penjelasan: Memanggil `print("1. Ganti mode (AUTO/ON/OFF)\n2. Ubah occupied/dark\n0. Kembali")` (hasilnya tidak disimpan; yang penting efeknya).

Line 186:
Kode:         choice = read_choice("Pilih: ", ["0", "1", "2"])
Penjelasan: Menetapkan variabel `choice` dengan nilai `read_choice("Pilih: ", ["0", "1", "2"])`.

Line 187:
Kode:         if choice == "0":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "0"` bernilai True.

Line 188:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 189:
Kode:         if choice == "2":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "2"` bernilai True.

Line 190:
Kode:             edit_fields(home, ["occupied", "dark"])
Penjelasan: Memanggil `edit_fields(home, ["occupied", "dark"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 191:
Kode:             continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 192:
Kode:         mode = None
Penjelasan: Menetapkan variabel `mode` dengan nilai `None`.

Line 193:
Kode:         while mode is None:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `mode is None` bernilai True.

Line 194:
Kode:             text = read_text("Mode baru (1=AUTO, 2=ON, 3=OFF) [kosong = batal]: ")
Penjelasan: Menetapkan variabel `text` dengan nilai `read_text("Mode baru (1=AUTO, 2=ON, 3=OFF) [kosong = batal]: ")`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 195:
Kode:             if text == "":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `text == ""` bernilai True.

Line 196:
Kode:                 break
Penjelasan: Menghentikan perulangan terdekat.

Line 197:
Kode:             mode = parse_lighting_mode(text)
Penjelasan: Menetapkan variabel `mode` dengan nilai `parse_lighting_mode(text)`.

Line 198:
Kode:             if mode is None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `mode is None` bernilai True.

Line 199:
Kode:                 print("Mode tidak valid.")
Penjelasan: Memanggil `print("Mode tidak valid.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 200:
Kode:         if mode is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `mode is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 201:
Kode:             print(f"Mode lampu berubah: {home.mode.value} -> {mode.value}")
Penjelasan: Memanggil `print(f"Mode lampu berubah: {home.mode.value} -> {mode.value}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 202:
Kode:             home.mode = mode
Penjelasan: Menetapkan variabel `home.mode` dengan nilai `mode`.

Line 203:
Kode:             show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_lighting`, baris 174-203): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 3: otomatisasi lampu dengan mode AUTO/ON/OFF.

Line 204:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 205:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 206:
Kode: def print_devices(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `print_devices` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Mencetak tabel perangkat beserta keputusan kebijakan dan alasannya.

Line 207:
Kode:     """Mencetak tabel perangkat beserta keputusan kebijakan dan alasannya."""
Penjelasan: Bagian docstring `print_devices`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 208:
Kode:     ctx = home.context()
Penjelasan: Menetapkan variabel `ctx` dengan nilai `home.context()`.

Line 209:
Kode:     print(f"{'No':<3}{'Perangkat':<21}{'Kategori':<14}{'Daya':>6}  {'Status':<7}{'Menit':>6}{'Aktv':>5}{'Idle':>6}")
Penjelasan: Memanggil `print(f"{'No':<3}{'Perangkat':<21}{'Kategori':<14}{'Daya':>6} {'Status':<7}{'Menit':>6}{'Aktv':>5}{'Idle':>...` (hasilnya tidak disimpan; yang penting efeknya).

Line 210:
Kode:     print(THIN * 2)
Penjelasan: Memanggil `print(THIN * 2)` (hasilnya tidak disimpan; yang penting efeknya).

Line 211:
Kode:     for number, d in enumerate(home.manager.devices, 1):
Penjelasan: Perulangan for: variabel `(number, d)` mengambil tiap elemen dari `enumerate(home.manager.devices, 1)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 212:
Kode:         print(f"{number:<3}{d.spec.name:<21}{d.spec.category:<14}{d.spec.power_w:>5.0f}W  "
Penjelasan: Memanggil `print(f"{number:<3}{d.spec.name:<21}{d.spec.category:<14}{d.spec.power_w:>5.0f}W " f"{'ON' if d.is_on else ...` (hasilnya tidak disimpan; yang penting efeknya).

Line 213:
Kode:               f"{'ON' if d.is_on else 'OFF':<7}{d.minutes_today:>6}{d.activations_today:>5}{d.idle_minutes:>6}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 212 (`print(f"{number:<3}{d.spec.name:<21}{d.spec.category:<14}...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 214:
Kode:         decision = evaluate_device(d, ctx, home.policy, activation=not d.is_on)
Penjelasan: Menetapkan variabel `decision` dengan nilai `evaluate_device(d, ctx, home.policy, activation=not d.is_on)`.

Line 215:
Kode:         print(f"    -> {decision.reason}")
Penjelasan: Memanggil `print(f" -> {decision.reason}")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `print_devices`, baris 206-215): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mencetak tabel perangkat beserta keputusan kebijakan dan alasannya.

Line 216:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 217:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 218:
Kode: def menu_appliances(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_appliances` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 4: melihat dan mengubah status perangkat (simulasi).

Line 219:
Kode:     """Menu 4: melihat dan mengubah status perangkat (simulasi)."""
Penjelasan: Bagian docstring `menu_appliances`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 220:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 221:
Kode:         title("HOME APPLIANCES (nilai daya = asumsi simulasi)")
Penjelasan: Memanggil `title("HOME APPLIANCES (nilai daya = asumsi simulasi)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 222:
Kode:         print_devices(home)
Penjelasan: Memanggil `print_devices(home)` (hasilnya tidak disimpan; yang penting efeknya).

Line 223:
Kode:         print(THIN * 2)
Penjelasan: Memanggil `print(THIN * 2)` (hasilnya tidak disimpan; yang penting efeknya).

Line 224:
Kode:         number = read_int(f"Nomor perangkat untuk ON/OFF (1-{len(home.manager.devices)}), 0 = kembali", 0)
Penjelasan: Menetapkan variabel `number` dengan nilai `read_int(f"Nomor perangkat untuk ON/OFF (1-{len(home.manager.devices)}), 0 = kembali", 0)`.

Line 225:
Kode:         if number is None or number == 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `number is None or number == 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 226:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 227:
Kode:         if number > len(home.manager.devices):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `number > len(home.manager.devices)` bernilai True.

Line 228:
Kode:             print("Nomor perangkat tidak ada.")
Penjelasan: Memanggil `print("Nomor perangkat tidak ada.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 229:
Kode:             continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 230:
Kode:         device = home.manager.devices[number - 1]
Penjelasan: Menetapkan variabel `device` dengan nilai `home.manager.devices[number - 1]`.

Line 231:
Kode:         if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 232:
Kode:             if device.spec.category == CATEGORY_ESSENTIAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.category == CATEGORY_ESSENTIAL` bernilai True.

Line 233:
Kode:                 print("Ditolak: perangkat esensial harus tetap aktif.")
Penjelasan: Memanggil `print("Ditolak: perangkat esensial harus tetap aktif.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 234:
Kode:             else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 235:
Kode:                 home.manager.turn_off(device.spec.name)
Penjelasan: Memanggil `home.manager.turn_off(device.spec.name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 236:
Kode:                 print(f"{device.spec.name} dimatikan.")
Penjelasan: Memanggil `print(f"{device.spec.name} dimatikan.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 237:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 238:
Kode:             decision = request_turn_on(home.manager, device.spec.name, home.context(), home.policy)
Penjelasan: Menetapkan variabel `decision` dengan nilai `request_turn_on(home.manager, device.spec.name, home.context(), home.policy)`.

Line 239:
Kode:             print(("Berhasil dinyalakan. " if decision.allowed else "Ditolak. ") + decision.reason)
Penjelasan: Memanggil `print(("Berhasil dinyalakan. " if decision.allowed else "Ditolak. ") + decision.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_appliances`, baris 218-239): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 4: melihat dan mengubah status perangkat (simulasi).

Line 240:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 241:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 242:
Kode: def edit_limit(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `edit_limit` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Mengubah satu batas penggunaan perangkat dan menyimpannya ke data/config.json.

Line 243:
Kode:     """Mengubah satu batas penggunaan perangkat dan menyimpannya ke data/config.json."""
Penjelasan: Bagian docstring `edit_limit`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 244:
Kode:     number = read_int(f"Nomor perangkat (1-{len(home.manager.devices)})", 1)
Penjelasan: Menetapkan variabel `number` dengan nilai `read_int(f"Nomor perangkat (1-{len(home.manager.devices)})", 1)`.

Line 245:
Kode:     if number is None or number > len(home.manager.devices):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `number is None or number > len(home.manager.devices)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 246:
Kode:         print("Dibatalkan atau nomor tidak ada.")
Penjelasan: Memanggil `print("Dibatalkan atau nomor tidak ada.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 247:
Kode:         return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 248:
Kode:     spec = home.manager.devices[number - 1].spec
Penjelasan: Menetapkan variabel `spec` dengan nilai `home.manager.devices[number - 1].spec`.

Line 249:
Kode:     options = {"1": "max_daily_minutes", "2": "max_daily_activations", "3": "inactivity_timeout_minutes"}
Penjelasan: Menetapkan variabel `options` dengan nilai `{"1": "max_daily_minutes", "2": "max_daily_activations", "3": "inactivity_timeout_minutes"}`.

Line 250:
Kode:     print("1. Batas durasi harian (menit)\n2. Batas frekuensi aktivasi/hari\n3. Inactivity timeout (menit)")
Penjelasan: Memanggil `print("1. Batas durasi harian (menit)\n2. Batas frekuensi aktivasi/hari\n3. Inactivity timeout (menit)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 251:
Kode:     field = options[read_choice("Pilih batas: ", list(options))]
Penjelasan: Menetapkan variabel `field` dengan nilai `options[read_choice("Pilih batas: ", list(options))]`.

Line 252:
Kode:     value = read_int("Nilai baru (bilangan bulat > 0)", 1)
Penjelasan: Menetapkan variabel `value` dengan nilai `read_int("Nilai baru (bilangan bulat > 0)", 1)`.

Line 253:
Kode:     if value is None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value is None` bernilai True.

Line 254:
Kode:         return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 255:
Kode:     values = {"max_daily_minutes": spec.limits.max_daily_minutes,
Penjelasan: Menetapkan variabel `values` dengan nilai `{"max_daily_minutes": spec.limits.max_daily_minutes, "max_daily_activations": spec.limits.max_daily_activat...`.

Line 256:
Kode:               "max_daily_activations": spec.limits.max_daily_activations,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 255 (`values = {"max_daily_minutes": spec.limits.max_daily_minu...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 257:
Kode:               "inactivity_timeout_minutes": spec.limits.inactivity_timeout_minutes}
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 255 (`values = {"max_daily_minutes": spec.limits.max_daily_minu...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 258:
Kode:     values[field] = value
Penjelasan: Menetapkan variabel `values[field]` dengan nilai `value`.

Line 259:
Kode:     new_spec = DeviceSpec(spec.name, spec.category, spec.power_w, spec.condition, UsageLimits(**values))
Penjelasan: Menetapkan variabel `new_spec` dengan nilai `DeviceSpec(spec.name, spec.category, spec.power_w, spec.condition, UsageLimits(**values))`.

Line 260:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 261:
Kode:         validate_device_spec(new_spec)
Penjelasan: Memanggil `validate_device_spec(new_spec)` (hasilnya tidak disimpan; yang penting efeknya).

Line 262:
Kode:     except ValueError as error:
Penjelasan: Penangkap kesalahan `except ValueError as error:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 263:
Kode:         print(f"Ditolak: {error}")
Penjelasan: Memanggil `print(f"Ditolak: {error}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 264:
Kode:         return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 265:
Kode:     home.manager.devices[number - 1].spec = new_spec
Penjelasan: Menetapkan variabel `home.manager.devices[number - 1].spec` dengan nilai `new_spec`.

Line 266:
Kode:     home.config.devices[number - 1] = new_spec
Penjelasan: Menetapkan variabel `home.config.devices[number - 1]` dengan nilai `new_spec`.

Line 267:
Kode:     save_config(home.config)
Penjelasan: Memanggil `save_config(home.config)` (hasilnya tidak disimpan; yang penting efeknya).

Line 268:
Kode:     print(f"Batas {field} untuk {spec.name} = {value} (disimpan ke {CONFIG_PATH.name}). "
Penjelasan: Memanggil `print(f"Batas {field} untuk {spec.name} = {value} (disimpan ke {CONFIG_PATH.name}). " "Batas hanya diterapk...` (hasilnya tidak disimpan; yang penting efeknya).

Line 269:
Kode:           "Batas hanya diterapkan kebijakan pada perangkat Non-essential.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 268 (`print(f"Batas {field} untuk {spec.name} = {value} (disimp...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `edit_limit`, baris 242-269): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah satu batas penggunaan perangkat dan menyimpannya ke data/config.json.

Line 270:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 271:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 272:
Kode: def menu_energy(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_energy` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 5: kebijakan hemat energi, waktu simulasi, laporan konsumsi.

Line 273:
Kode:     """Menu 5: kebijakan hemat energi, waktu simulasi, laporan konsumsi."""
Penjelasan: Bagian docstring `menu_energy`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 274:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 275:
Kode:         title("ENERGY MANAGEMENT (SIMULASI)")
Penjelasan: Memanggil `title("ENERGY MANAGEMENT (SIMULASI)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 276:
Kode:         ctx = home.context()
Penjelasan: Menetapkan variabel `ctx` dengan nilai `home.context()`.

Line 277:
Kode:         print("Strategy 1: nonessential_allowed = occupied AND NOT energy_saving_mode")
Penjelasan: Memanggil `print("Strategy 1: nonessential_allowed = occupied AND NOT energy_saving_mode")` (hasilnya tidak disimpan; yang penting efeknya).

Line 278:
Kode:         print(f"  occupied={ctx.occupied} energy_saving_mode={ctx.energy_saving_mode} -> "
Penjelasan: Memanggil `print(f" occupied={ctx.occupied} energy_saving_mode={ctx.energy_saving_mode} -> " f"nonessential_allowed={n...` (hasilnya tidak disimpan; yang penting efeknya).

Line 279:
Kode:               f"nonessential_allowed={nonessential_allowed(ctx, home.policy)}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 278 (`print(f" occupied={ctx.occupied} energy_saving_mode={ctx....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 280:
Kode:         print(f"  Strategy 1 (shutdown): {'ON' if home.policy.shutdown_enabled else 'OFF'} | "
Penjelasan: Memanggil `print(f" Strategy 1 (shutdown): {'ON' if home.policy.shutdown_enabled else 'OFF'} | " f"Strategy 2 (batas p...` (hasilnya tidak disimpan; yang penting efeknya).

Line 281:
Kode:               f"Strategy 2 (batas penggunaan): {'ON' if home.policy.limits_enabled else 'OFF'}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 280 (`print(f" Strategy 1 (shutdown): {'ON' if home.policy.shut...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 282:
Kode:         print(THIN)
Penjelasan: Memanggil `print(THIN)` (hasilnya tidak disimpan; yang penting efeknya).

Line 283:
Kode:         print("1. Lihat perangkat & keputusan    2. Ubah mode hemat energi")
Penjelasan: Memanggil `print("1. Lihat perangkat & keputusan 2. Ubah mode hemat energi")` (hasilnya tidak disimpan; yang penting efeknya).

Line 284:
Kode:         print("3. Saklar Strategy 1              4. Saklar Strategy 2")
Penjelasan: Memanggil `print("3. Saklar Strategy 1 4. Saklar Strategy 2")` (hasilnya tidak disimpan; yang penting efeknya).

Line 285:
Kode:         print("5. Majukan waktu simulasi (menit) 6. Laporan konsumsi hari ini")
Penjelasan: Memanggil `print("5. Majukan waktu simulasi (menit) 6. Laporan konsumsi hari ini")` (hasilnya tidak disimpan; yang penting efeknya).

Line 286:
Kode:         print("7. Ubah batas penggunaan          8. Hari baru (reset penghitung)")
Penjelasan: Memanggil `print("7. Ubah batas penggunaan 8. Hari baru (reset penghitung)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 287:
Kode:         print("9. Bandingkan skenario energi     0. Kembali")
Penjelasan: Memanggil `print("9. Bandingkan skenario energi 0. Kembali")` (hasilnya tidak disimpan; yang penting efeknya).

Line 288:
Kode:         choice = read_choice("Pilih: ", [str(i) for i in range(10)])
Penjelasan: Menetapkan variabel `choice` dengan nilai `read_choice("Pilih: ", [str(i) for i in range(10)])`.

Line 289:
Kode:         if choice == "0":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "0"` bernilai True.

Line 290:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 291:
Kode:         if choice == "1":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "1"` bernilai True.

Line 292:
Kode:             print_devices(home)
Penjelasan: Memanggil `print_devices(home)` (hasilnya tidak disimpan; yang penting efeknya).

Line 293:
Kode:         elif choice == "2":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "2"` bernilai True.

Line 294:
Kode:             value = read_bool("Mode hemat energi")
Penjelasan: Menetapkan variabel `value` dengan nilai `read_bool("Mode hemat energi")`.

Line 295:
Kode:             if value is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 296:
Kode:                 home.state.energy_saving_mode = value
Penjelasan: Menetapkan variabel `home.state.energy_saving_mode` dengan nilai `value`.

Line 297:
Kode:                 show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Line 298:
Kode:         elif choice == "3":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "3"` bernilai True.

Line 299:
Kode:             home.policy.shutdown_enabled = not home.policy.shutdown_enabled
Penjelasan: Menetapkan variabel `home.policy.shutdown_enabled` dengan nilai `not home.policy.shutdown_enabled`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 300:
Kode:             show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Line 301:
Kode:         elif choice == "4":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "4"` bernilai True.

Line 302:
Kode:             home.policy.limits_enabled = not home.policy.limits_enabled
Penjelasan: Menetapkan variabel `home.policy.limits_enabled` dengan nilai `not home.policy.limits_enabled`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 303:
Kode:             show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Line 304:
Kode:         elif choice == "5":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "5"` bernilai True.

Line 305:
Kode:             minutes = read_int("Berapa menit dimajukan", 0)
Penjelasan: Menetapkan variabel `minutes` dengan nilai `read_int("Berapa menit dimajukan", 0)`.

Line 306:
Kode:             if minutes is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `minutes is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 307:
Kode:                 for _ in range(minutes):
Penjelasan: Perulangan for: variabel `_` mengambil tiap elemen dari `range(minutes)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 308:
Kode:                     home.manager.advance_minutes(1)
Penjelasan: Memanggil `home.manager.advance_minutes(1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 309:
Kode:                     show_messages(home.refresh())
Penjelasan: Memanggil `show_messages(home.refresh())` (hasilnya tidak disimpan; yang penting efeknya).

Line 310:
Kode:                 print(f"Waktu simulasi maju {minutes} menit.")
Penjelasan: Memanggil `print(f"Waktu simulasi maju {minutes} menit.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 311:
Kode:         elif choice == "6":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "6"` bernilai True.

Line 312:
Kode:             for d in home.manager.devices:
Penjelasan: Perulangan for: variabel `d` mengambil tiap elemen dari `home.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 313:
Kode:                 print(f"{d.spec.name:<21}{d.minutes_today:>5} menit  {device_energy_kwh(d):8.4f} kWh")
Penjelasan: Memanggil `print(f"{d.spec.name:<21}{d.minutes_today:>5} menit {device_energy_kwh(d):8.4f} kWh")` (hasilnya tidak disimpan; yang penting efeknya).

Line 314:
Kode:             print(f"{'TOTAL':<21}{'':>12}{total_energy_kwh(home.manager):8.4f} kWh  (simulasi)")
Penjelasan: Memanggil `print(f"{'TOTAL':<21}{'':>12}{total_energy_kwh(home.manager):8.4f} kWh (simulasi)")` (hasilnya tidak disimpan; yang penting efeknya).

Line 315:
Kode:         elif choice == "7":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "7"` bernilai True.

Line 316:
Kode:             edit_limit(home)
Penjelasan: Memanggil `edit_limit(home)` (hasilnya tidak disimpan; yang penting efeknya).

Line 317:
Kode:         elif choice == "8":
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `choice == "8"` bernilai True.

Line 318:
Kode:             home.manager.reset_day()
Penjelasan: Memanggil `home.manager.reset_day()` (hasilnya tidak disimpan; yang penting efeknya).

Line 319:
Kode:             print("Penghitung harian di-reset.")
Penjelasan: Memanggil `print("Penghitung harian di-reset.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 320:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 321:
Kode:             print(research.format_experiment_3(research.run_experiment_3(home.config)))
Penjelasan: Memanggil `print(research.format_experiment_3(research.run_experiment_3(home.config)))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_energy`, baris 272-321): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 5: kebijakan hemat energi, waktu simulasi, laporan konsumsi.

Line 322:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 323:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 324:
Kode: def menu_boolean(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_boolean` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 6: demonstrasi enam operator Boolean.

Line 325:
Kode:     """Menu 6: demonstrasi enam operator Boolean."""
Penjelasan: Bagian docstring `menu_boolean`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 326:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 327:
Kode:         title("BOOLEAN OPERATIONS DEMONSTRATION")
Penjelasan: Memanggil `title("BOOLEAN OPERATIONS DEMONSTRATION")` (hasilnya tidak disimpan; yang penting efeknya).

Line 328:
Kode:         for number, name in enumerate(OPERATOR_NAMES, 1):
Penjelasan: Perulangan for: variabel `(number, name)` mengambil tiap elemen dari `enumerate(OPERATOR_NAMES, 1)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 329:
Kode:             print(f"{number}. {name}")
Penjelasan: Memanggil `print(f"{number}. {name}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 330:
Kode:         print("7. Tampilkan semua tabel kebenaran\n0. Kembali")
Penjelasan: Memanggil `print("7. Tampilkan semua tabel kebenaran\n0. Kembali")` (hasilnya tidak disimpan; yang penting efeknya).

Line 331:
Kode:         choice = read_choice("Pilih: ", [str(i) for i in range(8)])
Penjelasan: Menetapkan variabel `choice` dengan nilai `read_choice("Pilih: ", [str(i) for i in range(8)])`.

Line 332:
Kode:         if choice == "0":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "0"` bernilai True.

Line 333:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 334:
Kode:         if choice == "7":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "7"` bernilai True.

Line 335:
Kode:             for name in OPERATOR_NAMES:
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `OPERATOR_NAMES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 336:
Kode:                 print(f"\n{name}\n{format_truth_table(name)}")
Penjelasan: Memanggil `print(f"\n{name}\n{format_truth_table(name)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 337:
Kode:             continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 338:
Kode:         name = OPERATOR_NAMES[int(choice) - 1]
Penjelasan: Menetapkan variabel `name` dengan nilai `OPERATOR_NAMES[int(choice) - 1]`.

Line 339:
Kode:         values: List[bool] = []
Penjelasan: Mendeklarasikan variabel `values` bertipe `List[bool]` dengan nilai awal `[]`.

Line 340:
Kode:         for label in ["A", "B"][:operator_arity(name)]:
Penjelasan: Perulangan for: variabel `label` mengambil tiap elemen dari `["A", "B"][:operator_arity(name)]`, dan blok di bawahnya diulang untuk tiap elemen.

Line 341:
Kode:             value = read_bool(f"Nilai {label}")
Penjelasan: Menetapkan variabel `value` dengan nilai `read_bool(f"Nilai {label}")`.

Line 342:
Kode:             if value is None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `value is None` bernilai True.

Line 343:
Kode:                 break
Penjelasan: Menghentikan perulangan terdekat.

Line 344:
Kode:             values.append(value)
Penjelasan: Memanggil `values.append(value)` (hasilnya tidak disimpan; yang penting efeknya).

Line 345:
Kode:         if len(values) == operator_arity(name):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `len(values) == operator_arity(name)` bernilai True.

Line 346:
Kode:             shown = ", ".join(f"{int(v)}" for v in values)
Penjelasan: Menetapkan variabel `shown` dengan nilai `", ".join(f"{int(v)}" for v in values)`.

Line 347:
Kode:             print(f"\n{name}({shown}) = {int(evaluate_operator(name, *values))}")
Penjelasan: Memanggil `print(f"\n{name}({shown}) = {int(evaluate_operator(name, *values))}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 348:
Kode:             print(format_truth_table(name))
Penjelasan: Memanggil `print(format_truth_table(name))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `menu_boolean`, baris 324-348): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 6: demonstrasi enam operator Boolean.

Line 349:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 350:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 351:
Kode: def menu_research(home: SmartHome) -> None:
Penjelasan: Mendefinisikan fungsi `menu_research` dengan parameter: home: SmartHome dan tipe kembalian `None`. Tujuan: Menu 7: menjalankan mini research dan menyimpan CSV.

Line 352:
Kode:     """Menu 7: menjalankan mini research dan menyimpan CSV."""
Penjelasan: Bagian docstring `menu_research`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 353:
Kode:     title("MINI RESEARCH & SIMULATION REPORT")
Penjelasan: Memanggil `title("MINI RESEARCH & SIMULATION REPORT")` (hasilnya tidak disimpan; yang penting efeknya).

Line 354:
Kode:     print(research.run_all(home.config))
Penjelasan: Memanggil `print(research.run_all(home.config))` (hasilnya tidak disimpan; yang penting efeknya).

Line 355:
Kode:     read_text("\nTekan Enter untuk kembali...")
Penjelasan: Memanggil `read_text("\nTekan Enter untuk kembali...")` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Hubungan antarbaris (fungsi `menu_research`, baris 351-355): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menu 7: menjalankan mini research dan menyimpan CSV.

Line 356:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 357:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 358:
Kode: def main() -> None:
Penjelasan: Mendefinisikan fungsi `main` dengan parameter: (tanpa parameter) dan tipe kembalian `None`. Tujuan: Memuat konfigurasi lalu menjalankan loop menu utama.

Line 359:
Kode:     """Memuat konfigurasi lalu menjalankan loop menu utama."""
Penjelasan: Bagian docstring `main`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 360:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 361:
Kode:         config = load_config()
Penjelasan: Menetapkan variabel `config` dengan nilai `load_config()`.

Line 362:
Kode:     except ValueError as error:
Penjelasan: Penangkap kesalahan `except ValueError as error:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 363:
Kode:         print(f"Peringatan: {error}\nMemakai konfigurasi default.")
Penjelasan: Memanggil `print(f"Peringatan: {error}\nMemakai konfigurasi default.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 364:
Kode:         config = default_config()
Penjelasan: Menetapkan variabel `config` dengan nilai `default_config()`.

Line 365:
Kode:     home = SmartHome(config)
Penjelasan: Menetapkan variabel `home` dengan nilai `SmartHome(config)`.

Line 366:
Kode:     actions = {"1": menu_sensors, "2": menu_security, "3": menu_lighting, "4": menu_appliances,
Penjelasan: Menetapkan variabel `actions` dengan nilai `{"1": menu_sensors, "2": menu_security, "3": menu_lighting, "4": menu_appliances, "5": menu_energy, "6": me...`.

Line 367:
Kode:                "5": menu_energy, "6": menu_boolean, "7": menu_research}
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 366 (`actions = {"1": menu_sensors, "2": menu_security, "3": me...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 368:
Kode:     while True:
Penjelasan: Perulangan while: blok di bawahnya diulang selama `True` bernilai True.

Line 369:
Kode:         title("SMART HOME AUTOMATION SYSTEM")
Penjelasan: Memanggil `title("SMART HOME AUTOMATION SYSTEM")` (hasilnya tidak disimpan; yang penting efeknya).

Line 370:
Kode:         print("1. Home Sensor Configuration\n2. Security System\n3. Lighting Automation\n"
Penjelasan: Memanggil `print("1. Home Sensor Configuration\n2. Security System\n3. Lighting Automation\n" "4. Home Appliances\n5. ...` (hasilnya tidak disimpan; yang penting efeknya).

Line 371:
Kode:               "4. Home Appliances\n5. Energy Management\n6. Boolean Operations Demonstration\n"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 370 (`print("1. Home Sensor Configuration\n2. Security System\n...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 372:
Kode:               "7. Mini Research & Simulation Report\n8. Exit")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 370 (`print("1. Home Sensor Configuration\n2. Security System\n...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 373:
Kode:         choice = read_choice("\nSelect menu: ", [str(i) for i in range(1, 9)])
Penjelasan: Menetapkan variabel `choice` dengan nilai `read_choice("\nSelect menu: ", [str(i) for i in range(1, 9)])`.

Line 374:
Kode:         if choice == "8":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `choice == "8"` bernilai True.

Line 375:
Kode:             print("Terima kasih.")
Penjelasan: Memanggil `print("Terima kasih.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 376:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 377:
Kode:         actions[choice](home)
Penjelasan: Memanggil `actions[choice](home)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `main`, baris 358-377): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memuat konfigurasi lalu menjalankan loop menu utama.

Line 378:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 379:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 380:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 381:
Kode:     main()
Penjelasan: Memanggil `main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## gui.py

~~~~text
File: gui.py

Line 1:
Kode: """GUI desktop (Tkinter/ttk) untuk simulasi Smart Home Automation.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Peran file ini: lapisan presentasi + interaksi di atas simulasi yang SUDAH ADA.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode: Tidak ada logika Boolean, kebijakan energi, atau aturan keamanan yang
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode: diimplementasikan ulang di sini -- semua keputusan tetap dijalankan oleh
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode: modul asli (security.py, lighting.py, energy_manager.py, sensors.py,
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: appliances.py, boolean_operations.py) lewat kelas SmartHome di main.py.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: Jalankan dengan:  python gui.py
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 10:
Kode: CLI tetap berjalan seperti biasa: python main.py
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 11:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: import tkinter as tk
Penjelasan: Mengimpor modul: tkinter.

Line 14:
Kode: from collections import deque
Penjelasan: Mengimpor deque dari modul `collections`.

Line 15:
Kode: from datetime import datetime
Penjelasan: Mengimpor datetime dari modul `datetime`.

Line 16:
Kode: from tkinter import font as tkfont, messagebox, ttk
Penjelasan: Mengimpor font, messagebox, ttk dari modul `tkinter`.

Line 17:
Kode: from typing import Any, Callable, Dict, List, Optional, Tuple
Penjelasan: Mengimpor Any, Callable, Dict, List, Optional, Tuple dari modul `typing`.

Line 18:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 19:
Kode: import energy_manager as em
Penjelasan: Mengimpor modul: energy_manager.

Line 20:
Kode: from appliances import Appliance
Penjelasan: Mengimpor Appliance dari modul `appliances`.

Line 21:
Kode: from boolean_operations import (OPERATOR_NAMES, evaluate_operator, operator_arity,
Penjelasan: Mengimpor OPERATOR_NAMES, evaluate_operator, operator_arity, truth_table dari modul `boolean_operations`.

Line 22:
Kode:                                 truth_table)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 21 (`from boolean_operations import (OPERATOR_NAMES, evaluate_...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 23:
Kode: from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL, CATEGORY_NON_ESSENTIAL,
Penjelasan: Mengimpor CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL, CATEGORY_NON_ESSENTIAL, default_config, load_config dari modul `config`.

Line 24:
Kode:                     default_config, load_config)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENT...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 25:
Kode: from energy_manager import (nonessential_allowed, request_turn_on, total_energy_kwh,
Penjelasan: Mengimpor nonessential_allowed, request_turn_on, total_energy_kwh, usage_flags dari modul `energy_manager`.

Line 26:
Kode:                             usage_flags)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 25 (`from energy_manager import (nonessential_allowed, request...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 27:
Kode: from lighting import LightingMode, evaluate_lighting
Penjelasan: Mengimpor LightingMode, evaluate_lighting dari modul `lighting`.

Line 28:
Kode: from main import SmartHome
Penjelasan: Mengimpor SmartHome dari modul `main`.

Line 29:
Kode: from security import evaluate_security
Penjelasan: Mengimpor evaluate_security dari modul `security`.

Line 30:
Kode: from sensors import diagnostics_incomplete, door_mismatch, no_activity
Penjelasan: Mengimpor diagnostics_incomplete, door_mismatch, no_activity dari modul `sensors`.

Line 31:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 32:
Kode: # ---------------------------------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 33:
Kode: # Tema visual (dark-first, aksen cyan, hijau/amber/merah untuk status)
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 34:
Kode: # ---------------------------------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 35:
Kode: BG = "#0b1420"
Penjelasan: Menetapkan konstanta/variabel modul `BG` dengan nilai `"#0b1420"`.

Line 36:
Kode: PANEL = "#131e2a"
Penjelasan: Menetapkan konstanta/variabel modul `PANEL` dengan nilai `"#131e2a"`.

Line 37:
Kode: PANEL_ALT = "#182534"
Penjelasan: Menetapkan konstanta/variabel modul `PANEL_ALT` dengan nilai `"#182534"`.

Line 38:
Kode: BORDER = "#243546"
Penjelasan: Menetapkan konstanta/variabel modul `BORDER` dengan nilai `"#243546"`.

Line 39:
Kode: BORDER_SOFT = "#1c2b3a"
Penjelasan: Menetapkan konstanta/variabel modul `BORDER_SOFT` dengan nilai `"#1c2b3a"`.

Line 40:
Kode: TEXT = "#e8f0f8"
Penjelasan: Menetapkan konstanta/variabel modul `TEXT` dengan nilai `"#e8f0f8"`.

Line 41:
Kode: MUTED = "#93a7bd"
Penjelasan: Menetapkan konstanta/variabel modul `MUTED` dengan nilai `"#93a7bd"`.

Line 42:
Kode: DIM = "#7c90a6"  # 5.1:1 pada PANEL -> lolos WCAG AA untuk teks normal
Penjelasan: Menetapkan konstanta/variabel modul `DIM` dengan nilai `"#7c90a6"`.

Line 43:
Kode: ACCENT = "#38bdf8"
Penjelasan: Menetapkan konstanta/variabel modul `ACCENT` dengan nilai `"#38bdf8"`.

Line 44:
Kode: ACCENT_SOFT = "#0e3a4d"
Penjelasan: Menetapkan konstanta/variabel modul `ACCENT_SOFT` dengan nilai `"#0e3a4d"`.

Line 45:
Kode: OK = "#34d399"
Penjelasan: Menetapkan konstanta/variabel modul `OK` dengan nilai `"#34d399"`.

Line 46:
Kode: OK_SOFT = "#123a2e"
Penjelasan: Menetapkan konstanta/variabel modul `OK_SOFT` dengan nilai `"#123a2e"`.

Line 47:
Kode: WARN = "#fbbf24"
Penjelasan: Menetapkan konstanta/variabel modul `WARN` dengan nilai `"#fbbf24"`.

Line 48:
Kode: WARN_SOFT = "#3a2f11"
Penjelasan: Menetapkan konstanta/variabel modul `WARN_SOFT` dengan nilai `"#3a2f11"`.

Line 49:
Kode: DANGER = "#f87171"
Penjelasan: Menetapkan konstanta/variabel modul `DANGER` dengan nilai `"#f87171"`.

Line 50:
Kode: DANGER_SOFT = "#3f1f1f"
Penjelasan: Menetapkan konstanta/variabel modul `DANGER_SOFT` dengan nilai `"#3f1f1f"`.

Line 51:
Kode: NEUTRAL_SOFT = "#1d2b3b"
Penjelasan: Menetapkan konstanta/variabel modul `NEUTRAL_SOFT` dengan nilai `"#1d2b3b"`.

Line 52:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 53:
Kode: FONTS: Dict[str, Tuple] = {}
Penjelasan: Mendeklarasikan variabel `FONTS` bertipe `Dict[str, Tuple]` dengan nilai awal `{}`.

Line 54:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 55:
Kode: PAGES: List[Tuple[str, str]] = [
Penjelasan: Mendeklarasikan variabel `PAGES` bertipe `List[Tuple[str, str]]` dengan nilai awal `[ ("dashboard", "Dashboard"), ("settings", "Pengaturan"), ("logic", "Logika & Demonstrasi"), ]`.

Line 56:
Kode:     ("dashboard", "Dashboard"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 55 (`PAGES: List[Tuple[str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 57:
Kode:     ("settings", "Pengaturan"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 55 (`PAGES: List[Tuple[str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 58:
Kode:     ("logic", "Logika & Demonstrasi"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 55 (`PAGES: List[Tuple[str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 59:
Kode: ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 55 (`PAGES: List[Tuple[str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 60:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 61:
Kode: SENSOR_ROWS: List[Tuple[str, str, str, str]] = [
Penjelasan: Mendeklarasikan variabel `SENSOR_ROWS` bertipe `List[Tuple[str, str, str, str]]` dengan nilai awal `[ # (field, label, teks saat True, teks saat False) ("door_open", "Sensor pintu utama", "TERBUKA", "TERTUTU...`.

Line 62:
Kode:     # (field, label, teks saat True, teks saat False)
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 63:
Kode:     ("door_open", "Sensor pintu utama", "TERBUKA", "TERTUTUP"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 64:
Kode:     ("door_open_redundant", "Sensor pintu redundan", "TERBUKA", "TERTUTUP"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 65:
Kode:     ("motion_detected", "Sensor gerak", "TERDETEKSI", "TIDAK TERDETEKSI"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 66:
Kode:     ("motion_sensor_online", "Sensor gerak online", "ONLINE", "OFFLINE"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 67:
Kode:     ("occupied", "Ruangan ditempati", "DITEMPATI", "KOSONG"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 68:
Kode:     ("dark", "Ruangan gelap", "GELAP", "TERANG"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 69:
Kode: ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 61 (`SENSOR_ROWS: List[Tuple[str, str, str, str]] = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 70:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 71:
Kode: OPERATOR_INFO: Dict[str, str] = {
Penjelasan: Mendeklarasikan variabel `OPERATOR_INFO` bertipe `Dict[str, str]` dengan nilai awal `{ "AND": "AND bernilai TRUE hanya jika SEMUA masukan TRUE. " "Dipakai sistem untuk alarm (mode_keamanan AND...`.

Line 72:
Kode:     "AND": "AND bernilai TRUE hanya jika SEMUA masukan TRUE. "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 73:
Kode:            "Dipakai sistem untuk alarm (mode_keamanan AND aktivitas) "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 74:
Kode:            "dan lampu otomatis (occupied AND dark).",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 75:
Kode:     "OR": "OR bernilai TRUE jika MINIMAL SATU masukan TRUE. "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 76:
Kode:           "Dipakai untuk mendeteksi aktivitas: pintu terbuka OR gerakan.",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 77:
Kode:     "NOT": "NOT membalik satu nilai masukan. "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 78:
Kode:            "Dipakai kebijakan hemat energi: NOT energy_saving_mode.",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 79:
Kode:     "XOR": "XOR bernilai TRUE jika kedua masukan BERBEDA. "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 80:
Kode:            "Dipakai HANYA sebagai diagnostik: membandingkan sensor pintu utama "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 81:
Kode:            "dengan sensor pintu redundan. Bukan keputusan aktuator.",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 82:
Kode:     "NAND": "NAND adalah kebalikan AND (FALSE hanya jika semua TRUE). "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 83:
Kode:             "Dipakai HANYA sebagai diagnostik kelengkapan sensor.",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 84:
Kode:     "NOR": "NOR adalah kebalikan OR (TRUE hanya jika semua FALSE). "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 85:
Kode:            "Dipakai HANYA sebagai diagnostik: 'tidak ada aktivitas sama sekali'.",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 86:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 71 (`OPERATOR_INFO: Dict[str, str] = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 87:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 88:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 89:
Kode: def init_fonts(root: tk.Misc) -> None:
Penjelasan: Mendefinisikan fungsi `init_fonts` dengan parameter: root: tk.Misc dan tipe kembalian `None`. Tujuan: Memilih font yang tersedia di sistem, lalu menyiapkan ukuran tiap peran.

Line 90:
Kode:     """Memilih font yang tersedia di sistem, lalu menyiapkan ukuran tiap peran."""
Penjelasan: Bagian docstring `init_fonts`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 91:
Kode:     families = set(tkfont.families(root))
Penjelasan: Menetapkan variabel `families` dengan nilai `set(tkfont.families(root))`.

Line 92:
Kode:     sans = next((f for f in ("Inter", "Segoe UI", "Ubuntu", "Noto Sans",
Penjelasan: Menetapkan variabel `sans` dengan nilai `next((f for f in ("Inter", "Segoe UI", "Ubuntu", "Noto Sans", "DejaVu Sans", "Helvetica") if f in families)...`.

Line 93:
Kode:                              "DejaVu Sans", "Helvetica") if f in families), "TkDefaultFont")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 92 (`sans = next((f for f in ("Inter", "Segoe UI", "Ubuntu", "...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 94:
Kode:     mono = next((f for f in ("JetBrains Mono", "Fira Code", "DejaVu Sans Mono",
Penjelasan: Menetapkan variabel `mono` dengan nilai `next((f for f in ("JetBrains Mono", "Fira Code", "DejaVu Sans Mono", "Ubuntu Mono", "Courier New") if f in ...`.

Line 95:
Kode:                              "Ubuntu Mono", "Courier New") if f in families), "TkFixedFont")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 94 (`mono = next((f for f in ("JetBrains Mono", "Fira Code", "...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 96:
Kode:     # Ukuran font NEGATIF = piksel, bukan poin. Ini penting: pada display HiDPI
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 97:
Kode:     # tk scaling bisa 2.6+, sehingga ukuran poin membesar 2-3x dan layout pecah.
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 98:
Kode:     FONTS.update({
Penjelasan: Memanggil `FONTS.update({ "title": (sans, -23, "bold"), "h2": (sans, -14, "bold"), "body": (sans, -13), "body_bold": (...` (hasilnya tidak disimpan; yang penting efeknya).

Line 99:
Kode:         "title": (sans, -23, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 100:
Kode:         "h2": (sans, -14, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 101:
Kode:         "body": (sans, -13),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 102:
Kode:         "body_bold": (sans, -13, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 103:
Kode:         "small": (sans, -11),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 104:
Kode:         "caption": (sans, -10, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 105:
Kode:         "pill": (sans, -10, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 106:
Kode:         "value": (sans, -24, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 107:
Kode:         "mono": (mono, -11),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 108:
Kode:         "mono_big": (mono, -17, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 109:
Kode:         "nav": (sans, -14, "bold"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 110:
Kode:     })
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 98 (`FONTS.update({`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `init_fonts`, baris 89-110): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memilih font yang tersedia di sistem, lalu menyiapkan ukuran tiap peran.

Line 111:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 112:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 113:
Kode: def setup_styles(root: tk.Misc) -> None:
Penjelasan: Mendefinisikan fungsi `setup_styles` dengan parameter: root: tk.Misc dan tipe kembalian `None`. Tujuan: Menyiapkan tema ttk 'clam' dengan warna gelap yang konsisten.

Line 114:
Kode:     """Menyiapkan tema ttk 'clam' dengan warna gelap yang konsisten."""
Penjelasan: Bagian docstring `setup_styles`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 115:
Kode:     style = ttk.Style(root)
Penjelasan: Menetapkan variabel `style` dengan nilai `ttk.Style(root)`.

Line 116:
Kode:     try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 117:
Kode:         style.theme_use("clam")
Penjelasan: Memanggil `style.theme_use("clam")` (hasilnya tidak disimpan; yang penting efeknya).

Line 118:
Kode:     except tk.TclError:
Penjelasan: Penangkap kesalahan `except tk.TclError:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 119:
Kode:         pass
Penjelasan: Pernyataan kosong; tidak melakukan apa pun.

Line 120:
Kode:     style.configure(".", background=BG, foreground=TEXT, font=FONTS["body"])
Penjelasan: Memanggil `style.configure(".", background=BG, foreground=TEXT, font=FONTS["body"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 121:
Kode:     style.configure("TFrame", background=BG)
Penjelasan: Memanggil `style.configure("TFrame", background=BG)` (hasilnya tidak disimpan; yang penting efeknya).

Line 122:
Kode:     style.configure("TLabel", background=BG, foreground=TEXT, font=FONTS["body"])
Penjelasan: Memanggil `style.configure("TLabel", background=BG, foreground=TEXT, font=FONTS["body"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 123:
Kode:     style.configure("Card.TFrame", background=PANEL)
Penjelasan: Memanggil `style.configure("Card.TFrame", background=PANEL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 124:
Kode:     style.configure("TButton", background=PANEL_ALT, foreground=TEXT, borderwidth=0,
Penjelasan: Memanggil `style.configure("TButton", background=PANEL_ALT, foreground=TEXT, borderwidth=0, focusthickness=0, padding=...` (hasilnya tidak disimpan; yang penting efeknya).

Line 125:
Kode:                     focusthickness=0, padding=(12, 7), font=FONTS["body_bold"])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 124 (`style.configure("TButton", background=PANEL_ALT, foregrou...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 126:
Kode:     style.map("TButton",
Penjelasan: Memanggil `style.map("TButton", background=[("pressed", ACCENT_SOFT), ("active", "#223449")], foreground=[("disabled",...` (hasilnya tidak disimpan; yang penting efeknya).

Line 127:
Kode:               background=[("pressed", ACCENT_SOFT), ("active", "#223449")],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 126 (`style.map("TButton",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 128:
Kode:               foreground=[("disabled", DIM)])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 126 (`style.map("TButton",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 129:
Kode:     style.configure("Accent.TButton", background=ACCENT_SOFT, foreground=ACCENT)
Penjelasan: Memanggil `style.configure("Accent.TButton", background=ACCENT_SOFT, foreground=ACCENT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 130:
Kode:     style.map("Accent.TButton", background=[("active", "#12506a")])
Penjelasan: Memanggil `style.map("Accent.TButton", background=[("active", "#12506a")])` (hasilnya tidak disimpan; yang penting efeknya).

Line 131:
Kode:     style.configure("Danger.TButton", background=DANGER_SOFT, foreground=DANGER)
Penjelasan: Memanggil `style.configure("Danger.TButton", background=DANGER_SOFT, foreground=DANGER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 132:
Kode:     style.map("Danger.TButton", background=[("active", "#552525")])
Penjelasan: Memanggil `style.map("Danger.TButton", background=[("active", "#552525")])` (hasilnya tidak disimpan; yang penting efeknya).

Line 133:
Kode:     style.configure("Ghost.TButton", background=PANEL, foreground=MUTED)
Penjelasan: Memanggil `style.configure("Ghost.TButton", background=PANEL, foreground=MUTED)` (hasilnya tidak disimpan; yang penting efeknya).

Line 134:
Kode:     style.map("Ghost.TButton", background=[("active", PANEL_ALT)], foreground=[("active", TEXT)])
Penjelasan: Memanggil `style.map("Ghost.TButton", background=[("active", PANEL_ALT)], foreground=[("active", TEXT)])` (hasilnya tidak disimpan; yang penting efeknya).

Line 135:
Kode:     style.configure("TRadiobutton", background=PANEL, foreground=MUTED,
Penjelasan: Memanggil `style.configure("TRadiobutton", background=PANEL, foreground=MUTED, font=FONTS["body_bold"], padding=(6, 4))` (hasilnya tidak disimpan; yang penting efeknya).

Line 136:
Kode:                     font=FONTS["body_bold"], padding=(6, 4))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 135 (`style.configure("TRadiobutton", background=PANEL, foregro...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 137:
Kode:     style.map("TRadiobutton",
Penjelasan: Memanggil `style.map("TRadiobutton", background=[("active", PANEL_ALT)], foreground=[("selected", ACCENT), ("active", ...` (hasilnya tidak disimpan; yang penting efeknya).

Line 138:
Kode:               background=[("active", PANEL_ALT)],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 137 (`style.map("TRadiobutton",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 139:
Kode:               foreground=[("selected", ACCENT), ("active", TEXT)])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 137 (`style.map("TRadiobutton",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 140:
Kode:     style.configure("Treeview", background=PANEL_ALT, fieldbackground=PANEL_ALT,
Penjelasan: Memanggil `style.configure("Treeview", background=PANEL_ALT, fieldbackground=PANEL_ALT, foreground=TEXT, borderwidth=0...` (hasilnya tidak disimpan; yang penting efeknya).

Line 141:
Kode:                     foreground=TEXT, borderwidth=0, rowheight=24, font=FONTS["mono"])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 140 (`style.configure("Treeview", background=PANEL_ALT, fieldba...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 142:
Kode:     style.configure("Treeview.Heading", background=PANEL, foreground=MUTED,
Penjelasan: Memanggil `style.configure("Treeview.Heading", background=PANEL, foreground=MUTED, borderwidth=0, font=FONTS["caption"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 143:
Kode:                     borderwidth=0, font=FONTS["caption"])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 142 (`style.configure("Treeview.Heading", background=PANEL, for...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 144:
Kode:     style.map("Treeview", background=[("selected", ACCENT_SOFT)],
Penjelasan: Memanggil `style.map("Treeview", background=[("selected", ACCENT_SOFT)], foreground=[("selected", ACCENT)])` (hasilnya tidak disimpan; yang penting efeknya).

Line 145:
Kode:               foreground=[("selected", ACCENT)])
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 144 (`style.map("Treeview", background=[("selected", ACCENT_SOF...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 146:
Kode:     style.map("Treeview.Heading", background=[("active", PANEL)])
Penjelasan: Memanggil `style.map("Treeview.Heading", background=[("active", PANEL)])` (hasilnya tidak disimpan; yang penting efeknya).

Line 147:
Kode:     style.configure("Vertical.TScrollbar", background=PANEL_ALT, troughcolor=BG,
Penjelasan: Memanggil `style.configure("Vertical.TScrollbar", background=PANEL_ALT, troughcolor=BG, borderwidth=0, arrowcolor=MUTE...` (hasilnya tidak disimpan; yang penting efeknya).

Line 148:
Kode:                     borderwidth=0, arrowcolor=MUTED, width=10)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 147 (`style.configure("Vertical.TScrollbar", background=PANEL_A...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 149:
Kode:     style.configure("TSpinbox", fieldbackground=PANEL_ALT, background=PANEL_ALT,
Penjelasan: Memanggil `style.configure("TSpinbox", fieldbackground=PANEL_ALT, background=PANEL_ALT, foreground=TEXT, arrowcolor=MU...` (hasilnya tidak disimpan; yang penting efeknya).

Line 150:
Kode:                     foreground=TEXT, arrowcolor=MUTED, borderwidth=0, padding=4)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 149 (`style.configure("TSpinbox", fieldbackground=PANEL_ALT, ba...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 151:
Kode:     style.configure("TSeparator", background=BORDER_SOFT)
Penjelasan: Memanggil `style.configure("TSeparator", background=BORDER_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `setup_styles`, baris 113-151): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyiapkan tema ttk 'clam' dengan warna gelap yang konsisten.

Line 152:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 153:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 154:
Kode: def pill(parent: tk.Misc, text: str = "", fg: str = MUTED, bg: str = NEUTRAL_SOFT) -> tk.Label:
Penjelasan: Mendefinisikan fungsi `pill` dengan parameter: parent: tk.Misc, text: str='', fg: str=MUTED, bg: str=NEUTRAL_SOFT dan tipe kembalian `tk.Label`. Tujuan: Label kecil berbentuk 'badge' status.

Line 155:
Kode:     """Label kecil berbentuk 'badge' status."""
Penjelasan: Bagian docstring `pill`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 156:
Kode:     return tk.Label(parent, text=text, fg=fg, bg=bg, font=FONTS["pill"], padx=8, pady=2)
Penjelasan: Mengembalikan hasil ekspresi `tk.Label(parent, text=text, fg=fg, bg=bg, font=FONTS["pill"], padx=8, pady=2)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `pill`, baris 154-156): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Label kecil berbentuk 'badge' status.

Line 157:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 158:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 159:
Kode: def set_pill(label: Any, text: str, fg: str, bg: str) -> None:
Penjelasan: Mendefinisikan fungsi `set_pill` dengan parameter: label: Any, text: str, fg: str, bg: str dan tipe kembalian `None`. Tujuan: Memperbarui isi badge status.

Line 160:
Kode:     """Memperbarui isi badge status."""
Penjelasan: Bagian docstring `set_pill`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 161:
Kode:     label.configure(text=text, fg=fg, bg=bg)
Penjelasan: Memanggil `label.configure(text=text, fg=fg, bg=bg)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `set_pill`, baris 159-161): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memperbarui isi badge status.

Line 162:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 163:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 164:
Kode: def wrap_paragraph(label: tk.Label, container: Optional[tk.Misc] = None,
Penjelasan: Mendefinisikan fungsi `wrap_paragraph` dengan parameter: label: tk.Label, container: Optional[tk.Misc]=None, pad: int=34 dan tipe kembalian `tk.Label`. Tujuan: Membuat label paragraf membungkus teks sesuai lebar kontainernya.

Line 165:
Kode:                    pad: int = 34) -> tk.Label:
Penjelasan: Lanjutan header yang dimulai pada baris 164: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 166:
Kode:     """Membuat label paragraf membungkus teks sesuai lebar kontainernya.
Penjelasan: Bagian docstring `wrap_paragraph`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 167:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 168:
Kode:     Wraplength statis membuat label meminta lebar lebih besar dari jendela,
Penjelasan: Bagian docstring `wrap_paragraph`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 169:
Kode:     sehingga teks terpotong. Di sini wraplength dihitung dari lebar kontainer
Penjelasan: Bagian docstring `wrap_paragraph`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 170:
Kode:     (yang ditentukan layout, bukan isi label), jadi tidak ada osilasi layout.
Penjelasan: Bagian docstring `wrap_paragraph`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 171:
Kode:     """
Penjelasan: Bagian docstring `wrap_paragraph`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 172:
Kode:     holder = container if container is not None else label.master
Penjelasan: Menetapkan variabel `holder` dengan nilai `container if container is not None else label.master`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 173:
Kode:     if int(label.cget("wraplength")) == 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `int(label.cget("wraplength")) == 0` bernilai True.

Line 174:
Kode:         label.configure(wraplength=280)
Penjelasan: Memanggil `label.configure(wraplength=280)` (hasilnya tidak disimpan; yang penting efeknya).

Line 175:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 176:
Kode:     def on_configure(event: "tk.Event") -> None:
Penjelasan: Mendefinisikan fungsi `on_configure` dengan parameter: event: 'tk.Event' dan tipe kembalian `None`.

Line 177:
Kode:         width = max(event.width - pad, 90)
Penjelasan: Menetapkan variabel `width` dengan nilai `max(event.width - pad, 90)`.

Line 178:
Kode:         if label.winfo_exists() and int(label.cget("wraplength")) != width:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `label.winfo_exists() and int(label.cget("wraplength")) != width` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 179:
Kode:             label.configure(wraplength=width)
Penjelasan: Memanggil `label.configure(wraplength=width)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_configure`, baris 176-179): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 180:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 181:
Kode:     holder.bind("<Configure>", on_configure, add="+")
Penjelasan: Memanggil `holder.bind("<Configure>", on_configure, add="+")` (hasilnya tidak disimpan; yang penting efeknya).

Line 182:
Kode:     return label
Penjelasan: Mengembalikan hasil ekspresi `label` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `wrap_paragraph`, baris 164-182): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membuat label paragraf membungkus teks sesuai lebar kontainernya.

Line 183:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 184:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 185:
Kode: def text_label(parent: tk.Misc, text: str, **kwargs) -> tk.Label:
Penjelasan: Mendefinisikan fungsi `text_label` dengan parameter: parent: tk.Misc, text: str, **kwargs dan tipe kembalian `tk.Label`. Tujuan: Label teks biasa dengan default tema gelap.

Line 186:
Kode:     """Label teks biasa dengan default tema gelap."""
Penjelasan: Bagian docstring `text_label`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 187:
Kode:     options = {"bg": PANEL, "fg": TEXT, "font": FONTS["body"], "anchor": "w", "justify": "left"}
Penjelasan: Menetapkan variabel `options` dengan nilai `{"bg": PANEL, "fg": TEXT, "font": FONTS["body"], "anchor": "w", "justify": "left"}`.

Line 188:
Kode:     options.update(kwargs)
Penjelasan: Memanggil `options.update(kwargs)` (hasilnya tidak disimpan; yang penting efeknya).

Line 189:
Kode:     return tk.Label(parent, text=text, **options)
Penjelasan: Mengembalikan hasil ekspresi `tk.Label(parent, text=text, **options)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `text_label`, baris 185-189): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Label teks biasa dengan default tema gelap.

Line 190:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 191:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 192:
Kode: class Toggle(tk.Canvas):
Penjelasan: Mendefinisikan class `Toggle` turunan tk.Canvas. Tujuan: Saklar ON/OFF sederhana berbasis Canvas (pengganti checkbox).

Line 193:
Kode:     """Saklar ON/OFF sederhana berbasis Canvas (pengganti checkbox)."""
Penjelasan: Bagian docstring `Toggle`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 194:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 195:
Kode:     def __init__(self, parent: tk.Misc, value: bool = False,
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, parent: tk.Misc, value: bool=False, command: Optional[Callable[[bool], None]]=None, bg: str=PANEL, width: int=46, height: int=22 dan tipe kembalian `None`.

Line 196:
Kode:                  command: Optional[Callable[[bool], None]] = None,
Penjelasan: Lanjutan header yang dimulai pada baris 195: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 197:
Kode:                  bg: str = PANEL, width: int = 46, height: int = 22) -> None:
Penjelasan: Lanjutan header yang dimulai pada baris 195: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 198:
Kode:         super().__init__(parent, width=width, height=height, bg=bg,
Penjelasan: Memanggil `super().__init__(parent, width=width, height=height, bg=bg, highlightthickness=0, bd=0, cursor="hand2")` (hasilnya tidak disimpan; yang penting efeknya).

Line 199:
Kode:                          highlightthickness=0, bd=0, cursor="hand2")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 198 (`super().__init__(parent, width=width, height=height, bg=bg,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 200:
Kode:         # catatan: atribut Tk seperti self._w JANGAN ditimpa (path widget internal)
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 201:
Kode:         self._tw, self._th = width, height
Penjelasan: Menetapkan variabel `(self._tw, self._th)` dengan nilai `width, height`.

Line 202:
Kode:         self._value = bool(value)
Penjelasan: Menetapkan variabel `self._value` dengan nilai `bool(value)`.

Line 203:
Kode:         self._command = command
Penjelasan: Menetapkan variabel `self._command` dengan nilai `command`.

Line 204:
Kode:         self._track = self.create_oval(0, 0, height, height, width=0)
Penjelasan: Menetapkan variabel `self._track` dengan nilai `self.create_oval(0, 0, height, height, width=0)`.

Line 205:
Kode:         self._track2 = self.create_rectangle(height / 2, 0, width - height / 2, height, width=0)
Penjelasan: Menetapkan variabel `self._track2` dengan nilai `self.create_rectangle(height / 2, 0, width - height / 2, height, width=0)`.

Line 206:
Kode:         self._track3 = self.create_oval(width - height, 0, width, height, width=0)
Penjelasan: Menetapkan variabel `self._track3` dengan nilai `self.create_oval(width - height, 0, width, height, width=0)`.

Line 207:
Kode:         self._knob = self.create_oval(0, 0, 0, 0, width=0, fill="#ffffff")
Penjelasan: Menetapkan variabel `self._knob` dengan nilai `self.create_oval(0, 0, 0, 0, width=0, fill="#ffffff")`.

Line 208:
Kode:         self.bind("<Button-1>", self._on_click)
Penjelasan: Memanggil `self.bind("<Button-1>", self._on_click)` (hasilnya tidak disimpan; yang penting efeknya).

Line 209:
Kode:         self._render()
Penjelasan: Memanggil `self._render()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `__init__`, baris 195-209): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 210:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 211:
Kode:     def _render(self) -> None:
Penjelasan: Mendefinisikan fungsi `_render` dengan parameter: self dan tipe kembalian `None`.

Line 212:
Kode:         fill = ACCENT if self._value else "#2c3d51"
Penjelasan: Menetapkan variabel `fill` dengan nilai `ACCENT if self._value else "#2c3d51"`.

Line 213:
Kode:         for item in (self._track, self._track2, self._track3):
Penjelasan: Perulangan for: variabel `item` mengambil tiap elemen dari `(self._track, self._track2, self._track3)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 214:
Kode:             self.itemconfigure(item, fill=fill)
Penjelasan: Memanggil `self.itemconfigure(item, fill=fill)` (hasilnya tidak disimpan; yang penting efeknya).

Line 215:
Kode:         pad = 3
Penjelasan: Menetapkan variabel `pad` dengan nilai `3`.

Line 216:
Kode:         d = self._th - 2 * pad
Penjelasan: Menetapkan variabel `d` dengan nilai `self._th - 2 * pad`.

Line 217:
Kode:         x = (self._tw - self._th + pad) if self._value else pad
Penjelasan: Menetapkan variabel `x` dengan nilai `(self._tw - self._th + pad) if self._value else pad`.

Line 218:
Kode:         self.coords(self._knob, x, pad, x + d, pad + d)
Penjelasan: Memanggil `self.coords(self._knob, x, pad, x + d, pad + d)` (hasilnya tidak disimpan; yang penting efeknya).

Line 219:
Kode:         self.itemconfigure(self._knob, fill="#0b1420" if self._value else "#8ba0b8")
Penjelasan: Memanggil `self.itemconfigure(self._knob, fill="#0b1420" if self._value else "#8ba0b8")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_render`, baris 211-219): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 220:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 221:
Kode:     def _on_click(self, _event: "tk.Event") -> None:
Penjelasan: Mendefinisikan fungsi `_on_click` dengan parameter: self, _event: 'tk.Event' dan tipe kembalian `None`.

Line 222:
Kode:         self._value = not self._value
Penjelasan: Menetapkan variabel `self._value` dengan nilai `not self._value`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 223:
Kode:         self._render()
Penjelasan: Memanggil `self._render()` (hasilnya tidak disimpan; yang penting efeknya).

Line 224:
Kode:         if self._command is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._command is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 225:
Kode:             self._command(self._value)
Penjelasan: Memanggil `self._command(self._value)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_on_click`, baris 221-225): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 226:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 227:
Kode:     def set(self, value: bool, emit: bool = False) -> None:
Penjelasan: Mendefinisikan fungsi `set` dengan parameter: self, value: bool, emit: bool=False dan tipe kembalian `None`. Tujuan: Mengubah nilai saklar; emit=False agar tidak memicu callback (hindari loop).

Line 228:
Kode:         """Mengubah nilai saklar; emit=False agar tidak memicu callback (hindari loop)."""
Penjelasan: Bagian docstring `set`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 229:
Kode:         if self._value == bool(value):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._value == bool(value)` bernilai True.

Line 230:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 231:
Kode:         self._value = bool(value)
Penjelasan: Menetapkan variabel `self._value` dengan nilai `bool(value)`.

Line 232:
Kode:         self._render()
Penjelasan: Memanggil `self._render()` (hasilnya tidak disimpan; yang penting efeknya).

Line 233:
Kode:         if emit and self._command is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `emit and self._command is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 234:
Kode:             self._command(self._value)
Penjelasan: Memanggil `self._command(self._value)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `set`, baris 227-234): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah nilai saklar; emit=False agar tidak memicu callback (hindari loop).

Line 235:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 236:
Kode:     def get(self) -> bool:
Penjelasan: Mendefinisikan fungsi `get` dengan parameter: self dan tipe kembalian `bool`.

Line 237:
Kode:         return self._value
Penjelasan: Mengembalikan hasil ekspresi `self._value` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `get`, baris 236-237): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 238:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 239:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 240:
Kode: class ScrollableFrame(tk.Frame):
Penjelasan: Mendefinisikan class `ScrollableFrame` turunan tk.Frame. Tujuan: Area halaman yang bisa digulir vertikal; scrollbar hanya tampil bila perlu.

Line 241:
Kode:     """Area halaman yang bisa digulir vertikal; scrollbar hanya tampil bila perlu."""
Penjelasan: Bagian docstring `ScrollableFrame`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 242:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 243:
Kode:     def __init__(self, parent: tk.Misc, bg: str = BG) -> None:
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, parent: tk.Misc, bg: str=BG dan tipe kembalian `None`.

Line 244:
Kode:         super().__init__(parent, bg=bg)
Penjelasan: Memanggil `super().__init__(parent, bg=bg)` (hasilnya tidak disimpan; yang penting efeknya).

Line 245:
Kode:         self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
Penjelasan: Menetapkan variabel `self.canvas` dengan nilai `tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)`.

Line 246:
Kode:         self.vbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
Penjelasan: Menetapkan variabel `self.vbar` dengan nilai `ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)`.

Line 247:
Kode:         self.canvas.configure(yscrollcommand=self._on_scroll)
Penjelasan: Memanggil `self.canvas.configure(yscrollcommand=self._on_scroll)` (hasilnya tidak disimpan; yang penting efeknya).

Line 248:
Kode:         self.canvas.grid(row=0, column=0, sticky="nsew")
Penjelasan: Memanggil `self.canvas.grid(row=0, column=0, sticky="nsew")` (hasilnya tidak disimpan; yang penting efeknya).

Line 249:
Kode:         self.grid_rowconfigure(0, weight=1)
Penjelasan: Memanggil `self.grid_rowconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 250:
Kode:         self.grid_columnconfigure(0, weight=1)
Penjelasan: Memanggil `self.grid_columnconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 251:
Kode:         self.inner = tk.Frame(self.canvas, bg=bg)
Penjelasan: Menetapkan variabel `self.inner` dengan nilai `tk.Frame(self.canvas, bg=bg)`.

Line 252:
Kode:         self._window = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
Penjelasan: Menetapkan variabel `self._window` dengan nilai `self.canvas.create_window((0, 0), window=self.inner, anchor="nw")`.

Line 253:
Kode:         self._vbar_shown = False
Penjelasan: Menetapkan variabel `self._vbar_shown` dengan nilai `False`.

Line 254:
Kode:         self.inner.bind("<Configure>", self._on_inner)
Penjelasan: Memanggil `self.inner.bind("<Configure>", self._on_inner)` (hasilnya tidak disimpan; yang penting efeknya).

Line 255:
Kode:         self.canvas.bind("<Configure>", self._on_canvas)
Penjelasan: Memanggil `self.canvas.bind("<Configure>", self._on_canvas)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `__init__`, baris 243-255): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 256:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 257:
Kode:     def _on_inner(self, _event: "tk.Event") -> None:
Penjelasan: Mendefinisikan fungsi `_on_inner` dengan parameter: self, _event: 'tk.Event' dan tipe kembalian `None`.

Line 258:
Kode:         self.canvas.configure(scrollregion=self.canvas.bbox("all"))
Penjelasan: Memanggil `self.canvas.configure(scrollregion=self.canvas.bbox("all"))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_on_inner`, baris 257-258): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 259:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 260:
Kode:     def _on_canvas(self, event: "tk.Event") -> None:
Penjelasan: Mendefinisikan fungsi `_on_canvas` dengan parameter: self, event: 'tk.Event' dan tipe kembalian `None`.

Line 261:
Kode:         self.canvas.itemconfigure(self._window, width=event.width)
Penjelasan: Memanggil `self.canvas.itemconfigure(self._window, width=event.width)` (hasilnya tidak disimpan; yang penting efeknya).

Line 262:
Kode:         self._sync_scrollbar()
Penjelasan: Memanggil `self._sync_scrollbar()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_on_canvas`, baris 260-262): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 263:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 264:
Kode:     def _on_scroll(self, first: float, last: float) -> None:
Penjelasan: Mendefinisikan fungsi `_on_scroll` dengan parameter: self, first: float, last: float dan tipe kembalian `None`.

Line 265:
Kode:         self.vbar.set(first, last)
Penjelasan: Memanggil `self.vbar.set(first, last)` (hasilnya tidak disimpan; yang penting efeknya).

Line 266:
Kode:         self._sync_scrollbar()
Penjelasan: Memanggil `self._sync_scrollbar()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_on_scroll`, baris 264-266): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 267:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 268:
Kode:     def _sync_scrollbar(self) -> None:
Penjelasan: Mendefinisikan fungsi `_sync_scrollbar` dengan parameter: self dan tipe kembalian `None`. Tujuan: Menampilkan scrollbar hanya ketika isi lebih tinggi dari viewport.

Line 269:
Kode:         """Menampilkan scrollbar hanya ketika isi lebih tinggi dari viewport."""
Penjelasan: Bagian docstring `_sync_scrollbar`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 270:
Kode:         needed = self.inner.winfo_reqheight() > self.canvas.winfo_height() + 2
Penjelasan: Menetapkan variabel `needed` dengan nilai `self.inner.winfo_reqheight() > self.canvas.winfo_height() + 2`.

Line 271:
Kode:         if needed and not self._vbar_shown:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `needed and not self._vbar_shown` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 272:
Kode:             self.vbar.grid(row=0, column=1, sticky="ns")
Penjelasan: Memanggil `self.vbar.grid(row=0, column=1, sticky="ns")` (hasilnya tidak disimpan; yang penting efeknya).

Line 273:
Kode:             self._vbar_shown = True
Penjelasan: Menetapkan variabel `self._vbar_shown` dengan nilai `True`.

Line 274:
Kode:         elif not needed and self._vbar_shown:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `not needed and self._vbar_shown` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 275:
Kode:             self.vbar.grid_remove()
Penjelasan: Memanggil `self.vbar.grid_remove()` (hasilnya tidak disimpan; yang penting efeknya).

Line 276:
Kode:             self._vbar_shown = False
Penjelasan: Menetapkan variabel `self._vbar_shown` dengan nilai `False`.

Line 277:
Kode:             self.canvas.yview_moveto(0)
Penjelasan: Memanggil `self.canvas.yview_moveto(0)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_sync_scrollbar`, baris 268-277): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menampilkan scrollbar hanya ketika isi lebih tinggi dari viewport.

Line 278:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 279:
Kode:     def scroll(self, units: int) -> None:
Penjelasan: Mendefinisikan fungsi `scroll` dengan parameter: self, units: int dan tipe kembalian `None`.

Line 280:
Kode:         self.canvas.yview_scroll(units, "units")
Penjelasan: Memanggil `self.canvas.yview_scroll(units, "units")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `scroll`, baris 279-280): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 281:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 282:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 283:
Kode: class Card(tk.Frame):
Penjelasan: Mendefinisikan class `Card` turunan tk.Frame. Tujuan: Kartu panel dengan judul dan isi.

Line 284:
Kode:     """Kartu panel dengan judul dan isi."""
Penjelasan: Bagian docstring `Card`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 285:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 286:
Kode:     def __init__(self, parent: tk.Misc, title: str = "", subtitle: str = "",
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, parent: tk.Misc, title: str='', subtitle: str='', accent: str=BORDER dan tipe kembalian `None`.

Line 287:
Kode:                  accent: str = BORDER) -> None:
Penjelasan: Lanjutan header yang dimulai pada baris 286: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 288:
Kode:         super().__init__(parent, bg=PANEL, highlightbackground=accent, highlightthickness=1, bd=0)
Penjelasan: Memanggil `super().__init__(parent, bg=PANEL, highlightbackground=accent, highlightthickness=1, bd=0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 289:
Kode:         self.body = tk.Frame(self, bg=PANEL)
Penjelasan: Menetapkan variabel `self.body` dengan nilai `tk.Frame(self, bg=PANEL)`.

Line 290:
Kode:         self.body.pack(fill="both", expand=True, padx=16, pady=14)
Penjelasan: Memanggil `self.body.pack(fill="both", expand=True, padx=16, pady=14)` (hasilnya tidak disimpan; yang penting efeknya).

Line 291:
Kode:         if title:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `title` bernilai True.

Line 292:
Kode:             head = tk.Frame(self.body, bg=PANEL)
Penjelasan: Menetapkan variabel `head` dengan nilai `tk.Frame(self.body, bg=PANEL)`.

Line 293:
Kode:             head.pack(fill="x", anchor="w")
Penjelasan: Memanggil `head.pack(fill="x", anchor="w")` (hasilnya tidak disimpan; yang penting efeknya).

Line 294:
Kode:             tk.Label(head, text=title.upper(), bg=PANEL, fg=MUTED,
Penjelasan: Memanggil `tk.Label(head, text=title.upper(), bg=PANEL, fg=MUTED, font=FONTS["caption"]).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 295:
Kode:                      font=FONTS["caption"]).pack(side="left")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 294 (`tk.Label(head, text=title.upper(), bg=PANEL, fg=MUTED,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 296:
Kode:         if subtitle:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `subtitle` bernilai True.

Line 297:
Kode:             wrap_paragraph(tk.Label(self.body, text=subtitle, bg=PANEL, fg=DIM,
Penjelasan: Memanggil `wrap_paragraph(tk.Label(self.body, text=subtitle, bg=PANEL, fg=DIM, font=FONTS["small"], justify="left", an...` (hasilnya tidak disimpan; yang penting efeknya).

Line 298:
Kode:                                     font=FONTS["small"], justify="left", anchor="w"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 297 (`wrap_paragraph(tk.Label(self.body, text=subtitle, bg=PANE...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 299:
Kode:                            self.body).pack(fill="x", pady=(4, 10))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 297 (`wrap_paragraph(tk.Label(self.body, text=subtitle, bg=PANE...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 300:
Kode:         elif title:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `title` bernilai True.

Line 301:
Kode:             tk.Frame(self.body, bg=PANEL, height=10).pack(fill="x")
Penjelasan: Memanggil `tk.Frame(self.body, bg=PANEL, height=10).pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `__init__`, baris 286-301): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 302:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 303:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 304:
Kode: class SmartHomeApp:
Penjelasan: Mendefinisikan class `SmartHomeApp`. Tujuan: Jendela utama: navigasi tiga halaman + sinkronisasi dengan SmartHome.

Line 305:
Kode:     """Jendela utama: navigasi tiga halaman + sinkronisasi dengan SmartHome."""
Penjelasan: Bagian docstring `SmartHomeApp`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 306:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 307:
Kode:     def __init__(self, root: tk.Tk) -> None:
Penjelasan: Mendefinisikan fungsi `__init__` dengan parameter: self, root: tk.Tk dan tipe kembalian `None`.

Line 308:
Kode:         self.root = root
Penjelasan: Menetapkan variabel `self.root` dengan nilai `root`.

Line 309:
Kode:         self.home = self._new_home()
Penjelasan: Menetapkan variabel `self.home` dengan nilai `self._new_home()`.

Line 310:
Kode:         self.events: deque = deque(maxlen=60)
Penjelasan: Mendeklarasikan variabel `self.events` bertipe `deque` dengan nilai awal `deque(maxlen=60)`.

Line 311:
Kode:         self._active_page = "dashboard"
Penjelasan: Menetapkan variabel `self._active_page` dengan nilai `"dashboard"`.

Line 312:
Kode:         self._suppress = False
Penjelasan: Menetapkan variabel `self._suppress` dengan nilai `False`.

Line 313:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 314:
Kode:         root.title("Smart Home Automation — Simulasi Aljabar Boolean")
Penjelasan: Memanggil `root.title("Smart Home Automation — Simulasi Aljabar Boolean")` (hasilnya tidak disimpan; yang penting efeknya).

Line 315:
Kode:         root.configure(bg=BG)
Penjelasan: Memanggil `root.configure(bg=BG)` (hasilnya tidak disimpan; yang penting efeknya).

Line 316:
Kode:         root.geometry("1180x780")
Penjelasan: Memanggil `root.geometry("1180x780")` (hasilnya tidak disimpan; yang penting efeknya).

Line 317:
Kode:         root.minsize(1040, 660)
Penjelasan: Memanggil `root.minsize(1040, 660)` (hasilnya tidak disimpan; yang penting efeknya).

Line 318:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 319:
Kode:         init_fonts(root)
Penjelasan: Memanggil `init_fonts(root)` (hasilnya tidak disimpan; yang penting efeknya).

Line 320:
Kode:         setup_styles(root)
Penjelasan: Memanggil `setup_styles(root)` (hasilnya tidak disimpan; yang penting efeknya).

Line 321:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 322:
Kode:         self._build_shell()
Penjelasan: Memanggil `self._build_shell()` (hasilnya tidak disimpan; yang penting efeknya).

Line 323:
Kode:         self._build_dashboard()
Penjelasan: Memanggil `self._build_dashboard()` (hasilnya tidak disimpan; yang penting efeknya).

Line 324:
Kode:         self._build_settings()
Penjelasan: Memanggil `self._build_settings()` (hasilnya tidak disimpan; yang penting efeknya).

Line 325:
Kode:         self._build_logic()
Penjelasan: Memanggil `self._build_logic()` (hasilnya tidak disimpan; yang penting efeknya).

Line 326:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 327:
Kode:         self._log("Sesi GUI dimulai. Konfigurasi dimuat dari data/config.json.")
Penjelasan: Memanggil `self._log("Sesi GUI dimulai. Konfigurasi dimuat dari data/config.json.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 328:
Kode:         self.refresh_all()
Penjelasan: Memanggil `self.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Line 329:
Kode:         self.show_page("dashboard")
Penjelasan: Memanggil `self.show_page("dashboard")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `__init__`, baris 307-329): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 330:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 331:
Kode:     # -- state -------------------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 332:
Kode:     def _new_home(self) -> SmartHome:
Penjelasan: Mendefinisikan fungsi `_new_home` dengan parameter: self dan tipe kembalian `SmartHome`. Tujuan: Membangun SmartHome baru dari konfigurasi tersimpan (fallback: default).

Line 333:
Kode:         """Membangun SmartHome baru dari konfigurasi tersimpan (fallback: default)."""
Penjelasan: Bagian docstring `_new_home`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 334:
Kode:         try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 335:
Kode:             config = load_config()
Penjelasan: Menetapkan variabel `config` dengan nilai `load_config()`.

Line 336:
Kode:         except ValueError as error:
Penjelasan: Penangkap kesalahan `except ValueError as error:`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 337:
Kode:             print(f"Peringatan: {error} -- memakai konfigurasi default.")
Penjelasan: Memanggil `print(f"Peringatan: {error} -- memakai konfigurasi default.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 338:
Kode:             config = default_config()
Penjelasan: Menetapkan variabel `config` dengan nilai `default_config()`.

Line 339:
Kode:         return SmartHome(config)
Penjelasan: Mengembalikan hasil ekspresi `SmartHome(config)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_new_home`, baris 332-339): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membangun SmartHome baru dari konfigurasi tersimpan (fallback: default).

Line 340:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 341:
Kode:     def _log(self, message: str) -> None:
Penjelasan: Mendefinisikan fungsi `_log` dengan parameter: self, message: str dan tipe kembalian `None`.

Line 342:
Kode:         self.events.appendleft((datetime.now().strftime("%H:%M:%S"), message))
Penjelasan: Memanggil `self.events.appendleft((datetime.now().strftime("%H:%M:%S"), message))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_log`, baris 341-342): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 343:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 344:
Kode:     def _apply(self, action: Callable[[], Optional[str]]) -> None:
Penjelasan: Mendefinisikan fungsi `_apply` dengan parameter: self, action: Callable[[], Optional[str]] dan tipe kembalian `None`. Tujuan: Menjalankan perubahan state lewat API simulasi, lalu menyegarkan UI.

Line 345:
Kode:         """Menjalankan perubahan state lewat API simulasi, lalu menyegarkan UI."""
Penjelasan: Bagian docstring `_apply`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 346:
Kode:         self._suppress = True
Penjelasan: Menetapkan variabel `self._suppress` dengan nilai `True`.

Line 347:
Kode:         try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 348:
Kode:             note = action()
Penjelasan: Menetapkan variabel `note` dengan nilai `action()`.

Line 349:
Kode:         finally:
Penjelasan: Blok finally: selalu dijalankan setelah try/except.

Line 350:
Kode:             self._suppress = False
Penjelasan: Menetapkan variabel `self._suppress` dengan nilai `False`.

Line 351:
Kode:         messages = self.home.refresh()
Penjelasan: Menetapkan variabel `messages` dengan nilai `self.home.refresh()`.

Line 352:
Kode:         if note:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `note` bernilai True.

Line 353:
Kode:             self._log(note)
Penjelasan: Memanggil `self._log(note)` (hasilnya tidak disimpan; yang penting efeknya).

Line 354:
Kode:         for message in messages:
Penjelasan: Perulangan for: variabel `message` mengambil tiap elemen dari `messages`, dan blok di bawahnya diulang untuk tiap elemen.

Line 355:
Kode:             self._log(message)
Penjelasan: Memanggil `self._log(message)` (hasilnya tidak disimpan; yang penting efeknya).

Line 356:
Kode:         self.refresh_all()
Penjelasan: Memanggil `self.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_apply`, baris 344-356): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menjalankan perubahan state lewat API simulasi, lalu menyegarkan UI.

Line 357:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 358:
Kode:     # -- kerangka: sidebar + area halaman ----------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 359:
Kode:     def _build_shell(self) -> None:
Penjelasan: Mendefinisikan fungsi `_build_shell` dengan parameter: self dan tipe kembalian `None`.

Line 360:
Kode:         self.root.grid_rowconfigure(0, weight=1)
Penjelasan: Memanggil `self.root.grid_rowconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 361:
Kode:         self.root.grid_columnconfigure(1, weight=1)
Penjelasan: Memanggil `self.root.grid_columnconfigure(1, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 362:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 363:
Kode:         sidebar = tk.Frame(self.root, bg=PANEL, width=214)
Penjelasan: Menetapkan variabel `sidebar` dengan nilai `tk.Frame(self.root, bg=PANEL, width=214)`.

Line 364:
Kode:         sidebar.grid(row=0, column=0, sticky="ns")
Penjelasan: Memanggil `sidebar.grid(row=0, column=0, sticky="ns")` (hasilnya tidak disimpan; yang penting efeknya).

Line 365:
Kode:         sidebar.grid_propagate(False)
Penjelasan: Memanggil `sidebar.grid_propagate(False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 366:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 367:
Kode:         brand = tk.Frame(sidebar, bg=PANEL)
Penjelasan: Menetapkan variabel `brand` dengan nilai `tk.Frame(sidebar, bg=PANEL)`.

Line 368:
Kode:         brand.pack(fill="x", padx=18, pady=(20, 6))
Penjelasan: Memanggil `brand.pack(fill="x", padx=18, pady=(20, 6))` (hasilnya tidak disimpan; yang penting efeknya).

Line 369:
Kode:         tk.Label(brand, text="SMART HOME", bg=PANEL, fg=TEXT, font=FONTS["nav"]).pack(anchor="w")
Penjelasan: Memanggil `tk.Label(brand, text="SMART HOME", bg=PANEL, fg=TEXT, font=FONTS["nav"]).pack(anchor="w")` (hasilnya tidak disimpan; yang penting efeknya).

Line 370:
Kode:         tk.Label(brand, text="Simulasi Aljabar Boolean", bg=PANEL, fg=DIM,
Penjelasan: Memanggil `tk.Label(brand, text="Simulasi Aljabar Boolean", bg=PANEL, fg=DIM, font=FONTS["small"]).pack(anchor="w")` (hasilnya tidak disimpan; yang penting efeknya).

Line 371:
Kode:                  font=FONTS["small"]).pack(anchor="w")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 370 (`tk.Label(brand, text="Simulasi Aljabar Boolean", bg=PANEL...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 372:
Kode:         tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(14, 12))
Penjelasan: Memanggil `tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(14, 12))` (hasilnya tidak disimpan; yang penting efeknya).

Line 373:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 374:
Kode:         self.nav_items: Dict[str, Tuple[tk.Frame, tk.Frame, tk.Label]] = {}
Penjelasan: Mendeklarasikan variabel `self.nav_items` bertipe `Dict[str, Tuple[tk.Frame, tk.Frame, tk.Label]]` dengan nilai awal `{}`.

Line 375:
Kode:         for key, label in PAGES:
Penjelasan: Perulangan for: variabel `(key, label)` mengambil tiap elemen dari `PAGES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 376:
Kode:             item = tk.Frame(sidebar, bg=PANEL, cursor="hand2")
Penjelasan: Menetapkan variabel `item` dengan nilai `tk.Frame(sidebar, bg=PANEL, cursor="hand2")`.

Line 377:
Kode:             item.pack(fill="x", padx=8, pady=2)
Penjelasan: Memanggil `item.pack(fill="x", padx=8, pady=2)` (hasilnya tidak disimpan; yang penting efeknya).

Line 378:
Kode:             bar = tk.Frame(item, bg=PANEL, width=3)
Penjelasan: Menetapkan variabel `bar` dengan nilai `tk.Frame(item, bg=PANEL, width=3)`.

Line 379:
Kode:             bar.pack(side="left", fill="y")
Penjelasan: Memanggil `bar.pack(side="left", fill="y")` (hasilnya tidak disimpan; yang penting efeknya).

Line 380:
Kode:             text = tk.Label(item, text=label, bg=PANEL, fg=MUTED, font=FONTS["body"],
Penjelasan: Menetapkan variabel `text` dengan nilai `tk.Label(item, text=label, bg=PANEL, fg=MUTED, font=FONTS["body"], anchor="w", padx=12, pady=9)`.

Line 381:
Kode:                             anchor="w", padx=12, pady=9)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 380 (`text = tk.Label(item, text=label, bg=PANEL, fg=MUTED, fon...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 382:
Kode:             text.pack(side="left", fill="x", expand=True)
Penjelasan: Memanggil `text.pack(side="left", fill="x", expand=True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 383:
Kode:             for widget in (item, text, bar):
Penjelasan: Perulangan for: variabel `widget` mengambil tiap elemen dari `(item, text, bar)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 384:
Kode:                 widget.bind("<Button-1>", lambda _e, k=key: self.show_page(k))
Penjelasan: Memanggil `widget.bind("<Button-1>", lambda _e, k=key: self.show_page(k))` (hasilnya tidak disimpan; yang penting efeknya).

Line 385:
Kode:             self.nav_items[key] = (item, bar, text)
Penjelasan: Menetapkan variabel `self.nav_items[key]` dengan nilai `(item, bar, text)`.

Line 386:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 387:
Kode:         footer = tk.Frame(sidebar, bg=PANEL)
Penjelasan: Menetapkan variabel `footer` dengan nilai `tk.Frame(sidebar, bg=PANEL)`.

Line 388:
Kode:         footer.pack(side="bottom", fill="x", padx=16, pady=14)
Penjelasan: Memanggil `footer.pack(side="bottom", fill="x", padx=16, pady=14)` (hasilnya tidak disimpan; yang penting efeknya).

Line 389:
Kode:         tk.Frame(footer, bg=BORDER, height=1).pack(fill="x", pady=(0, 10))
Penjelasan: Memanggil `tk.Frame(footer, bg=BORDER, height=1).pack(fill="x", pady=(0, 10))` (hasilnya tidak disimpan; yang penting efeknya).

Line 390:
Kode:         self.footer_state = tk.Label(footer, text="", bg=PANEL, fg=DIM, font=FONTS["small"],
Penjelasan: Menetapkan variabel `self.footer_state` dengan nilai `tk.Label(footer, text="", bg=PANEL, fg=DIM, font=FONTS["small"], justify="left", anchor="w", wraplength=180)`.

Line 391:
Kode:                                      justify="left", anchor="w", wraplength=180)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 390 (`self.footer_state = tk.Label(footer, text="", bg=PANEL, f...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 392:
Kode:         self.footer_state.pack(fill="x")
Penjelasan: Memanggil `self.footer_state.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 393:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 394:
Kode:         self.content = tk.Frame(self.root, bg=BG)
Penjelasan: Menetapkan variabel `self.content` dengan nilai `tk.Frame(self.root, bg=BG)`.

Line 395:
Kode:         self.content.grid(row=0, column=1, sticky="nsew")
Penjelasan: Memanggil `self.content.grid(row=0, column=1, sticky="nsew")` (hasilnya tidak disimpan; yang penting efeknya).

Line 396:
Kode:         self.content.grid_rowconfigure(0, weight=1)
Penjelasan: Memanggil `self.content.grid_rowconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 397:
Kode:         self.content.grid_columnconfigure(0, weight=1)
Penjelasan: Memanggil `self.content.grid_columnconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 398:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 399:
Kode:         self.pages: Dict[str, ScrollableFrame] = {}
Penjelasan: Mendeklarasikan variabel `self.pages` bertipe `Dict[str, ScrollableFrame]` dengan nilai awal `{}`.

Line 400:
Kode:         for key, _label in PAGES:
Penjelasan: Perulangan for: variabel `(key, _label)` mengambil tiap elemen dari `PAGES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 401:
Kode:             page = ScrollableFrame(self.content)
Penjelasan: Menetapkan variabel `page` dengan nilai `ScrollableFrame(self.content)`.

Line 402:
Kode:             page.grid(row=0, column=0, sticky="nsew")
Penjelasan: Memanggil `page.grid(row=0, column=0, sticky="nsew")` (hasilnya tidak disimpan; yang penting efeknya).

Line 403:
Kode:             self.pages[key] = page
Penjelasan: Menetapkan variabel `self.pages[key]` dengan nilai `page`.

Line 404:
Kode:         self.root.bind_all("<Button-4>", lambda _e: self.pages[self._active_page].scroll(-2))
Penjelasan: Memanggil `self.root.bind_all("<Button-4>", lambda _e: self.pages[self._active_page].scroll(-2))` (hasilnya tidak disimpan; yang penting efeknya).

Line 405:
Kode:         self.root.bind_all("<Button-5>", lambda _e: self.pages[self._active_page].scroll(2))
Penjelasan: Memanggil `self.root.bind_all("<Button-5>", lambda _e: self.pages[self._active_page].scroll(2))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_build_shell`, baris 359-405): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 406:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 407:
Kode:     def show_page(self, key: str) -> None:
Penjelasan: Mendefinisikan fungsi `show_page` dengan parameter: self, key: str dan tipe kembalian `None`. Tujuan: Menampilkan satu halaman dan menandai navigasi yang aktif.

Line 408:
Kode:         """Menampilkan satu halaman dan menandai navigasi yang aktif."""
Penjelasan: Bagian docstring `show_page`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 409:
Kode:         self._active_page = key
Penjelasan: Menetapkan variabel `self._active_page` dengan nilai `key`.

Line 410:
Kode:         self.pages[key].tkraise()
Penjelasan: Memanggil `self.pages[key].tkraise()` (hasilnya tidak disimpan; yang penting efeknya).

Line 411:
Kode:         for name, (item, bar, label) in self.nav_items.items():
Penjelasan: Perulangan for: variabel `(name, (item, bar, label))` mengambil tiap elemen dari `self.nav_items.items()`, dan blok di bawahnya diulang untuk tiap elemen.

Line 412:
Kode:             active = name == key
Penjelasan: Menetapkan variabel `active` dengan nilai `name == key`.

Line 413:
Kode:             bar.configure(bg=ACCENT if active else PANEL)
Penjelasan: Memanggil `bar.configure(bg=ACCENT if active else PANEL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 414:
Kode:             label.configure(fg=TEXT if active else MUTED,
Penjelasan: Memanggil `label.configure(fg=TEXT if active else MUTED, bg=PANEL_ALT if active else PANEL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 415:
Kode:                             bg=PANEL_ALT if active else PANEL)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 414 (`label.configure(fg=TEXT if active else MUTED,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 416:
Kode:             item.configure(bg=PANEL_ALT if active else PANEL)
Penjelasan: Memanggil `item.configure(bg=PANEL_ALT if active else PANEL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 417:
Kode:         self.refresh_all()
Penjelasan: Memanggil `self.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `show_page`, baris 407-417): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menampilkan satu halaman dan menandai navigasi yang aktif.

Line 418:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 419:
Kode:     # -- PAGE 1: DASHBOARD --------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 420:
Kode:     def _page_header(self, parent: tk.Misc, title: str, subtitle: str) -> tk.Frame:
Penjelasan: Mendefinisikan fungsi `_page_header` dengan parameter: self, parent: tk.Misc, title: str, subtitle: str dan tipe kembalian `tk.Frame`.

Line 421:
Kode:         head = tk.Frame(parent, bg=BG)
Penjelasan: Menetapkan variabel `head` dengan nilai `tk.Frame(parent, bg=BG)`.

Line 422:
Kode:         head.pack(fill="x", pady=(0, 16))
Penjelasan: Memanggil `head.pack(fill="x", pady=(0, 16))` (hasilnya tidak disimpan; yang penting efeknya).

Line 423:
Kode:         tk.Label(head, text=title, bg=BG, fg=TEXT, font=FONTS["title"]).pack(anchor="w")
Penjelasan: Memanggil `tk.Label(head, text=title, bg=BG, fg=TEXT, font=FONTS["title"]).pack(anchor="w")` (hasilnya tidak disimpan; yang penting efeknya).

Line 424:
Kode:         wrap_paragraph(tk.Label(head, text=subtitle, bg=BG, fg=MUTED, font=FONTS["small"],
Penjelasan: Memanggil `wrap_paragraph(tk.Label(head, text=subtitle, bg=BG, fg=MUTED, font=FONTS["small"], anchor="w", justify="lef...` (hasilnya tidak disimpan; yang penting efeknya).

Line 425:
Kode:                                 anchor="w", justify="left"), head).pack(anchor="w", pady=(2, 0))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 424 (`wrap_paragraph(tk.Label(head, text=subtitle, bg=BG, fg=MU...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 426:
Kode:         return head
Penjelasan: Mengembalikan hasil ekspresi `head` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_page_header`, baris 420-426): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 427:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 428:
Kode:     def _build_dashboard(self) -> None:
Penjelasan: Mendefinisikan fungsi `_build_dashboard` dengan parameter: self dan tipe kembalian `None`.

Line 429:
Kode:         root = self.pages["dashboard"].inner
Penjelasan: Menetapkan variabel `root` dengan nilai `self.pages["dashboard"].inner`.

Line 430:
Kode:         wrap = tk.Frame(root, bg=BG)
Penjelasan: Menetapkan variabel `wrap` dengan nilai `tk.Frame(root, bg=BG)`.

Line 431:
Kode:         wrap.pack(fill="both", expand=True, padx=24, pady=22)
Penjelasan: Memanggil `wrap.pack(fill="both", expand=True, padx=24, pady=22)` (hasilnya tidak disimpan; yang penting efeknya).

Line 432:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 433:
Kode:         head = self._page_header(wrap, "Dashboard", "Ringkasan kondisi simulasi rumah saat ini.")
Penjelasan: Menetapkan variabel `head` dengan nilai `self._page_header(wrap, "Dashboard", "Ringkasan kondisi simulasi rumah saat ini.")`.

Line 434:
Kode:         self.dash_stamp = tk.Label(head, text="", bg=BG, fg=DIM, font=FONTS["small"])
Penjelasan: Menetapkan variabel `self.dash_stamp` dengan nilai `tk.Label(head, text="", bg=BG, fg=DIM, font=FONTS["small"])`.

Line 435:
Kode:         self.dash_stamp.place(relx=1.0, rely=0.0, anchor="ne")
Penjelasan: Memanggil `self.dash_stamp.place(relx=1.0, rely=0.0, anchor="ne")` (hasilnya tidak disimpan; yang penting efeknya).

Line 436:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 437:
Kode:         cards = tk.Frame(wrap, bg=BG)
Penjelasan: Menetapkan variabel `cards` dengan nilai `tk.Frame(wrap, bg=BG)`.

Line 438:
Kode:         cards.pack(fill="x")
Penjelasan: Memanggil `cards.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 439:
Kode:         for index in range(4):
Penjelasan: Perulangan for: variabel `index` mengambil tiap elemen dari `range(4)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 440:
Kode:             cards.grid_columnconfigure(index, weight=1, uniform="stat")
Penjelasan: Memanggil `cards.grid_columnconfigure(index, weight=1, uniform="stat")` (hasilnya tidak disimpan; yang penting efeknya).

Line 441:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 442:
Kode:         self.stat: Dict[str, Tuple[tk.Label, tk.Label, tk.Frame]] = {}
Penjelasan: Mendeklarasikan variabel `self.stat` bertipe `Dict[str, Tuple[tk.Label, tk.Label, tk.Frame]]` dengan nilai awal `{}`.

Line 443:
Kode:         specs = [
Penjelasan: Menetapkan variabel `specs` dengan nilai `[ ("security", "Keamanan"), ("lighting", "Pencahayaan"), ("devices", "Perangkat aktif"), ("energy", "Energi...`.

Line 444:
Kode:             ("security", "Keamanan"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 443 (`specs = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 445:
Kode:             ("lighting", "Pencahayaan"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 443 (`specs = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 446:
Kode:             ("devices", "Perangkat aktif"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 443 (`specs = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 447:
Kode:             ("energy", "Energi (simulasi)"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 443 (`specs = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 448:
Kode:         ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 443 (`specs = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 449:
Kode:         for index, (key, title) in enumerate(specs):
Penjelasan: Perulangan for: variabel `(index, (key, title))` mengambil tiap elemen dari `enumerate(specs)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 450:
Kode:             card = tk.Frame(cards, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
Penjelasan: Menetapkan variabel `card` dengan nilai `tk.Frame(cards, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)`.

Line 451:
Kode:             card.grid(row=0, column=index, sticky="nsew", padx=(0 if index == 0 else 6, 0))
Penjelasan: Memanggil `card.grid(row=0, column=index, sticky="nsew", padx=(0 if index == 0 else 6, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 452:
Kode:             inner = tk.Frame(card, bg=PANEL)
Penjelasan: Menetapkan variabel `inner` dengan nilai `tk.Frame(card, bg=PANEL)`.

Line 453:
Kode:             inner.pack(fill="both", expand=True, padx=14, pady=12)
Penjelasan: Memanggil `inner.pack(fill="both", expand=True, padx=14, pady=12)` (hasilnya tidak disimpan; yang penting efeknya).

Line 454:
Kode:             tk.Label(inner, text=title.upper(), bg=PANEL, fg=MUTED,
Penjelasan: Memanggil `tk.Label(inner, text=title.upper(), bg=PANEL, fg=MUTED, font=FONTS["caption"]).pack(anchor="w")` (hasilnya tidak disimpan; yang penting efeknya).

Line 455:
Kode:                      font=FONTS["caption"]).pack(anchor="w")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 454 (`tk.Label(inner, text=title.upper(), bg=PANEL, fg=MUTED,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 456:
Kode:             value = tk.Label(inner, text="—", bg=PANEL, fg=TEXT, font=FONTS["value"])
Penjelasan: Menetapkan variabel `value` dengan nilai `tk.Label(inner, text="—", bg=PANEL, fg=TEXT, font=FONTS["value"])`.

Line 457:
Kode:             value.pack(anchor="w", pady=(6, 2))
Penjelasan: Memanggil `value.pack(anchor="w", pady=(6, 2))` (hasilnya tidak disimpan; yang penting efeknya).

Line 458:
Kode:             detail = wrap_paragraph(tk.Label(inner, text="", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `detail` dengan nilai `wrap_paragraph(tk.Label(inner, text="", bg=PANEL, fg=DIM, font=FONTS["small"], anchor="w", justify="left"),...`.

Line 459:
Kode:                                              font=FONTS["small"], anchor="w", justify="left"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 458 (`detail = wrap_paragraph(tk.Label(inner, text="", bg=PANEL...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 460:
Kode:                                     inner)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 458 (`detail = wrap_paragraph(tk.Label(inner, text="", bg=PANEL...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 461:
Kode:             detail.pack(anchor="w", fill="x")
Penjelasan: Memanggil `detail.pack(anchor="w", fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 462:
Kode:             self.stat[key] = (value, detail, card)
Penjelasan: Menetapkan variabel `self.stat[key]` dengan nilai `(value, detail, card)`.

Line 463:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 464:
Kode:         mid = tk.Frame(wrap, bg=BG)
Penjelasan: Menetapkan variabel `mid` dengan nilai `tk.Frame(wrap, bg=BG)`.

Line 465:
Kode:         mid.pack(fill="both", expand=True, pady=(16, 0))
Penjelasan: Memanggil `mid.pack(fill="both", expand=True, pady=(16, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 466:
Kode:         mid.grid_columnconfigure(0, weight=1, uniform="mid")
Penjelasan: Memanggil `mid.grid_columnconfigure(0, weight=1, uniform="mid")` (hasilnya tidak disimpan; yang penting efeknya).

Line 467:
Kode:         mid.grid_columnconfigure(1, weight=1, uniform="mid")
Penjelasan: Memanggil `mid.grid_columnconfigure(1, weight=1, uniform="mid")` (hasilnya tidak disimpan; yang penting efeknya).

Line 468:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 469:
Kode:         sensor_card = Card(mid, "Status Sensor", "Sensor yang benar-benar ada pada simulasi.")
Penjelasan: Menetapkan variabel `sensor_card` dengan nilai `Card(mid, "Status Sensor", "Sensor yang benar-benar ada pada simulasi.")`.

Line 470:
Kode:         sensor_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
Penjelasan: Memanggil `sensor_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))` (hasilnya tidak disimpan; yang penting efeknya).

Line 471:
Kode:         self.sensor_pills: Dict[str, tk.Label] = {}
Penjelasan: Mendeklarasikan variabel `self.sensor_pills` bertipe `Dict[str, tk.Label]` dengan nilai awal `{}`.

Line 472:
Kode:         for field, label, _yes, _no in SENSOR_ROWS:
Penjelasan: Perulangan for: variabel `(field, label, _yes, _no)` mengambil tiap elemen dari `SENSOR_ROWS`, dan blok di bawahnya diulang untuk tiap elemen.

Line 473:
Kode:             row = tk.Frame(sensor_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(sensor_card.body, bg=PANEL)`.

Line 474:
Kode:             row.pack(fill="x", pady=3)
Penjelasan: Memanggil `row.pack(fill="x", pady=3)` (hasilnya tidak disimpan; yang penting efeknya).

Line 475:
Kode:             text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")
Penjelasan: Memanggil `text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 476:
Kode:             badge = pill(row)
Penjelasan: Menetapkan variabel `badge` dengan nilai `pill(row)`.

Line 477:
Kode:             badge.pack(side="right")
Penjelasan: Memanggil `badge.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 478:
Kode:             self.sensor_pills[field] = badge
Penjelasan: Menetapkan variabel `self.sensor_pills[field]` dengan nilai `badge`.

Line 479:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 480:
Kode:         status_card = Card(mid, "Status Sistem", "Keputusan yang dihitung modul asli.")
Penjelasan: Menetapkan variabel `status_card` dengan nilai `Card(mid, "Status Sistem", "Keputusan yang dihitung modul asli.")`.

Line 481:
Kode:         status_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
Penjelasan: Memanggil `status_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 482:
Kode:         self.status_rows: Dict[str, Tuple[tk.Misc, tk.Misc]] = {}
Penjelasan: Mendeklarasikan variabel `self.status_rows` bertipe `Dict[str, Tuple[tk.Misc, tk.Misc]]` dengan nilai awal `{}`.

Line 483:
Kode:         for key, label in (("security", "Keamanan"), ("lighting", "Pencahayaan"),
Penjelasan: Perulangan for: variabel `(key, label)` mengambil tiap elemen dari `(("security", "Keamanan"), ("lighting", "Pencahayaan"), ("eco", "Hemat energi"), ("system", "Sistem"))`, dan blok di bawahnya diulang untuk tiap elemen.

Line 484:
Kode:                            ("eco", "Hemat energi"), ("system", "Sistem")):
Penjelasan: Lanjutan header yang dimulai pada baris 483: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 485:
Kode:             row = tk.Frame(status_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(status_card.body, bg=PANEL)`.

Line 486:
Kode:             row.pack(fill="x", pady=3)
Penjelasan: Memanggil `row.pack(fill="x", pady=3)` (hasilnya tidak disimpan; yang penting efeknya).

Line 487:
Kode:             text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")
Penjelasan: Memanggil `text_label(row, label, bg=PANEL, fg=MUTED, font=FONTS["small"]).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 488:
Kode:             badge = pill(row)
Penjelasan: Menetapkan variabel `badge` dengan nilai `pill(row)`.

Line 489:
Kode:             badge.pack(side="right")
Penjelasan: Memanggil `badge.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 490:
Kode:             self.status_rows[key] = (badge, badge)
Penjelasan: Menetapkan variabel `self.status_rows[key]` dengan nilai `(badge, badge)`.

Line 491:
Kode:         self.status_note = wrap_paragraph(text_label(status_card.body, "", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `self.status_note` dengan nilai `wrap_paragraph(text_label(status_card.body, "", bg=PANEL, fg=DIM, font=FONTS["small"]), status_card.body)`.

Line 492:
Kode:                                                     font=FONTS["small"]), status_card.body)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 491 (`self.status_note = wrap_paragraph(text_label(status_card....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 493:
Kode:         self.status_note.pack(fill="x", pady=(8, 0))
Penjelasan: Memanggil `self.status_note.pack(fill="x", pady=(8, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 494:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 495:
Kode:         activity = Card(wrap, "Aktivitas Terakhir", "Perubahan otomatis dari refresh() simulasi.")
Penjelasan: Menetapkan variabel `activity` dengan nilai `Card(wrap, "Aktivitas Terakhir", "Perubahan otomatis dari refresh() simulasi.")`.

Line 496:
Kode:         activity.pack(fill="both", expand=True, pady=(16, 0))
Penjelasan: Memanggil `activity.pack(fill="both", expand=True, pady=(16, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 497:
Kode:         self.activity_text = tk.Text(activity.body, height=8, width=1, bg=PANEL_ALT, fg=TEXT,
Penjelasan: Menetapkan variabel `self.activity_text` dengan nilai `tk.Text(activity.body, height=8, width=1, bg=PANEL_ALT, fg=TEXT, font=FONTS["mono"], bd=0, highlightthickne...`.

Line 498:
Kode:                                      font=FONTS["mono"], bd=0, highlightthickness=0,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 497 (`self.activity_text = tk.Text(activity.body, height=8, wid...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 499:
Kode:                                      padx=10, pady=8, wrap="word")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 497 (`self.activity_text = tk.Text(activity.body, height=8, wid...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 500:
Kode:         self.activity_text.pack(fill="both", expand=True)
Penjelasan: Memanggil `self.activity_text.pack(fill="both", expand=True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 501:
Kode:         self.activity_text.tag_configure("time", foreground=DIM)
Penjelasan: Memanggil `self.activity_text.tag_configure("time", foreground=DIM)` (hasilnya tidak disimpan; yang penting efeknya).

Line 502:
Kode:         self.activity_text.configure(state="disabled")
Penjelasan: Memanggil `self.activity_text.configure(state="disabled")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_build_dashboard`, baris 428-502): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 503:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 504:
Kode:     def update_dashboard(self) -> None:
Penjelasan: Mendefinisikan fungsi `update_dashboard` dengan parameter: self dan tipe kembalian `None`.

Line 505:
Kode:         home = self.home
Penjelasan: Menetapkan variabel `home` dengan nilai `self.home`.

Line 506:
Kode:         state = home.state
Penjelasan: Menetapkan variabel `state` dengan nilai `home.state`.

Line 507:
Kode:         security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
Penjelasan: Menetapkan variabel `security` dengan nilai `evaluate_security(state.security_mode, state.door_open, state.motion_detected)`.

Line 508:
Kode:         lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
Penjelasan: Menetapkan variabel `lighting` dengan nilai `evaluate_lighting(home.mode, state.occupied, state.dark)`.

Line 509:
Kode:         active = [d for d in home.manager.devices if d.is_on]
Penjelasan: Menetapkan variabel `active` dengan nilai `[d for d in home.manager.devices if d.is_on]`.

Line 510:
Kode:         energy = total_energy_kwh(home.manager)
Penjelasan: Menetapkan variabel `energy` dengan nilai `total_energy_kwh(home.manager)`.

Line 511:
Kode:         context = home.context()
Penjelasan: Menetapkan variabel `context` dengan nilai `home.context()`.

Line 512:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 513:
Kode:         # Kartu 1: keamanan
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 514:
Kode:         value, detail, card = self.stat["security"]
Penjelasan: Menetapkan variabel `(value, detail, card)` dengan nilai `self.stat["security"]`.

Line 515:
Kode:         if security.alarm_active:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `security.alarm_active` bernilai True.

Line 516:
Kode:             value.configure(text="ALARM AKTIF", fg=DANGER)
Penjelasan: Memanggil `value.configure(text="ALARM AKTIF", fg=DANGER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 517:
Kode:             card.configure(highlightbackground=DANGER)
Penjelasan: Memanggil `card.configure(highlightbackground=DANGER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 518:
Kode:         elif state.security_mode:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `state.security_mode` bernilai True.

Line 519:
Kode:             value.configure(text="AMAN", fg=OK)
Penjelasan: Memanggil `value.configure(text="AMAN", fg=OK)` (hasilnya tidak disimpan; yang penting efeknya).

Line 520:
Kode:             card.configure(highlightbackground=OK_SOFT)
Penjelasan: Memanggil `card.configure(highlightbackground=OK_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 521:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 522:
Kode:             value.configure(text="NONAKTIF", fg=MUTED)
Penjelasan: Memanggil `value.configure(text="NONAKTIF", fg=MUTED)` (hasilnya tidak disimpan; yang penting efeknya).

Line 523:
Kode:             card.configure(highlightbackground=BORDER)
Penjelasan: Memanggil `card.configure(highlightbackground=BORDER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 524:
Kode:         detail.configure(text=security.reason)
Penjelasan: Memanggil `detail.configure(text=security.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 525:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 526:
Kode:         # Kartu 2: pencahayaan
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 527:
Kode:         value, detail, card = self.stat["lighting"]
Penjelasan: Menetapkan variabel `(value, detail, card)` dengan nilai `self.stat["lighting"]`.

Line 528:
Kode:         value.configure(text="MENYALA" if lighting.lamp_on else "MATI",
Penjelasan: Memanggil `value.configure(text="MENYALA" if lighting.lamp_on else "MATI", fg=ACCENT if lighting.lamp_on else MUTED)` (hasilnya tidak disimpan; yang penting efeknya).

Line 529:
Kode:                         fg=ACCENT if lighting.lamp_on else MUTED)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 528 (`value.configure(text="MENYALA" if lighting.lamp_on else "...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 530:
Kode:         card.configure(highlightbackground=ACCENT_SOFT if lighting.lamp_on else BORDER)
Penjelasan: Memanggil `card.configure(highlightbackground=ACCENT_SOFT if lighting.lamp_on else BORDER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 531:
Kode:         detail.configure(text=f"Mode {home.mode.value} — {lighting.reason}")
Penjelasan: Memanggil `detail.configure(text=f"Mode {home.mode.value} — {lighting.reason}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 532:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 533:
Kode:         # Kartu 3: perangkat aktif
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 534:
Kode:         value, detail, card = self.stat["devices"]
Penjelasan: Menetapkan variabel `(value, detail, card)` dengan nilai `self.stat["devices"]`.

Line 535:
Kode:         total = len(home.manager.devices)
Penjelasan: Menetapkan variabel `total` dengan nilai `len(home.manager.devices)`.

Line 536:
Kode:         value.configure(text=f"{len(active)} / {total}", fg=TEXT)
Penjelasan: Memanggil `value.configure(text=f"{len(active)} / {total}", fg=TEXT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 537:
Kode:         card.configure(highlightbackground=BORDER)
Penjelasan: Memanggil `card.configure(highlightbackground=BORDER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 538:
Kode:         names = ", ".join(d.spec.name for d in active) if active else "Tidak ada perangkat aktif"
Penjelasan: Menetapkan variabel `names` dengan nilai `", ".join(d.spec.name for d in active) if active else "Tidak ada perangkat aktif"`.

Line 539:
Kode:         detail.configure(text=names)
Penjelasan: Memanggil `detail.configure(text=names)` (hasilnya tidak disimpan; yang penting efeknya).

Line 540:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 541:
Kode:         # Kartu 4: energi (SIMULASI)
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 542:
Kode:         value, detail, card = self.stat["energy"]
Penjelasan: Menetapkan variabel `(value, detail, card)` dengan nilai `self.stat["energy"]`.

Line 543:
Kode:         value.configure(text=f"{energy:.4f} kWh", fg=TEXT)
Penjelasan: Memanggil `value.configure(text=f"{energy:.4f} kWh", fg=TEXT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 544:
Kode:         card.configure(highlightbackground=BORDER)
Penjelasan: Memanggil `card.configure(highlightbackground=BORDER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 545:
Kode:         detail.configure(text="Total konsumsi hari simulasi (nilai simulasi, bukan pengukuran listrik).")
Penjelasan: Memanggil `detail.configure(text="Total konsumsi hari simulasi (nilai simulasi, bukan pengukuran listrik).")` (hasilnya tidak disimpan; yang penting efeknya).

Line 546:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 547:
Kode:         # Sensor
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 548:
Kode:         for field, _label, yes, no in SENSOR_ROWS:
Penjelasan: Perulangan for: variabel `(field, _label, yes, no)` mengambil tiap elemen dari `SENSOR_ROWS`, dan blok di bawahnya diulang untuk tiap elemen.

Line 549:
Kode:             on = getattr(state, field)
Penjelasan: Menetapkan variabel `on` dengan nilai `getattr(state, field)`.

Line 550:
Kode:             badge = self.sensor_pills[field]
Penjelasan: Menetapkan variabel `badge` dengan nilai `self.sensor_pills[field]`.

Line 551:
Kode:             if on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `on` bernilai True.

Line 552:
Kode:                 fg, bg = (WARN, WARN_SOFT) if field in ("door_open", "door_open_redundant",
Penjelasan: Menetapkan variabel `(fg, bg)` dengan nilai `(WARN, WARN_SOFT) if field in ("door_open", "door_open_redundant", "motion_detected") else (ACCENT, ACCENT_...`.

Line 553:
Kode:                                                         "motion_detected") else (ACCENT, ACCENT_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 552 (`fg, bg = (WARN, WARN_SOFT) if field in ("door_open", "doo...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 554:
Kode:                 set_pill(badge, yes, fg, bg)
Penjelasan: Memanggil `set_pill(badge, yes, fg, bg)` (hasilnya tidak disimpan; yang penting efeknya).

Line 555:
Kode:             else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 556:
Kode:                 set_pill(badge, no, MUTED, NEUTRAL_SOFT)
Penjelasan: Memanggil `set_pill(badge, no, MUTED, NEUTRAL_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 557:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 558:
Kode:         # Status sistem
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 559:
Kode:         sec_pill, _ = self.status_rows["security"]
Penjelasan: Menetapkan variabel `(sec_pill, _)` dengan nilai `self.status_rows["security"]`.

Line 560:
Kode:         if security.alarm_active:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `security.alarm_active` bernilai True.

Line 561:
Kode:             set_pill(sec_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)
Penjelasan: Memanggil `set_pill(sec_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 562:
Kode:         elif state.security_mode:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `state.security_mode` bernilai True.

Line 563:
Kode:             set_pill(sec_pill, "SECURE", OK, OK_SOFT)
Penjelasan: Memanggil `set_pill(sec_pill, "SECURE", OK, OK_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 564:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 565:
Kode:             set_pill(sec_pill, "MODE OFF", MUTED, NEUTRAL_SOFT)
Penjelasan: Memanggil `set_pill(sec_pill, "MODE OFF", MUTED, NEUTRAL_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 566:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 567:
Kode:         light_pill, _ = self.status_rows["lighting"]
Penjelasan: Menetapkan variabel `(light_pill, _)` dengan nilai `self.status_rows["lighting"]`.

Line 568:
Kode:         set_pill(light_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF",
Penjelasan: Memanggil `set_pill(light_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF", ACCENT if lighting.lamp_on else MUTED...` (hasilnya tidak disimpan; yang penting efeknya).

Line 569:
Kode:                  ACCENT if lighting.lamp_on else MUTED,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 568 (`set_pill(light_pill, "LAMPU ON" if lighting.lamp_on else ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 570:
Kode:                  ACCENT_SOFT if lighting.lamp_on else NEUTRAL_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 568 (`set_pill(light_pill, "LAMPU ON" if lighting.lamp_on else ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 571:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 572:
Kode:         eco_pill, _ = self.status_rows["eco"]
Penjelasan: Menetapkan variabel `(eco_pill, _)` dengan nilai `self.status_rows["eco"]`.

Line 573:
Kode:         eco_on = home.policy.shutdown_enabled or home.policy.limits_enabled
Penjelasan: Menetapkan variabel `eco_on` dengan nilai `home.policy.shutdown_enabled or home.policy.limits_enabled`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 574:
Kode:         set_pill(eco_pill, "AKTIF" if eco_on else "NONAKTIF",
Penjelasan: Memanggil `set_pill(eco_pill, "AKTIF" if eco_on else "NONAKTIF", OK if eco_on else MUTED, OK_SOFT if eco_on else NEUTR...` (hasilnya tidak disimpan; yang penting efeknya).

Line 575:
Kode:                  OK if eco_on else MUTED, OK_SOFT if eco_on else NEUTRAL_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 574 (`set_pill(eco_pill, "AKTIF" if eco_on else "NONAKTIF",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 576:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 577:
Kode:         warnings = []
Penjelasan: Menetapkan variabel `warnings` dengan nilai `[]`.

Line 578:
Kode:         if door_mismatch(state):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `door_mismatch(state)` bernilai True.

Line 579:
Kode:             warnings.append("sensor pintu tidak konsisten")
Penjelasan: Memanggil `warnings.append("sensor pintu tidak konsisten")` (hasilnya tidak disimpan; yang penting efeknya).

Line 580:
Kode:         if not state.motion_sensor_online:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not state.motion_sensor_online` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 581:
Kode:             warnings.append("sensor gerak offline")
Penjelasan: Memanggil `warnings.append("sensor gerak offline")` (hasilnya tidak disimpan; yang penting efeknya).

Line 582:
Kode:         if security.alarm_active:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `security.alarm_active` bernilai True.

Line 583:
Kode:             warnings.append("alarm aktif")
Penjelasan: Memanggil `warnings.append("alarm aktif")` (hasilnya tidak disimpan; yang penting efeknya).

Line 584:
Kode:         system_pill, _ = self.status_rows["system"]
Penjelasan: Menetapkan variabel `(system_pill, _)` dengan nilai `self.status_rows["system"]`.

Line 585:
Kode:         set_pill(system_pill, "WARNING" if warnings else "NORMAL",
Penjelasan: Memanggil `set_pill(system_pill, "WARNING" if warnings else "NORMAL", WARN if warnings else OK, WARN_SOFT if warnings ...` (hasilnya tidak disimpan; yang penting efeknya).

Line 586:
Kode:                  WARN if warnings else OK, WARN_SOFT if warnings else OK_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 585 (`set_pill(system_pill, "WARNING" if warnings else "NORMAL",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 587:
Kode:         note = ("Perlu dicek: " + ", ".join(warnings) + ".") if warnings else \
Penjelasan: Menetapkan variabel `note` dengan nilai `("Perlu dicek: " + ", ".join(warnings) + ".") if warnings else \ "Semua evaluasi Boolean berjalan normal."`.

Line 588:
Kode:             "Semua evaluasi Boolean berjalan normal."
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 587 (`note = ("Perlu dicek: " + ", ".join(warnings) + ".") if w...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 589:
Kode:         if not nonessential_allowed(context, home.policy):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not nonessential_allowed(context, home.policy)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 590:
Kode:             note += " Strategi 1 sedang memblokir perangkat Non-essential."
Penjelasan: Memperbarui `note` dengan operasi `Add` terhadap `" Strategi 1 sedang memblokir perangkat Non-essential."`.

Line 591:
Kode:         self.status_note.configure(text=note)
Penjelasan: Memanggil `self.status_note.configure(text=note)` (hasilnya tidak disimpan; yang penting efeknya).

Line 592:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 593:
Kode:         self.dash_stamp.configure(
Penjelasan: Memanggil `self.dash_stamp.configure( text=f"Pembaruan terakhir {datetime.now().strftime('%H:%M:%S')}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 594:
Kode:             text=f"Pembaruan terakhir {datetime.now().strftime('%H:%M:%S')}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 593 (`self.dash_stamp.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 595:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 596:
Kode:         self.render_activity()
Penjelasan: Memanggil `self.render_activity()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `update_dashboard`, baris 504-596): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 597:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 598:
Kode:     def render_activity(self) -> None:
Penjelasan: Mendefinisikan fungsi `render_activity` dengan parameter: self dan tipe kembalian `None`. Tujuan: Menulis ulang daftar aktivitas (event-driven, tanpa polling).

Line 599:
Kode:         """Menulis ulang daftar aktivitas (event-driven, tanpa polling)."""
Penjelasan: Bagian docstring `render_activity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 600:
Kode:         self.activity_text.configure(state="normal")
Penjelasan: Memanggil `self.activity_text.configure(state="normal")` (hasilnya tidak disimpan; yang penting efeknya).

Line 601:
Kode:         self.activity_text.delete("1.0", "end")
Penjelasan: Memanggil `self.activity_text.delete("1.0", "end")` (hasilnya tidak disimpan; yang penting efeknya).

Line 602:
Kode:         if not self.events:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not self.events` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 603:
Kode:             self.activity_text.insert("end", "Belum ada aktivitas.\n", ("time",))
Penjelasan: Memanggil `self.activity_text.insert("end", "Belum ada aktivitas.\n", ("time",))` (hasilnya tidak disimpan; yang penting efeknya).

Line 604:
Kode:         for stamp, message in self.events:
Penjelasan: Perulangan for: variabel `(stamp, message)` mengambil tiap elemen dari `self.events`, dan blok di bawahnya diulang untuk tiap elemen.

Line 605:
Kode:             self.activity_text.insert("end", f"{stamp}  ", ("time",))
Penjelasan: Memanggil `self.activity_text.insert("end", f"{stamp} ", ("time",))` (hasilnya tidak disimpan; yang penting efeknya).

Line 606:
Kode:             self.activity_text.insert("end", message + "\n")
Penjelasan: Memanggil `self.activity_text.insert("end", message + "\n")` (hasilnya tidak disimpan; yang penting efeknya).

Line 607:
Kode:         self.activity_text.configure(state="disabled")
Penjelasan: Memanggil `self.activity_text.configure(state="disabled")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `render_activity`, baris 598-607): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menulis ulang daftar aktivitas (event-driven, tanpa polling).

Line 608:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 609:
Kode:     # -- PAGE 2: SETTINGS ---------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 610:
Kode:     def _build_settings(self) -> None:
Penjelasan: Mendefinisikan fungsi `_build_settings` dengan parameter: self dan tipe kembalian `None`.

Line 611:
Kode:         root = self.pages["settings"].inner
Penjelasan: Menetapkan variabel `root` dengan nilai `self.pages["settings"].inner`.

Line 612:
Kode:         wrap = tk.Frame(root, bg=BG)
Penjelasan: Menetapkan variabel `wrap` dengan nilai `tk.Frame(root, bg=BG)`.

Line 613:
Kode:         wrap.pack(fill="both", expand=True, padx=24, pady=22)
Penjelasan: Memanggil `wrap.pack(fill="both", expand=True, padx=24, pady=22)` (hasilnya tidak disimpan; yang penting efeknya).

Line 614:
Kode:         self._page_header(wrap, "Pengaturan",
Penjelasan: Memanggil `self._page_header(wrap, "Pengaturan", "Ubah input simulasi. Setiap perubahan diproses oleh logika yang suda...` (hasilnya tidak disimpan; yang penting efeknya).

Line 615:
Kode:                           "Ubah input simulasi. Setiap perubahan diproses oleh logika yang sudah ada.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 614 (`self._page_header(wrap, "Pengaturan",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 616:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 617:
Kode:         grid = tk.Frame(wrap, bg=BG)
Penjelasan: Menetapkan variabel `grid` dengan nilai `tk.Frame(wrap, bg=BG)`.

Line 618:
Kode:         grid.pack(fill="both", expand=True)
Penjelasan: Memanggil `grid.pack(fill="both", expand=True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 619:
Kode:         grid.grid_columnconfigure(0, weight=1, uniform="col")
Penjelasan: Memanggil `grid.grid_columnconfigure(0, weight=1, uniform="col")` (hasilnya tidak disimpan; yang penting efeknya).

Line 620:
Kode:         grid.grid_columnconfigure(1, weight=1, uniform="col")
Penjelasan: Memanggil `grid.grid_columnconfigure(1, weight=1, uniform="col")` (hasilnya tidak disimpan; yang penting efeknya).

Line 621:
Kode:         left = tk.Frame(grid, bg=BG)
Penjelasan: Menetapkan variabel `left` dengan nilai `tk.Frame(grid, bg=BG)`.

Line 622:
Kode:         right = tk.Frame(grid, bg=BG)
Penjelasan: Menetapkan variabel `right` dengan nilai `tk.Frame(grid, bg=BG)`.

Line 623:
Kode:         left.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
Penjelasan: Memanggil `left.grid(row=0, column=0, sticky="nsew", padx=(0, 7))` (hasilnya tidak disimpan; yang penting efeknya).

Line 624:
Kode:         right.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
Penjelasan: Memanggil `right.grid(row=0, column=1, sticky="nsew", padx=(7, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 625:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 626:
Kode:         # --- Sensor configuration
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 627:
Kode:         sensor_card = Card(left, "Konfigurasi Sensor", "Nilai sensor dan kondisi rumah.")
Penjelasan: Menetapkan variabel `sensor_card` dengan nilai `Card(left, "Konfigurasi Sensor", "Nilai sensor dan kondisi rumah.")`.

Line 628:
Kode:         sensor_card.pack(fill="x")
Penjelasan: Memanggil `sensor_card.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 629:
Kode:         self.sensor_toggles: Dict[str, Toggle] = {}
Penjelasan: Mendeklarasikan variabel `self.sensor_toggles` bertipe `Dict[str, Toggle]` dengan nilai awal `{}`.

Line 630:
Kode:         for field, label, yes, no in SENSOR_ROWS:
Penjelasan: Perulangan for: variabel `(field, label, yes, no)` mengambil tiap elemen dari `SENSOR_ROWS`, dan blok di bawahnya diulang untuk tiap elemen.

Line 631:
Kode:             row = tk.Frame(sensor_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(sensor_card.body, bg=PANEL)`.

Line 632:
Kode:             row.pack(fill="x", pady=4)
Penjelasan: Memanggil `row.pack(fill="x", pady=4)` (hasilnya tidak disimpan; yang penting efeknya).

Line 633:
Kode:             text_label(row, label, bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(row, label, bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 634:
Kode:             toggle = Toggle(row, value=getattr(self.home.state, field),
Penjelasan: Menetapkan variabel `toggle` dengan nilai `Toggle(row, value=getattr(self.home.state, field), command=lambda value, f=field: self.on_sensor(f, value))`.

Line 635:
Kode:                             command=lambda value, f=field: self.on_sensor(f, value))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 634 (`toggle = Toggle(row, value=getattr(self.home.state, field),`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 636:
Kode:             toggle.pack(side="right")
Penjelasan: Memanggil `toggle.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 637:
Kode:             self.sensor_toggles[field] = toggle
Penjelasan: Menetapkan variabel `self.sensor_toggles[field]` dengan nilai `toggle`.

Line 638:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 639:
Kode:         # --- Security configuration
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 640:
Kode:         sec_card = Card(left, "Keamanan", "Alarm = mode_keamanan AND (pintu OR gerak).")
Penjelasan: Menetapkan variabel `sec_card` dengan nilai `Card(left, "Keamanan", "Alarm = mode_keamanan AND (pintu OR gerak).")`.

Line 641:
Kode:         sec_card.pack(fill="x", pady=(14, 0))
Penjelasan: Memanggil `sec_card.pack(fill="x", pady=(14, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 642:
Kode:         row = tk.Frame(sec_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(sec_card.body, bg=PANEL)`.

Line 643:
Kode:         row.pack(fill="x")
Penjelasan: Memanggil `row.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 644:
Kode:         text_label(row, "Mode keamanan", bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(row, "Mode keamanan", bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 645:
Kode:         self.security_toggle = Toggle(row, value=self.home.state.security_mode,
Penjelasan: Menetapkan variabel `self.security_toggle` dengan nilai `Toggle(row, value=self.home.state.security_mode, command=self.on_security_mode)`.

Line 646:
Kode:                                      command=self.on_security_mode)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 645 (`self.security_toggle = Toggle(row, value=self.home.state....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 647:
Kode:         self.security_toggle.pack(side="right")
Penjelasan: Memanggil `self.security_toggle.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 648:
Kode:         sec_state = tk.Frame(sec_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `sec_state` dengan nilai `tk.Frame(sec_card.body, bg=PANEL)`.

Line 649:
Kode:         sec_state.pack(fill="x", pady=(10, 0))
Penjelasan: Memanggil `sec_state.pack(fill="x", pady=(10, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 650:
Kode:         self.security_pill = pill(sec_state)
Penjelasan: Menetapkan variabel `self.security_pill` dengan nilai `pill(sec_state)`.

Line 651:
Kode:         self.security_pill.pack(side="left")
Penjelasan: Memanggil `self.security_pill.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 652:
Kode:         self.security_reason = wrap_paragraph(text_label(sec_card.body, "", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `self.security_reason` dengan nilai `wrap_paragraph(text_label(sec_card.body, "", bg=PANEL, fg=DIM, font=FONTS["small"]), sec_card.body)`.

Line 653:
Kode:                                                          font=FONTS["small"]), sec_card.body)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 652 (`self.security_reason = wrap_paragraph(text_label(sec_card...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 654:
Kode:         self.security_reason.pack(fill="x", pady=(8, 0))
Penjelasan: Memanggil `self.security_reason.pack(fill="x", pady=(8, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 655:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 656:
Kode:         # --- Lighting configuration
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 657:
Kode:         light_card = Card(left, "Pencahayaan", "lamp_on = occupied AND dark (mode AUTO).")
Penjelasan: Menetapkan variabel `light_card` dengan nilai `Card(left, "Pencahayaan", "lamp_on = occupied AND dark (mode AUTO).")`.

Line 658:
Kode:         light_card.pack(fill="x", pady=(14, 0))
Penjelasan: Memanggil `light_card.pack(fill="x", pady=(14, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 659:
Kode:         modes = tk.Frame(light_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `modes` dengan nilai `tk.Frame(light_card.body, bg=PANEL)`.

Line 660:
Kode:         modes.pack(fill="x")
Penjelasan: Memanggil `modes.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 661:
Kode:         self.mode_var = tk.StringVar(value=self.home.mode.value)
Penjelasan: Menetapkan variabel `self.mode_var` dengan nilai `tk.StringVar(value=self.home.mode.value)`.

Line 662:
Kode:         for mode in LightingMode:
Penjelasan: Perulangan for: variabel `mode` mengambil tiap elemen dari `LightingMode`, dan blok di bawahnya diulang untuk tiap elemen.

Line 663:
Kode:             ttk.Radiobutton(modes, text=mode.value, value=mode.value, variable=self.mode_var,
Penjelasan: Memanggil `ttk.Radiobutton(modes, text=mode.value, value=mode.value, variable=self.mode_var, style="TRadiobutton", com...` (hasilnya tidak disimpan; yang penting efeknya).

Line 664:
Kode:                             style="TRadiobutton", command=self.on_lighting_mode
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 663 (`ttk.Radiobutton(modes, text=mode.value, value=mode.value,...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 665:
Kode:                             ).pack(side="left", padx=(0, 6))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 663 (`ttk.Radiobutton(modes, text=mode.value, value=mode.value,...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 666:
Kode:         light_state = tk.Frame(light_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `light_state` dengan nilai `tk.Frame(light_card.body, bg=PANEL)`.

Line 667:
Kode:         light_state.pack(fill="x", pady=(10, 0))
Penjelasan: Memanggil `light_state.pack(fill="x", pady=(10, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 668:
Kode:         self.lighting_pill = pill(light_state)
Penjelasan: Menetapkan variabel `self.lighting_pill` dengan nilai `pill(light_state)`.

Line 669:
Kode:         self.lighting_pill.pack(side="left")
Penjelasan: Memanggil `self.lighting_pill.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 670:
Kode:         self.lighting_reason = wrap_paragraph(text_label(light_card.body, "", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `self.lighting_reason` dengan nilai `wrap_paragraph(text_label(light_card.body, "", bg=PANEL, fg=DIM, font=FONTS["small"]), light_card.body)`.

Line 671:
Kode:                                                          font=FONTS["small"]), light_card.body)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 670 (`self.lighting_reason = wrap_paragraph(text_label(light_ca...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 672:
Kode:         self.lighting_reason.pack(fill="x", pady=(8, 0))
Penjelasan: Memanggil `self.lighting_reason.pack(fill="x", pady=(8, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 673:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 674:
Kode:         # --- Appliances
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 675:
Kode:         app_card = Card(right, "Perangkat", "Kebijakan essential/conditional/non-essential tetap berlaku.")
Penjelasan: Menetapkan variabel `app_card` dengan nilai `Card(right, "Perangkat", "Kebijakan essential/conditional/non-essential tetap berlaku.")`.

Line 676:
Kode:         app_card.pack(fill="x")
Penjelasan: Memanggil `app_card.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 677:
Kode:         self.device_card_body = app_card.body
Penjelasan: Menetapkan variabel `self.device_card_body` dengan nilai `app_card.body`.

Line 678:
Kode:         self.device_rows: Dict[str, Dict[str, tk.Misc]] = {}
Penjelasan: Mendeklarasikan variabel `self.device_rows` bertipe `Dict[str, Dict[str, tk.Misc]]` dengan nilai awal `{}`.

Line 679:
Kode:         self._rebuild_device_rows()
Penjelasan: Memanggil `self._rebuild_device_rows()` (hasilnya tidak disimpan; yang penting efeknya).

Line 680:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 681:
Kode:         # --- Energy management
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 682:
Kode:         energy_card = Card(right, "Manajemen Energi", "Strategi hemat energi dan waktu simulasi.")
Penjelasan: Menetapkan variabel `energy_card` dengan nilai `Card(right, "Manajemen Energi", "Strategi hemat energi dan waktu simulasi.")`.

Line 683:
Kode:         energy_card.pack(fill="x", pady=(14, 0))
Penjelasan: Memanggil `energy_card.pack(fill="x", pady=(14, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 684:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 685:
Kode:         row = tk.Frame(energy_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(energy_card.body, bg=PANEL)`.

Line 686:
Kode:         row.pack(fill="x", pady=3)
Penjelasan: Memanggil `row.pack(fill="x", pady=3)` (hasilnya tidak disimpan; yang penting efeknya).

Line 687:
Kode:         text_label(row, "Mode hemat energi", bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(row, "Mode hemat energi", bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 688:
Kode:         self.eco_toggle = Toggle(row, value=self.home.state.energy_saving_mode,
Penjelasan: Menetapkan variabel `self.eco_toggle` dengan nilai `Toggle(row, value=self.home.state.energy_saving_mode, command=self.on_energy_saving)`.

Line 689:
Kode:                                 command=self.on_energy_saving)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 688 (`self.eco_toggle = Toggle(row, value=self.home.state.energ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 690:
Kode:         self.eco_toggle.pack(side="right")
Penjelasan: Memanggil `self.eco_toggle.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 691:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 692:
Kode:         row = tk.Frame(energy_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(energy_card.body, bg=PANEL)`.

Line 693:
Kode:         row.pack(fill="x", pady=3)
Penjelasan: Memanggil `row.pack(fill="x", pady=3)` (hasilnya tidak disimpan; yang penting efeknya).

Line 694:
Kode:         text_label(row, "Strategy 1 — shutdown Non-essential", bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(row, "Strategy 1 — shutdown Non-essential", bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 695:
Kode:         self.strategy1_toggle = Toggle(row, value=self.home.policy.shutdown_enabled,
Penjelasan: Menetapkan variabel `self.strategy1_toggle` dengan nilai `Toggle(row, value=self.home.policy.shutdown_enabled, command=lambda v: self.on_strategy("shutdown", v))`.

Line 696:
Kode:                                        command=lambda v: self.on_strategy("shutdown", v))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 695 (`self.strategy1_toggle = Toggle(row, value=self.home.polic...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 697:
Kode:         self.strategy1_toggle.pack(side="right")
Penjelasan: Memanggil `self.strategy1_toggle.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 698:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 699:
Kode:         row = tk.Frame(energy_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(energy_card.body, bg=PANEL)`.

Line 700:
Kode:         row.pack(fill="x", pady=3)
Penjelasan: Memanggil `row.pack(fill="x", pady=3)` (hasilnya tidak disimpan; yang penting efeknya).

Line 701:
Kode:         text_label(row, "Strategy 2 — batas penggunaan", bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(row, "Strategy 2 — batas penggunaan", bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 702:
Kode:         self.strategy2_toggle = Toggle(row, value=self.home.policy.limits_enabled,
Penjelasan: Menetapkan variabel `self.strategy2_toggle` dengan nilai `Toggle(row, value=self.home.policy.limits_enabled, command=lambda v: self.on_strategy("limits", v))`.

Line 703:
Kode:                                        command=lambda v: self.on_strategy("limits", v))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 702 (`self.strategy2_toggle = Toggle(row, value=self.home.polic...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 704:
Kode:         self.strategy2_toggle.pack(side="right")
Penjelasan: Memanggil `self.strategy2_toggle.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 705:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 706:
Kode:         self.energy_note = wrap_paragraph(text_label(energy_card.body, "", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `self.energy_note` dengan nilai `wrap_paragraph(text_label(energy_card.body, "", bg=PANEL, fg=DIM, font=FONTS["small"]), energy_card.body)`.

Line 707:
Kode:                                                      font=FONTS["small"]), energy_card.body)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 706 (`self.energy_note = wrap_paragraph(text_label(energy_card....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 708:
Kode:         self.energy_note.pack(fill="x", pady=(10, 0))
Penjelasan: Memanggil `self.energy_note.pack(fill="x", pady=(10, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 709:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 710:
Kode:         time_row = tk.Frame(energy_card.body, bg=PANEL)
Penjelasan: Menetapkan variabel `time_row` dengan nilai `tk.Frame(energy_card.body, bg=PANEL)`.

Line 711:
Kode:         time_row.pack(fill="x", pady=(12, 0))
Penjelasan: Memanggil `time_row.pack(fill="x", pady=(12, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 712:
Kode:         text_label(time_row, "Majukan waktu", bg=PANEL).pack(side="left")
Penjelasan: Memanggil `text_label(time_row, "Majukan waktu", bg=PANEL).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 713:
Kode:         self.minutes_var = tk.StringVar(value="30")
Penjelasan: Menetapkan variabel `self.minutes_var` dengan nilai `tk.StringVar(value="30")`.

Line 714:
Kode:         ttk.Spinbox(time_row, from_=1, to=1440, increment=10, width=5,
Penjelasan: Memanggil `ttk.Spinbox(time_row, from_=1, to=1440, increment=10, width=5, textvariable=self.minutes_var, style="TSpinb...` (hasilnya tidak disimpan; yang penting efeknya).

Line 715:
Kode:                     textvariable=self.minutes_var, style="TSpinbox").pack(side="left", padx=(10, 6))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 714 (`ttk.Spinbox(time_row, from_=1, to=1440, increment=10, wid...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 716:
Kode:         ttk.Button(time_row, text="Majukan", style="Accent.TButton",
Penjelasan: Memanggil `ttk.Button(time_row, text="Majukan", style="Accent.TButton", command=self.on_advance).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 717:
Kode:                    command=self.on_advance).pack(side="left")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 716 (`ttk.Button(time_row, text="Majukan", style="Accent.TButton",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 718:
Kode:         ttk.Button(time_row, text="Hari baru", style="Ghost.TButton",
Penjelasan: Memanggil `ttk.Button(time_row, text="Hari baru", style="Ghost.TButton", command=self.on_new_day).pack(side="left", pa...` (hasilnya tidak disimpan; yang penting efeknya).

Line 719:
Kode:                    command=self.on_new_day).pack(side="left", padx=(6, 0))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 718 (`ttk.Button(time_row, text="Hari baru", style="Ghost.TButt...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 720:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 721:
Kode:         # --- Reset
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 722:
Kode:         reset_card = Card(right, "Reset Simulasi", "Mengembalikan state ke kondisi awal config.")
Penjelasan: Menetapkan variabel `reset_card` dengan nilai `Card(right, "Reset Simulasi", "Mengembalikan state ke kondisi awal config.")`.

Line 723:
Kode:         reset_card.pack(fill="x", pady=(14, 0))
Penjelasan: Memanggil `reset_card.pack(fill="x", pady=(14, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 724:
Kode:         ttk.Button(reset_card.body, text="Reset ke kondisi awal", style="Danger.TButton",
Penjelasan: Memanggil `ttk.Button(reset_card.body, text="Reset ke kondisi awal", style="Danger.TButton", command=self.on_reset).pa...` (hasilnya tidak disimpan; yang penting efeknya).

Line 725:
Kode:                    command=self.on_reset).pack(anchor="w")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 724 (`ttk.Button(reset_card.body, text="Reset ke kondisi awal",...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 726:
Kode:         wrap_paragraph(text_label(reset_card.body,
Penjelasan: Memanggil `wrap_paragraph(text_label(reset_card.body, "Perangkat kembali OFF (Essential ON), sensor kembali default, "...` (hasilnya tidak disimpan; yang penting efeknya).

Line 727:
Kode:                                   "Perangkat kembali OFF (Essential ON), sensor kembali default, "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 726 (`wrap_paragraph(text_label(reset_card.body,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 728:
Kode:                                   "penghitung harian nol.", bg=PANEL, fg=DIM,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 726 (`wrap_paragraph(text_label(reset_card.body,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 729:
Kode:                                   font=FONTS["small"]), reset_card.body).pack(fill="x", pady=(8, 0))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 726 (`wrap_paragraph(text_label(reset_card.body,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `_build_settings`, baris 610-729): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 730:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 731:
Kode:     def _rebuild_device_rows(self) -> None:
Penjelasan: Mendefinisikan fungsi `_rebuild_device_rows` dengan parameter: self dan tipe kembalian `None`. Tujuan: Membangun ulang daftar perangkat (dipakai saat start dan setelah reset).

Line 732:
Kode:         """Membangun ulang daftar perangkat (dipakai saat start dan setelah reset)."""
Penjelasan: Bagian docstring `_rebuild_device_rows`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 733:
Kode:         for row in getattr(self, "_device_row_frames", []):
Penjelasan: Perulangan for: variabel `row` mengambil tiap elemen dari `getattr(self, "_device_row_frames", [])`, dan blok di bawahnya diulang untuk tiap elemen.

Line 734:
Kode:             row.destroy()
Penjelasan: Memanggil `row.destroy()` (hasilnya tidak disimpan; yang penting efeknya).

Line 735:
Kode:         self._device_row_frames: List[tk.Frame] = []
Penjelasan: Mendeklarasikan variabel `self._device_row_frames` bertipe `List[tk.Frame]` dengan nilai awal `[]`.

Line 736:
Kode:         self.device_rows.clear()
Penjelasan: Memanggil `self.device_rows.clear()` (hasilnya tidak disimpan; yang penting efeknya).

Line 737:
Kode:         for device in self.home.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.home.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 738:
Kode:             self._device_row_frames.append(self._build_device_row(self.device_card_body, device))
Penjelasan: Memanggil `self._device_row_frames.append(self._build_device_row(self.device_card_body, device))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_rebuild_device_rows`, baris 731-738): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membangun ulang daftar perangkat (dipakai saat start dan setelah reset).

Line 739:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 740:
Kode:     def _build_device_row(self, parent: tk.Misc, device: Appliance) -> tk.Frame:
Penjelasan: Mendefinisikan fungsi `_build_device_row` dengan parameter: self, parent: tk.Misc, device: Appliance dan tipe kembalian `tk.Frame`.

Line 741:
Kode:         name = device.spec.name
Penjelasan: Menetapkan variabel `name` dengan nilai `device.spec.name`.

Line 742:
Kode:         row = tk.Frame(parent, bg=PANEL)
Penjelasan: Menetapkan variabel `row` dengan nilai `tk.Frame(parent, bg=PANEL)`.

Line 743:
Kode:         row.pack(fill="x", pady=(0, 10))
Penjelasan: Memanggil `row.pack(fill="x", pady=(0, 10))` (hasilnya tidak disimpan; yang penting efeknya).

Line 744:
Kode:         top = tk.Frame(row, bg=PANEL)
Penjelasan: Menetapkan variabel `top` dengan nilai `tk.Frame(row, bg=PANEL)`.

Line 745:
Kode:         top.pack(fill="x")
Penjelasan: Memanggil `top.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 746:
Kode:         text_label(top, name, bg=PANEL, font=FONTS["body_bold"]).pack(side="left")
Penjelasan: Memanggil `text_label(top, name, bg=PANEL, font=FONTS["body_bold"]).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 747:
Kode:         state_pill = pill(top)
Penjelasan: Menetapkan variabel `state_pill` dengan nilai `pill(top)`.

Line 748:
Kode:         state_pill.pack(side="right")
Penjelasan: Memanggil `state_pill.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 749:
Kode:         button = ttk.Button(top, text="—", width=9,
Penjelasan: Menetapkan variabel `button` dengan nilai `ttk.Button(top, text="—", width=9, command=lambda n=name: self.on_device(n))`.

Line 750:
Kode:                             command=lambda n=name: self.on_device(n))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 749 (`button = ttk.Button(top, text="—", width=9,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 751:
Kode:         button.pack(side="right", padx=(0, 8))
Penjelasan: Memanggil `button.pack(side="right", padx=(0, 8))` (hasilnya tidak disimpan; yang penting efeknya).

Line 752:
Kode:         meta = wrap_paragraph(text_label(row, "", bg=PANEL, fg=DIM, font=FONTS["small"]), row)
Penjelasan: Menetapkan variabel `meta` dengan nilai `wrap_paragraph(text_label(row, "", bg=PANEL, fg=DIM, font=FONTS["small"]), row)`.

Line 753:
Kode:         meta.pack(fill="x", pady=(3, 0))
Penjelasan: Memanggil `meta.pack(fill="x", pady=(3, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 754:
Kode:         self.device_rows[name] = {"pill": state_pill, "button": button, "meta": meta}
Penjelasan: Menetapkan variabel `self.device_rows[name]` dengan nilai `{"pill": state_pill, "button": button, "meta": meta}`.

Line 755:
Kode:         return row
Penjelasan: Mengembalikan hasil ekspresi `row` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_build_device_row`, baris 740-755): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 756:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 757:
Kode:     # -- PAGE 3: LOGIC ------------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 758:
Kode:     def _build_logic(self) -> None:
Penjelasan: Mendefinisikan fungsi `_build_logic` dengan parameter: self dan tipe kembalian `None`.

Line 759:
Kode:         root = self.pages["logic"].inner
Penjelasan: Menetapkan variabel `root` dengan nilai `self.pages["logic"].inner`.

Line 760:
Kode:         wrap = tk.Frame(root, bg=BG)
Penjelasan: Menetapkan variabel `wrap` dengan nilai `tk.Frame(root, bg=BG)`.

Line 761:
Kode:         wrap.pack(fill="both", expand=True, padx=24, pady=22)
Penjelasan: Memanggil `wrap.pack(fill="both", expand=True, padx=24, pady=22)` (hasilnya tidak disimpan; yang penting efeknya).

Line 762:
Kode:         self._page_header(
Penjelasan: Memanggil `self._page_header( wrap, "Logika & Demonstrasi", "Enam operator Boolean, tabel kebenaran, dan pemetaan ke a...` (hasilnya tidak disimpan; yang penting efeknya).

Line 763:
Kode:             wrap, "Logika & Demonstrasi",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 762 (`self._page_header(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 764:
Kode:             "Enam operator Boolean, tabel kebenaran, dan pemetaan ke aturan simulasi yang sebenarnya.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 762 (`self._page_header(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 765:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 766:
Kode:         chain = Card(wrap, "Alur Evaluasi")
Penjelasan: Menetapkan variabel `chain` dengan nilai `Card(wrap, "Alur Evaluasi")`.

Line 767:
Kode:         chain.pack(fill="x")
Penjelasan: Memanggil `chain.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 768:
Kode:         flow = tk.Frame(chain.body, bg=PANEL)
Penjelasan: Menetapkan variabel `flow` dengan nilai `tk.Frame(chain.body, bg=PANEL)`.

Line 769:
Kode:         flow.pack(fill="x", pady=(4, 0))
Penjelasan: Memanggil `flow.pack(fill="x", pady=(4, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 770:
Kode:         steps = ["Input sensor", "Evaluasi Boolean", "Keputusan sistem", "Output aktuator"]
Penjelasan: Menetapkan variabel `steps` dengan nilai `["Input sensor", "Evaluasi Boolean", "Keputusan sistem", "Output aktuator"]`.

Line 771:
Kode:         for index, step in enumerate(steps):
Penjelasan: Perulangan for: variabel `(index, step)` mengambil tiap elemen dari `enumerate(steps)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 772:
Kode:             text_label(flow, step, bg=PANEL_ALT, fg=TEXT, font=FONTS["small"],
Penjelasan: Memanggil `text_label(flow, step, bg=PANEL_ALT, fg=TEXT, font=FONTS["small"], padx=10, pady=5).pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 773:
Kode:                        padx=10, pady=5).pack(side="left")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 772 (`text_label(flow, step, bg=PANEL_ALT, fg=TEXT, font=FONTS[...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 774:
Kode:             if index < len(steps) - 1:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `index < len(steps) - 1` bernilai True.

Line 775:
Kode:                 text_label(flow, "→", bg=PANEL, fg=ACCENT, font=FONTS["body_bold"]).pack(
Penjelasan: Memanggil `text_label(flow, "→", bg=PANEL, fg=ACCENT, font=FONTS["body_bold"]).pack( side="left", padx=6)` (hasilnya tidak disimpan; yang penting efeknya).

Line 776:
Kode:                     side="left", padx=6)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 775 (`text_label(flow, "→", bg=PANEL, fg=ACCENT, font=FONTS["bo...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 777:
Kode:         self.chain_note = wrap_paragraph(text_label(chain.body, "", bg=PANEL, fg=DIM,
Penjelasan: Menetapkan variabel `self.chain_note` dengan nilai `wrap_paragraph(text_label(chain.body, "", bg=PANEL, fg=DIM, font=FONTS["small"]), chain.body)`.

Line 778:
Kode:                                                     font=FONTS["small"]), chain.body)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 777 (`self.chain_note = wrap_paragraph(text_label(chain.body, "...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 779:
Kode:         self.chain_note.pack(fill="x", pady=(10, 0))
Penjelasan: Memanggil `self.chain_note.pack(fill="x", pady=(10, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 780:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 781:
Kode:         # --- A. Laboratorium operator
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 782:
Kode:         lab = Card(wrap, "A. Laboratorium Operator Boolean",
Penjelasan: Menetapkan variabel `lab` dengan nilai `Card(wrap, "A. Laboratorium Operator Boolean", "Ubah input, hasil dihitung oleh boolean_operations.evaluate...`.

Line 783:
Kode:                    "Ubah input, hasil dihitung oleh boolean_operations.evaluate_operator().")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 782 (`lab = Card(wrap, "A. Laboratorium Operator Boolean",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 784:
Kode:         lab.pack(fill="x", pady=(16, 0))
Penjelasan: Memanggil `lab.pack(fill="x", pady=(16, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 785:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 786:
Kode:         selector = tk.Frame(lab.body, bg=PANEL)
Penjelasan: Menetapkan variabel `selector` dengan nilai `tk.Frame(lab.body, bg=PANEL)`.

Line 787:
Kode:         selector.pack(fill="x")
Penjelasan: Memanggil `selector.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 788:
Kode:         self.operator_buttons: Dict[str, tk.Label] = {}
Penjelasan: Mendeklarasikan variabel `self.operator_buttons` bertipe `Dict[str, tk.Label]` dengan nilai awal `{}`.

Line 789:
Kode:         for name in OPERATOR_NAMES:
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `OPERATOR_NAMES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 790:
Kode:             chip = tk.Label(selector, text=name, bg=PANEL_ALT, fg=MUTED, font=FONTS["body_bold"],
Penjelasan: Menetapkan variabel `chip` dengan nilai `tk.Label(selector, text=name, bg=PANEL_ALT, fg=MUTED, font=FONTS["body_bold"], padx=14, pady=6, cursor="han...`.

Line 791:
Kode:                             padx=14, pady=6, cursor="hand2")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 790 (`chip = tk.Label(selector, text=name, bg=PANEL_ALT, fg=MUT...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 792:
Kode:             chip.pack(side="left", padx=(0, 6))
Penjelasan: Memanggil `chip.pack(side="left", padx=(0, 6))` (hasilnya tidak disimpan; yang penting efeknya).

Line 793:
Kode:             chip.bind("<Button-1>", lambda _e, n=name: self.select_operator(n))
Penjelasan: Memanggil `chip.bind("<Button-1>", lambda _e, n=name: self.select_operator(n))` (hasilnya tidak disimpan; yang penting efeknya).

Line 794:
Kode:             self.operator_buttons[name] = chip
Penjelasan: Menetapkan variabel `self.operator_buttons[name]` dengan nilai `chip`.

Line 795:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 796:
Kode:         body = tk.Frame(lab.body, bg=PANEL)
Penjelasan: Menetapkan variabel `body` dengan nilai `tk.Frame(lab.body, bg=PANEL)`.

Line 797:
Kode:         body.pack(fill="x", pady=(14, 0))
Penjelasan: Memanggil `body.pack(fill="x", pady=(14, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 798:
Kode:         body.grid_columnconfigure(0, weight=1)
Penjelasan: Memanggil `body.grid_columnconfigure(0, weight=1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 799:
Kode:         body.grid_columnconfigure(1, weight=0)
Penjelasan: Memanggil `body.grid_columnconfigure(1, weight=0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 800:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 801:
Kode:         inputs = tk.Frame(body, bg=PANEL)
Penjelasan: Menetapkan variabel `inputs` dengan nilai `tk.Frame(body, bg=PANEL)`.

Line 802:
Kode:         inputs.grid(row=0, column=0, sticky="nw")
Penjelasan: Memanggil `inputs.grid(row=0, column=0, sticky="nw")` (hasilnya tidak disimpan; yang penting efeknya).

Line 803:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 804:
Kode:         self.operator_name = "AND"
Penjelasan: Menetapkan variabel `self.operator_name` dengan nilai `"AND"`.

Line 805:
Kode:         input_row = tk.Frame(inputs, bg=PANEL)
Penjelasan: Menetapkan variabel `input_row` dengan nilai `tk.Frame(inputs, bg=PANEL)`.

Line 806:
Kode:         input_row.pack(fill="x")
Penjelasan: Memanggil `input_row.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 807:
Kode:         self.input_a = True
Penjelasan: Menetapkan variabel `self.input_a` dengan nilai `True`.

Line 808:
Kode:         self.input_b = True
Penjelasan: Menetapkan variabel `self.input_b` dengan nilai `True`.

Line 809:
Kode:         self.input_a_label = tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT,
Penjelasan: Menetapkan variabel `self.input_a_label` dengan nilai `tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT, font=FONTS["mono_big"], width=3)`.

Line 810:
Kode:                                       font=FONTS["mono_big"], width=3)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 809 (`self.input_a_label = tk.Label(input_row, text="1", bg=PAN...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 811:
Kode:         self.input_a_label.pack(side="left")
Penjelasan: Memanggil `self.input_a_label.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 812:
Kode:         ttk.Button(input_row, text="A", width=3,
Penjelasan: Memanggil `ttk.Button(input_row, text="A", width=3, command=lambda: self.toggle_input("A")).pack(side="left", padx=(2,...` (hasilnya tidak disimpan; yang penting efeknya).

Line 813:
Kode:                    command=lambda: self.toggle_input("A")).pack(side="left", padx=(2, 14))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 812 (`ttk.Button(input_row, text="A", width=3,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 814:
Kode:         self.input_b_label = tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT,
Penjelasan: Menetapkan variabel `self.input_b_label` dengan nilai `tk.Label(input_row, text="1", bg=PANEL, fg=ACCENT, font=FONTS["mono_big"], width=3)`.

Line 815:
Kode:                                       font=FONTS["mono_big"], width=3)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 814 (`self.input_b_label = tk.Label(input_row, text="1", bg=PAN...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 816:
Kode:         self.input_b_label.pack(side="left")
Penjelasan: Memanggil `self.input_b_label.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 817:
Kode:         self.input_b_button = ttk.Button(input_row, text="B", width=3,
Penjelasan: Menetapkan variabel `self.input_b_button` dengan nilai `ttk.Button(input_row, text="B", width=3, command=lambda: self.toggle_input("B"))`.

Line 818:
Kode:                                          command=lambda: self.toggle_input("B"))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 817 (`self.input_b_button = ttk.Button(input_row, text="B", wid...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 819:
Kode:         self.input_b_button.pack(side="left", padx=(2, 0))
Penjelasan: Memanggil `self.input_b_button.pack(side="left", padx=(2, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 820:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 821:
Kode:         self.output_label = tk.Label(inputs, text="", bg=PANEL, fg=OK, font=FONTS["mono_big"],
Penjelasan: Menetapkan variabel `self.output_label` dengan nilai `tk.Label(inputs, text="", bg=PANEL, fg=OK, font=FONTS["mono_big"], anchor="w", justify="left", width=1)`.

Line 822:
Kode:                                      anchor="w", justify="left", width=1)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 821 (`self.output_label = tk.Label(inputs, text="", bg=PANEL, f...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 823:
Kode:         self.output_label.pack(fill="x", pady=(10, 0))
Penjelasan: Memanggil `self.output_label.pack(fill="x", pady=(10, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 824:
Kode:         self.operator_note = wrap_paragraph(text_label(inputs, "", bg=PANEL, fg=MUTED,
Penjelasan: Menetapkan variabel `self.operator_note` dengan nilai `wrap_paragraph(text_label(inputs, "", bg=PANEL, fg=MUTED, font=FONTS["small"]), inputs)`.

Line 825:
Kode:                                                       font=FONTS["small"]), inputs)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 824 (`self.operator_note = wrap_paragraph(text_label(inputs, ""...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 826:
Kode:         self.operator_note.pack(fill="x", pady=(6, 0))
Penjelasan: Memanggil `self.operator_note.pack(fill="x", pady=(6, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 827:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 828:
Kode:         table_card = tk.Frame(body, bg=PANEL_ALT, highlightbackground=BORDER_SOFT,
Penjelasan: Menetapkan variabel `table_card` dengan nilai `tk.Frame(body, bg=PANEL_ALT, highlightbackground=BORDER_SOFT, highlightthickness=1)`.

Line 829:
Kode:                               highlightthickness=1)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 828 (`table_card = tk.Frame(body, bg=PANEL_ALT, highlightbackgr...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 830:
Kode:         table_card.grid(row=0, column=1, sticky="ne", padx=(20, 0))
Penjelasan: Memanggil `table_card.grid(row=0, column=1, sticky="ne", padx=(20, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 831:
Kode:         tk.Label(table_card, text="TABEL KEBENARAN", bg=PANEL_ALT, fg=MUTED,
Penjelasan: Memanggil `tk.Label(table_card, text="TABEL KEBENARAN", bg=PANEL_ALT, fg=MUTED, font=FONTS["caption"]).pack(anchor="w"...` (hasilnya tidak disimpan; yang penting efeknya).

Line 832:
Kode:                  font=FONTS["caption"]).pack(anchor="w", padx=12, pady=(10, 6))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 831 (`tk.Label(table_card, text="TABEL KEBENARAN", bg=PANEL_ALT...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 833:
Kode:         self.truth_table = ttk.Treeview(table_card, show="headings", height=4,
Penjelasan: Menetapkan variabel `self.truth_table` dengan nilai `ttk.Treeview(table_card, show="headings", height=4, style="Treeview")`.

Line 834:
Kode:                                         style="Treeview")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 833 (`self.truth_table = ttk.Treeview(table_card, show="heading...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 835:
Kode:         self.truth_table.pack(padx=12, pady=(0, 12))
Penjelasan: Memanggil `self.truth_table.pack(padx=12, pady=(0, 12))` (hasilnya tidak disimpan; yang penting efeknya).

Line 836:
Kode:         self.truth_table.tag_configure("active", background=ACCENT_SOFT, foreground=ACCENT)
Penjelasan: Memanggil `self.truth_table.tag_configure("active", background=ACCENT_SOFT, foreground=ACCENT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 837:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 838:
Kode:         # --- B. Pemetaan logika smart home
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 839:
Kode:         mapping = Card(wrap, "B. Pemetaan Logika Smart Home",
Penjelasan: Menetapkan variabel `mapping` dengan nilai `Card(wrap, "B. Pemetaan Logika Smart Home", "Rumus di bawah diambil langsung dari modul yang dipakai sistem...`.

Line 840:
Kode:                        "Rumus di bawah diambil langsung dari modul yang dipakai sistem, bukan dibuat ulang.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 839 (`mapping = Card(wrap, "B. Pemetaan Logika Smart Home",`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 841:
Kode:         mapping.pack(fill="x", pady=(16, 0))
Penjelasan: Memanggil `mapping.pack(fill="x", pady=(16, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 842:
Kode:         self.rule_frame = tk.Frame(mapping.body, bg=PANEL)
Penjelasan: Menetapkan variabel `self.rule_frame` dengan nilai `tk.Frame(mapping.body, bg=PANEL)`.

Line 843:
Kode:         self.rule_frame.pack(fill="x")
Penjelasan: Memanggil `self.rule_frame.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 844:
Kode:         self.rule_widgets: List[Dict[str, tk.Label]] = []
Penjelasan: Mendeklarasikan variabel `self.rule_widgets` bertipe `List[Dict[str, tk.Label]]` dengan nilai awal `[]`.

Hubungan antarbaris (fungsi `_build_logic`, baris 758-844): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 845:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 846:
Kode:     def _build_rule_row(self, name: str, tag: str) -> Dict[str, tk.Label]:
Penjelasan: Mendefinisikan fungsi `_build_rule_row` dengan parameter: self, name: str, tag: str dan tipe kembalian `Dict[str, tk.Label]`.

Line 847:
Kode:         card = tk.Frame(self.rule_frame, bg=PANEL_ALT, highlightbackground=BORDER_SOFT,
Penjelasan: Menetapkan variabel `card` dengan nilai `tk.Frame(self.rule_frame, bg=PANEL_ALT, highlightbackground=BORDER_SOFT, highlightthickness=1)`.

Line 848:
Kode:                         highlightthickness=1)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 847 (`card = tk.Frame(self.rule_frame, bg=PANEL_ALT, highlightb...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 849:
Kode:         card.pack(fill="x", pady=(0, 8))
Penjelasan: Memanggil `card.pack(fill="x", pady=(0, 8))` (hasilnya tidak disimpan; yang penting efeknya).

Line 850:
Kode:         inner = tk.Frame(card, bg=PANEL_ALT)
Penjelasan: Menetapkan variabel `inner` dengan nilai `tk.Frame(card, bg=PANEL_ALT)`.

Line 851:
Kode:         inner.pack(fill="x", padx=12, pady=10)
Penjelasan: Memanggil `inner.pack(fill="x", padx=12, pady=10)` (hasilnya tidak disimpan; yang penting efeknya).

Line 852:
Kode:         header = tk.Frame(inner, bg=PANEL_ALT)
Penjelasan: Menetapkan variabel `header` dengan nilai `tk.Frame(inner, bg=PANEL_ALT)`.

Line 853:
Kode:         header.pack(fill="x")
Penjelasan: Memanggil `header.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 854:
Kode:         title = tk.Label(header, text=name, bg=PANEL_ALT, fg=TEXT, font=FONTS["body_bold"])
Penjelasan: Menetapkan variabel `title` dengan nilai `tk.Label(header, text=name, bg=PANEL_ALT, fg=TEXT, font=FONTS["body_bold"])`.

Line 855:
Kode:         title.pack(side="left")
Penjelasan: Memanggil `title.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 856:
Kode:         result_pill = pill(header)
Penjelasan: Menetapkan variabel `result_pill` dengan nilai `pill(header)`.

Line 857:
Kode:         result_pill.pack(side="right")
Penjelasan: Memanggil `result_pill.pack(side="right")` (hasilnya tidak disimpan; yang penting efeknya).

Line 858:
Kode:         tk.Label(header, text=tag, bg=PANEL_ALT, fg=ACCENT, font=FONTS["caption"]).pack(
Penjelasan: Memanggil `tk.Label(header, text=tag, bg=PANEL_ALT, fg=ACCENT, font=FONTS["caption"]).pack( side="right", padx=(0, 10))` (hasilnya tidak disimpan; yang penting efeknya).

Line 859:
Kode:             side="right", padx=(0, 10))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 858 (`tk.Label(header, text=tag, bg=PANEL_ALT, fg=ACCENT, font=...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 860:
Kode:         expression = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=ACCENT,
Penjelasan: Menetapkan variabel `expression` dengan nilai `wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=ACCENT, font=FONTS["mono"], anchor="w", justify="l...`.

Line 861:
Kode:                                             font=FONTS["mono"], anchor="w", justify="left"), inner)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 860 (`expression = wrap_paragraph(tk.Label(inner, text="", bg=P...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 862:
Kode:         expression.pack(fill="x", pady=(6, 4))
Penjelasan: Memanggil `expression.pack(fill="x", pady=(6, 4))` (hasilnya tidak disimpan; yang penting efeknya).

Line 863:
Kode:         values = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=MUTED,
Penjelasan: Menetapkan variabel `values` dengan nilai `wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=MUTED, font=FONTS["small"], anchor="w", justify="l...`.

Line 864:
Kode:                                         font=FONTS["small"], anchor="w", justify="left"), inner)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 863 (`values = wrap_paragraph(tk.Label(inner, text="", bg=PANEL...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 865:
Kode:         values.pack(fill="x")
Penjelasan: Memanggil `values.pack(fill="x")` (hasilnya tidak disimpan; yang penting efeknya).

Line 866:
Kode:         reason = wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=DIM,
Penjelasan: Menetapkan variabel `reason` dengan nilai `wrap_paragraph(tk.Label(inner, text="", bg=PANEL_ALT, fg=DIM, font=FONTS["small"], anchor="w", justify="lef...`.

Line 867:
Kode:                                         font=FONTS["small"], anchor="w", justify="left"), inner)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 866 (`reason = wrap_paragraph(tk.Label(inner, text="", bg=PANEL...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 868:
Kode:         reason.pack(fill="x", pady=(3, 0))
Penjelasan: Memanggil `reason.pack(fill="x", pady=(3, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 869:
Kode:         return {"pill": result_pill, "expr": expression, "values": values, "reason": reason,
Penjelasan: Mengembalikan hasil ekspresi `{"pill": result_pill, "expr": expression, "values": values, "reason": reason, "title": title}` kepada pemanggil fungsi.

Line 870:
Kode:                 "title": title}
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 869 (`return {"pill": result_pill, "expr": expression, "values"...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `_build_rule_row`, baris 846-870): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 871:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 872:
Kode:     # -- interaksi ---------------------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 873:
Kode:     def on_sensor(self, field: str, value: bool) -> None:
Penjelasan: Mendefinisikan fungsi `on_sensor` dengan parameter: self, field: str, value: bool dan tipe kembalian `None`.

Line 874:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 875:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 876:
Kode:         label = next(lbl for f, lbl, _y, _n in SENSOR_ROWS if f == field)
Penjelasan: Menetapkan variabel `label` dengan nilai `next(lbl for f, lbl, _y, _n in SENSOR_ROWS if f == field)`.

Line 877:
Kode:         self._apply(lambda: self._set_sensor(field, label, value))
Penjelasan: Memanggil `self._apply(lambda: self._set_sensor(field, label, value))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_sensor`, baris 873-877): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 878:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 879:
Kode:     def _set_sensor(self, field: str, label: str, value: bool) -> str:
Penjelasan: Mendefinisikan fungsi `_set_sensor` dengan parameter: self, field: str, label: str, value: bool dan tipe kembalian `str`.

Line 880:
Kode:         setattr(self.home.state, field, value)
Penjelasan: Memanggil `setattr(self.home.state, field, value)` (hasilnya tidak disimpan; yang penting efeknya).

Line 881:
Kode:         return f"{label} diubah menjadi {'ON' if value else 'OFF'}."
Penjelasan: Mengembalikan hasil ekspresi `f"{label} diubah menjadi {'ON' if value else 'OFF'}."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_set_sensor`, baris 879-881): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 882:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 883:
Kode:     def on_security_mode(self, value: bool) -> None:
Penjelasan: Mendefinisikan fungsi `on_security_mode` dengan parameter: self, value: bool dan tipe kembalian `None`.

Line 884:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 885:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 886:
Kode:         self._apply(lambda: self._set_sensor("security_mode", "Mode keamanan", value))
Penjelasan: Memanggil `self._apply(lambda: self._set_sensor("security_mode", "Mode keamanan", value))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_security_mode`, baris 883-886): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 887:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 888:
Kode:     def on_energy_saving(self, value: bool) -> None:
Penjelasan: Mendefinisikan fungsi `on_energy_saving` dengan parameter: self, value: bool dan tipe kembalian `None`.

Line 889:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 890:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 891:
Kode:         self._apply(lambda: self._set_sensor("energy_saving_mode", "Mode hemat energi", value))
Penjelasan: Memanggil `self._apply(lambda: self._set_sensor("energy_saving_mode", "Mode hemat energi", value))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_energy_saving`, baris 888-891): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 892:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 893:
Kode:     def on_lighting_mode(self) -> None:
Penjelasan: Mendefinisikan fungsi `on_lighting_mode` dengan parameter: self dan tipe kembalian `None`.

Line 894:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 895:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 896:
Kode:         mode = LightingMode(self.mode_var.get())
Penjelasan: Menetapkan variabel `mode` dengan nilai `LightingMode(self.mode_var.get())`.

Line 897:
Kode:         self._apply(lambda: self._set_lighting_mode(mode))
Penjelasan: Memanggil `self._apply(lambda: self._set_lighting_mode(mode))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_lighting_mode`, baris 893-897): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 898:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 899:
Kode:     def on_lighting_mode_value(self, mode_value: str) -> None:
Penjelasan: Mendefinisikan fungsi `on_lighting_mode_value` dengan parameter: self, mode_value: str dan tipe kembalian `None`. Tujuan: Mengubah mode lampu dari nilai teks (dipakai juga oleh test GUI).

Line 900:
Kode:         """Mengubah mode lampu dari nilai teks (dipakai juga oleh test GUI)."""
Penjelasan: Bagian docstring `on_lighting_mode_value`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 901:
Kode:         self.mode_var.set(mode_value)
Penjelasan: Memanggil `self.mode_var.set(mode_value)` (hasilnya tidak disimpan; yang penting efeknya).

Line 902:
Kode:         self.on_lighting_mode()
Penjelasan: Memanggil `self.on_lighting_mode()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_lighting_mode_value`, baris 899-902): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengubah mode lampu dari nilai teks (dipakai juga oleh test GUI).

Line 903:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 904:
Kode:     def _set_lighting_mode(self, mode: LightingMode) -> str:
Penjelasan: Mendefinisikan fungsi `_set_lighting_mode` dengan parameter: self, mode: LightingMode dan tipe kembalian `str`.

Line 905:
Kode:         previous = self.home.mode
Penjelasan: Menetapkan variabel `previous` dengan nilai `self.home.mode`.

Line 906:
Kode:         self.home.mode = mode
Penjelasan: Menetapkan variabel `self.home.mode` dengan nilai `mode`.

Line 907:
Kode:         return f"Mode lampu: {previous.value} → {mode.value}."
Penjelasan: Mengembalikan hasil ekspresi `f"Mode lampu: {previous.value} → {mode.value}."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_set_lighting_mode`, baris 904-907): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 908:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 909:
Kode:     def on_strategy(self, which: str, value: bool) -> None:
Penjelasan: Mendefinisikan fungsi `on_strategy` dengan parameter: self, which: str, value: bool dan tipe kembalian `None`.

Line 910:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 911:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 912:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 913:
Kode:         def action() -> str:
Penjelasan: Mendefinisikan fungsi `action` dengan parameter: (tanpa parameter) dan tipe kembalian `str`.

Line 914:
Kode:             if which == "shutdown":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `which == "shutdown"` bernilai True.

Line 915:
Kode:                 self.home.policy.shutdown_enabled = value
Penjelasan: Menetapkan variabel `self.home.policy.shutdown_enabled` dengan nilai `value`.

Line 916:
Kode:                 return f"Strategy 1 (shutdown) {'ON' if value else 'OFF'}."
Penjelasan: Mengembalikan hasil ekspresi `f"Strategy 1 (shutdown) {'ON' if value else 'OFF'}."` kepada pemanggil fungsi.

Line 917:
Kode:             self.home.policy.limits_enabled = value
Penjelasan: Menetapkan variabel `self.home.policy.limits_enabled` dengan nilai `value`.

Line 918:
Kode:             return f"Strategy 2 (batas penggunaan) {'ON' if value else 'OFF'}."
Penjelasan: Mengembalikan hasil ekspresi `f"Strategy 2 (batas penggunaan) {'ON' if value else 'OFF'}."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `action`, baris 913-918): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 919:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 920:
Kode:         self._apply(action)
Penjelasan: Memanggil `self._apply(action)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_strategy`, baris 909-920): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 921:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 922:
Kode:     def on_device(self, name: str) -> None:
Penjelasan: Mendefinisikan fungsi `on_device` dengan parameter: self, name: str dan tipe kembalian `None`.

Line 923:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 924:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 925:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 926:
Kode:         def action() -> str:
Penjelasan: Mendefinisikan fungsi `action` dengan parameter: (tanpa parameter) dan tipe kembalian `str`.

Line 927:
Kode:             device = self.home.manager.find(name)
Penjelasan: Menetapkan variabel `device` dengan nilai `self.home.manager.find(name)`.

Line 928:
Kode:             if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 929:
Kode:                 if device.spec.category == CATEGORY_ESSENTIAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.category == CATEGORY_ESSENTIAL` bernilai True.

Line 930:
Kode:                     return f"Ditolak: {name} perangkat esensial, harus tetap aktif."
Penjelasan: Mengembalikan hasil ekspresi `f"Ditolak: {name} perangkat esensial, harus tetap aktif."` kepada pemanggil fungsi.

Line 931:
Kode:                 self.home.manager.turn_off(name)
Penjelasan: Memanggil `self.home.manager.turn_off(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 932:
Kode:                 return f"{name} dimatikan."
Penjelasan: Mengembalikan hasil ekspresi `f"{name} dimatikan."` kepada pemanggil fungsi.

Line 933:
Kode:             decision = request_turn_on(self.home.manager, name, self.home.context(),
Penjelasan: Menetapkan variabel `decision` dengan nilai `request_turn_on(self.home.manager, name, self.home.context(), self.home.policy)`.

Line 934:
Kode:                                        self.home.policy)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 933 (`decision = request_turn_on(self.home.manager, name, self....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 935:
Kode:             prefix = "Berhasil dinyalakan. " if decision.allowed else "Ditolak. "
Penjelasan: Menetapkan variabel `prefix` dengan nilai `"Berhasil dinyalakan. " if decision.allowed else "Ditolak. "`.

Line 936:
Kode:             return prefix + decision.reason
Penjelasan: Mengembalikan hasil ekspresi `prefix + decision.reason` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `action`, baris 926-936): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 937:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 938:
Kode:         self._apply(action)
Penjelasan: Memanggil `self._apply(action)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_device`, baris 922-938): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 939:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 940:
Kode:     def on_advance(self) -> None:
Penjelasan: Mendefinisikan fungsi `on_advance` dengan parameter: self dan tipe kembalian `None`.

Line 941:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 942:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 943:
Kode:         raw = self.minutes_var.get().strip()
Penjelasan: Menetapkan variabel `raw` dengan nilai `self.minutes_var.get().strip()`.

Line 944:
Kode:         if not raw.isdigit() or int(raw) <= 0:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not raw.isdigit() or int(raw) <= 0` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 945:
Kode:             messagebox.showwarning("Waktu simulasi", "Masukkan jumlah menit (bilangan bulat > 0).",
Penjelasan: Memanggil `messagebox.showwarning("Waktu simulasi", "Masukkan jumlah menit (bilangan bulat > 0).", parent=self.root)` (hasilnya tidak disimpan; yang penting efeknya).

Line 946:
Kode:                                    parent=self.root)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 945 (`messagebox.showwarning("Waktu simulasi", "Masukkan jumlah...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 947:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 948:
Kode:         minutes = min(int(raw), 1440)
Penjelasan: Menetapkan variabel `minutes` dengan nilai `min(int(raw), 1440)`.

Line 949:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 950:
Kode:         def action() -> str:
Penjelasan: Mendefinisikan fungsi `action` dengan parameter: (tanpa parameter) dan tipe kembalian `str`.

Line 951:
Kode:             for _ in range(minutes):
Penjelasan: Perulangan for: variabel `_` mengambil tiap elemen dari `range(minutes)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 952:
Kode:                 self.home.manager.advance_minutes(1)
Penjelasan: Memanggil `self.home.manager.advance_minutes(1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 953:
Kode:                 for message in self.home.refresh():
Penjelasan: Perulangan for: variabel `message` mengambil tiap elemen dari `self.home.refresh()`, dan blok di bawahnya diulang untuk tiap elemen.

Line 954:
Kode:                     self._log(message)
Penjelasan: Memanggil `self._log(message)` (hasilnya tidak disimpan; yang penting efeknya).

Line 955:
Kode:             return f"Waktu simulasi dimajukan {minutes} menit."
Penjelasan: Mengembalikan hasil ekspresi `f"Waktu simulasi dimajukan {minutes} menit."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `action`, baris 950-955): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 956:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 957:
Kode:         self._apply(action)
Penjelasan: Memanggil `self._apply(action)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_advance`, baris 940-957): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 958:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 959:
Kode:     def on_new_day(self) -> None:
Penjelasan: Mendefinisikan fungsi `on_new_day` dengan parameter: self dan tipe kembalian `None`.

Line 960:
Kode:         if self._suppress:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `self._suppress` bernilai True.

Line 961:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 962:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 963:
Kode:         def action() -> str:
Penjelasan: Mendefinisikan fungsi `action` dengan parameter: (tanpa parameter) dan tipe kembalian `str`.

Line 964:
Kode:             self.home.manager.reset_day()
Penjelasan: Memanggil `self.home.manager.reset_day()` (hasilnya tidak disimpan; yang penting efeknya).

Line 965:
Kode:             return "Hari simulasi baru: penghitung harian di-reset."
Penjelasan: Mengembalikan hasil ekspresi `"Hari simulasi baru: penghitung harian di-reset."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `action`, baris 963-965): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 966:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 967:
Kode:         self._apply(action)
Penjelasan: Memanggil `self._apply(action)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_new_day`, baris 959-967): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 968:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 969:
Kode:     def on_reset(self) -> None:
Penjelasan: Mendefinisikan fungsi `on_reset` dengan parameter: self dan tipe kembalian `None`.

Line 970:
Kode:         if not messagebox.askyesno(
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not messagebox.askyesno( "Reset simulasi", "Kembalikan semua sensor, mode, dan perangkat ke kondisi awal?\n...` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 971:
Kode:                 "Reset simulasi",
Penjelasan: Lanjutan header yang dimulai pada baris 970: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 972:
Kode:                 "Kembalikan semua sensor, mode, dan perangkat ke kondisi awal?\n"
Penjelasan: Lanjutan header yang dimulai pada baris 970: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 973:
Kode:                 "Perubahan yang belum disimpan pada config akan hilang dari sesi ini.",
Penjelasan: Lanjutan header yang dimulai pada baris 970: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 974:
Kode:                 parent=self.root):
Penjelasan: Lanjutan header yang dimulai pada baris 970: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 975:
Kode:             return
Penjelasan: Keluar dari fungsi tanpa nilai (None).

Line 976:
Kode:         self.home = self._new_home()
Penjelasan: Menetapkan variabel `self.home` dengan nilai `self._new_home()`.

Line 977:
Kode:         self._rebuild_device_rows()
Penjelasan: Memanggil `self._rebuild_device_rows()` (hasilnya tidak disimpan; yang penting efeknya).

Line 978:
Kode:         self._log("Simulasi di-reset ke kondisi awal.")
Penjelasan: Memanggil `self._log("Simulasi di-reset ke kondisi awal.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 979:
Kode:         self.refresh_all()
Penjelasan: Memanggil `self.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `on_reset`, baris 969-979): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 980:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 981:
Kode:     def select_operator(self, name: str) -> None:
Penjelasan: Mendefinisikan fungsi `select_operator` dengan parameter: self, name: str dan tipe kembalian `None`.

Line 982:
Kode:         self.operator_name = name
Penjelasan: Menetapkan variabel `self.operator_name` dengan nilai `name`.

Line 983:
Kode:         self._render_operator()
Penjelasan: Memanggil `self._render_operator()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `select_operator`, baris 981-983): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 984:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 985:
Kode:     def toggle_input(self, which: str) -> None:
Penjelasan: Mendefinisikan fungsi `toggle_input` dengan parameter: self, which: str dan tipe kembalian `None`.

Line 986:
Kode:         if which == "A":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `which == "A"` bernilai True.

Line 987:
Kode:             self.input_a = not self.input_a
Penjelasan: Menetapkan variabel `self.input_a` dengan nilai `not self.input_a`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 988:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 989:
Kode:             self.input_b = not self.input_b
Penjelasan: Menetapkan variabel `self.input_b` dengan nilai `not self.input_b`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 990:
Kode:         self._render_operator()
Penjelasan: Memanggil `self._render_operator()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `toggle_input`, baris 985-990): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 991:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 992:
Kode:     def _render_operator(self) -> None:
Penjelasan: Mendefinisikan fungsi `_render_operator` dengan parameter: self dan tipe kembalian `None`.

Line 993:
Kode:         name = self.operator_name
Penjelasan: Menetapkan variabel `name` dengan nilai `self.operator_name`.

Line 994:
Kode:         arity = operator_arity(name)
Penjelasan: Menetapkan variabel `arity` dengan nilai `operator_arity(name)`.

Line 995:
Kode:         for key, chip in self.operator_buttons.items():
Penjelasan: Perulangan for: variabel `(key, chip)` mengambil tiap elemen dari `self.operator_buttons.items()`, dan blok di bawahnya diulang untuk tiap elemen.

Line 996:
Kode:             active = key == name
Penjelasan: Menetapkan variabel `active` dengan nilai `key == name`.

Line 997:
Kode:             chip.configure(bg=ACCENT_SOFT if active else PANEL_ALT,
Penjelasan: Memanggil `chip.configure(bg=ACCENT_SOFT if active else PANEL_ALT, fg=ACCENT if active else MUTED)` (hasilnya tidak disimpan; yang penting efeknya).

Line 998:
Kode:                            fg=ACCENT if active else MUTED)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 997 (`chip.configure(bg=ACCENT_SOFT if active else PANEL_ALT,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 999:
Kode:         self.input_a_label.configure(text="1" if self.input_a else "0",
Penjelasan: Memanggil `self.input_a_label.configure(text="1" if self.input_a else "0", fg=ACCENT if self.input_a else DIM)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1000:
Kode:                                      fg=ACCENT if self.input_a else DIM)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 999 (`self.input_a_label.configure(text="1" if self.input_a els...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1001:
Kode:         if arity == 1:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `arity == 1` bernilai True.

Line 1002:
Kode:             self.input_b_label.pack_forget()
Penjelasan: Memanggil `self.input_b_label.pack_forget()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1003:
Kode:             self.input_b_button.pack_forget()
Penjelasan: Memanggil `self.input_b_button.pack_forget()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1004:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 1005:
Kode:             self.input_b_label.pack(side="left")
Penjelasan: Memanggil `self.input_b_label.pack(side="left")` (hasilnya tidak disimpan; yang penting efeknya).

Line 1006:
Kode:             self.input_b_button.pack(side="left", padx=(2, 0))
Penjelasan: Memanggil `self.input_b_button.pack(side="left", padx=(2, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 1007:
Kode:             self.input_b_label.configure(text="1" if self.input_b else "0",
Penjelasan: Memanggil `self.input_b_label.configure(text="1" if self.input_b else "0", fg=ACCENT if self.input_b else DIM)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1008:
Kode:                                          fg=ACCENT if self.input_b else DIM)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1007 (`self.input_b_label.configure(text="1" if self.input_b els...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1009:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1010:
Kode:         args = (self.input_a,) if arity == 1 else (self.input_a, self.input_b)
Penjelasan: Menetapkan variabel `args` dengan nilai `(self.input_a,) if arity == 1 else (self.input_a, self.input_b)`.

Line 1011:
Kode:         result = evaluate_operator(name, *args)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_operator(name, *args)`.

Line 1012:
Kode:         shown = ", ".join(str(int(v)) for v in args)
Penjelasan: Menetapkan variabel `shown` dengan nilai `", ".join(str(int(v)) for v in args)`.

Line 1013:
Kode:         self.output_label.configure(
Penjelasan: Memanggil `self.output_label.configure( text=f"{name}({shown}) = {int(result)}", fg=OK if result else DANGER)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1014:
Kode:             text=f"{name}({shown}) = {int(result)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1013 (`self.output_label.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1015:
Kode:             fg=OK if result else DANGER)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1013 (`self.output_label.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1016:
Kode:         self.operator_note.configure(text=OPERATOR_INFO[name])
Penjelasan: Memanggil `self.operator_note.configure(text=OPERATOR_INFO[name])` (hasilnya tidak disimpan; yang penting efeknya).

Line 1017:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1018:
Kode:         columns = ("A", "OUT") if arity == 1 else ("A", "B", "OUT")
Penjelasan: Menetapkan variabel `columns` dengan nilai `("A", "OUT") if arity == 1 else ("A", "B", "OUT")`.

Line 1019:
Kode:         self.truth_table.configure(columns=columns)
Penjelasan: Memanggil `self.truth_table.configure(columns=columns)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1020:
Kode:         for column in columns:
Penjelasan: Perulangan for: variabel `column` mengambil tiap elemen dari `columns`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1021:
Kode:             self.truth_table.heading(column, text=column)
Penjelasan: Memanggil `self.truth_table.heading(column, text=column)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1022:
Kode:             self.truth_table.column(column, width=52 if column != "OUT" else 72,
Penjelasan: Memanggil `self.truth_table.column(column, width=52 if column != "OUT" else 72, minwidth=44, stretch=False, anchor="ce...` (hasilnya tidak disimpan; yang penting efeknya).

Line 1023:
Kode:                                     minwidth=44, stretch=False, anchor="center")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1022 (`self.truth_table.column(column, width=52 if column != "OU...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1024:
Kode:         self.truth_table.delete(*self.truth_table.get_children())
Penjelasan: Memanggil `self.truth_table.delete(*self.truth_table.get_children())` (hasilnya tidak disimpan; yang penting efeknya).

Line 1025:
Kode:         for index, (inputs, output) in enumerate(truth_table(name)):
Penjelasan: Perulangan for: variabel `(index, (inputs, output))` mengambil tiap elemen dari `enumerate(truth_table(name))`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1026:
Kode:             row_values = tuple(str(int(v)) for v in inputs) + (str(int(output)),)
Penjelasan: Menetapkan variabel `row_values` dengan nilai `tuple(str(int(v)) for v in inputs) + (str(int(output)),)`.

Line 1027:
Kode:             tag = "active" if inputs == args else ""
Penjelasan: Menetapkan variabel `tag` dengan nilai `"active" if inputs == args else ""`.

Line 1028:
Kode:             self.truth_table.insert("", "end", iid=f"row{index}", values=row_values, tags=(tag,))
Penjelasan: Memanggil `self.truth_table.insert("", "end", iid=f"row{index}", values=row_values, tags=(tag,))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `_render_operator`, baris 992-1028): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1029:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1030:
Kode:     def update_logic(self) -> None:
Penjelasan: Mendefinisikan fungsi `update_logic` dengan parameter: self dan tipe kembalian `None`. Tujuan: Memetakan state simulasi ke rumus Boolean yang benar-benar dipakai kode.

Line 1031:
Kode:         """Memetakan state simulasi ke rumus Boolean yang benar-benar dipakai kode."""
Penjelasan: Bagian docstring `update_logic`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 1032:
Kode:         self._render_operator()
Penjelasan: Memanggil `self._render_operator()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1033:
Kode:         home = self.home
Penjelasan: Menetapkan variabel `home` dengan nilai `self.home`.

Line 1034:
Kode:         state = home.state
Penjelasan: Menetapkan variabel `state` dengan nilai `home.state`.

Line 1035:
Kode:         context = home.context()
Penjelasan: Menetapkan variabel `context` dengan nilai `home.context()`.

Line 1036:
Kode:         security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
Penjelasan: Menetapkan variabel `security` dengan nilai `evaluate_security(state.security_mode, state.door_open, state.motion_detected)`.

Line 1037:
Kode:         lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
Penjelasan: Menetapkan variabel `lighting` dengan nilai `evaluate_lighting(home.mode, state.occupied, state.dark)`.

Line 1038:
Kode:         mismatch = door_mismatch(state)
Penjelasan: Menetapkan variabel `mismatch` dengan nilai `door_mismatch(state)`.

Line 1039:
Kode:         quiet = no_activity(state)
Penjelasan: Menetapkan variabel `quiet` dengan nilai `no_activity(state)`.

Line 1040:
Kode:         incomplete = diagnostics_incomplete(state)
Penjelasan: Menetapkan variabel `incomplete` dengan nilai `diagnostics_incomplete(state)`.

Line 1041:
Kode:         allowed_nonessential = nonessential_allowed(context, home.policy)
Penjelasan: Menetapkan variabel `allowed_nonessential` dengan nilai `nonessential_allowed(context, home.policy)`.

Line 1042:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1043:
Kode:         bool_text = lambda v: "TRUE (1)" if v else "FALSE (0)"
Penjelasan: Menetapkan variabel `bool_text` dengan nilai `lambda v: "TRUE (1)" if v else "FALSE (0)"`.

Line 1044:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1045:
Kode:         rules = [
Penjelasan: Menetapkan variabel `rules` dengan nilai `[ ("Alarm keamanan", "security · AND · OR", "alarm_active = security_mode AND (door_open OR motion_detected...`.

Line 1046:
Kode:             ("Alarm keamanan", "security · AND · OR",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1047:
Kode:              "alarm_active = security_mode AND (door_open OR motion_detected)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1048:
Kode:              f"security_mode={int(state.security_mode)}  door_open={int(state.door_open)}  "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1049:
Kode:              f"motion_detected={int(state.motion_detected)}\n"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1050:
Kode:              f"activity_detected = {int(security.activity_detected)}  →  "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1051:
Kode:              f"alarm_active = {bool_text(security.alarm_active)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1052:
Kode:              security.reason),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1053:
Kode:             ("Lampu otomatis (AUTO)", "lighting · AND",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1054:
Kode:              "lamp_on = occupied AND dark    (dipakai hanya saat mode AUTO)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1055:
Kode:              f"mode={home.mode.value}  occupied={int(state.occupied)}  dark={int(state.dark)}\n"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1056:
Kode:              f"auto_decision = {bool_text(lighting.auto_decision)}  →  "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1057:
Kode:              f"lamp_on = {bool_text(lighting.lamp_on)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1058:
Kode:              lighting.reason),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1059:
Kode:             ("Diagnostik sensor pintu", "sensors · XOR",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1060:
Kode:              "door_mismatch = door_open XOR door_open_redundant",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1061:
Kode:              f"door_open={int(state.door_open)}  door_open_redundant={int(state.door_open_redundant)}"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1062:
Kode:              f"  →  door_mismatch = {bool_text(mismatch)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1063:
Kode:              "TRUE berarti kedua sensor pintu memberi hasil berbeda; ini penanda untuk diperiksa, "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1064:
Kode:              "bukan bukti sensor tertentu rusak. Nilai ini tidak memicu aktuator."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1065:
Kode:             ("Deteksi tidak ada aktivitas", "sensors · NOR",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1066:
Kode:              "no_activity = NOR(door_open, motion_detected)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1067:
Kode:              f"door_open={int(state.door_open)}  motion_detected={int(state.motion_detected)}"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1068:
Kode:              f"  →  no_activity = {bool_text(quiet)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1069:
Kode:              "TRUE berarti pintu tertutup dan tidak ada gerakan: kondisi rumah benar-benar sepi."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1070:
Kode:             ("Kelengkapan diagnostik", "sensors · NAND · NOT",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1071:
Kode:              "diagnostics_incomplete = NAND(NOT door_mismatch, motion_sensor_online)",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1072:
Kode:              f"door_consistent={int(not mismatch)}  motion_sensor_online="
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1073:
Kode:              f"{int(state.motion_sensor_online)}  →  "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1074:
Kode:              f"diagnostics_incomplete = {bool_text(incomplete)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1075:
Kode:              "TRUE berarti tidak semua kondisi diagnostik terpenuhi (sensor pintu tidak konsisten "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1076:
Kode:              "atau sensor gerak offline)."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1077:
Kode:             ("Shutdown Non-essential (Strategy 1)", "energy · AND · NOT",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1078:
Kode:              "nonessential_allowed = occupied AND NOT energy_saving_mode",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1079:
Kode:              f"occupied={int(context.occupied)}  energy_saving_mode="
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1080:
Kode:              f"{int(context.energy_saving_mode)}  shutdown_enabled="
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1081:
Kode:              f"{int(home.policy.shutdown_enabled)}\n"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1082:
Kode:              f"nonessential_allowed = {bool_text(allowed_nonessential)}",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1083:
Kode:              "Bila TRUE, perangkat Non-essential boleh menyala. Bila FALSE, perangkat "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1084:
Kode:              "Non-essential dimatikan otomatis oleh enforce_policy()."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1085:
Kode:             ("Batas penggunaan (Strategy 2)", "energy · OR",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1086:
Kode:              "usage_blocked = duration_limit OR frequency_limit OR inactivity_exceeded",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1087:
Kode:              self._usage_summary(),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1088:
Kode:              "Ketiga flag berasal dari usage_flags(): data numerik (menit, jumlah aktivasi) "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1089:
Kode:              "dikonversi menjadi Boolean sebelum dievaluasi."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1090:
Kode:             ("Perangkat Conditional", "energy · identity",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1091:
Kode:              "allowed = condition_met(condition, context)   # 'lamp' | 'occupied'",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1092:
Kode:              self._conditional_summary(context),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1093:
Kode:              "Perangkat Conditional hanya mengikuti kondisinya sendiri; tidak terkena "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1094:
Kode:              "Strategy 1 maupun Strategy 2."),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1095:
Kode:         ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1045 (`rules = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1096:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1097:
Kode:         while len(self.rule_widgets) < len(rules):
Penjelasan: Perulangan while: blok di bawahnya diulang selama `len(self.rule_widgets) < len(rules)` bernilai True.

Line 1098:
Kode:             self.rule_widgets.append(self._build_rule_row("", ""))
Penjelasan: Memanggil `self.rule_widgets.append(self._build_rule_row("", ""))` (hasilnya tidak disimpan; yang penting efeknya).

Line 1099:
Kode:         for widget, (name, tag, expression, values, reason) in zip(self.rule_widgets, rules):
Penjelasan: Perulangan for: variabel `(widget, (name, tag, expression, values, reason))` mengambil tiap elemen dari `zip(self.rule_widgets, rules)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1100:
Kode:             widget["title"].configure(text=name)
Penjelasan: Memanggil `widget["title"].configure(text=name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1101:
Kode:             widget["expr"].configure(text=expression)
Penjelasan: Memanggil `widget["expr"].configure(text=expression)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1102:
Kode:             widget["values"].configure(text=values)
Penjelasan: Memanggil `widget["values"].configure(text=values)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1103:
Kode:             widget["reason"].configure(text=reason)
Penjelasan: Memanggil `widget["reason"].configure(text=reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1104:
Kode:             result_text, ok = self._rule_result(name, security, lighting, mismatch, quiet,
Penjelasan: Menetapkan variabel `(result_text, ok)` dengan nilai `self._rule_result(name, security, lighting, mismatch, quiet, incomplete, allowed_nonessential, context)`.

Line 1105:
Kode:                                                 incomplete, allowed_nonessential, context)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1104 (`result_text, ok = self._rule_result(name, security, light...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1106:
Kode:             set_pill(widget["pill"], result_text,
Penjelasan: Memanggil `set_pill(widget["pill"], result_text, OK if ok else MUTED, OK_SOFT if ok else NEUTRAL_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1107:
Kode:                      OK if ok else MUTED, OK_SOFT if ok else NEUTRAL_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1106 (`set_pill(widget["pill"], result_text,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1108:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1109:
Kode:         stop = self._next_action(context, security, lighting)
Penjelasan: Menetapkan variabel `stop` dengan nilai `self._next_action(context, security, lighting)`.

Line 1110:
Kode:         self.chain_note.configure(
Penjelasan: Memanggil `self.chain_note.configure( text="Contoh alur saat ini: " + stop)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1111:
Kode:             text="Contoh alur saat ini: " + stop)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1110 (`self.chain_note.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `update_logic`, baris 1030-1111): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memetakan state simulasi ke rumus Boolean yang benar-benar dipakai kode.

Line 1112:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1113:
Kode:     def _rule_result(self, name, security, lighting, mismatch, quiet, incomplete,
Penjelasan: Mendefinisikan fungsi `_rule_result` dengan parameter: self, name, security, lighting, mismatch, quiet, incomplete, allowed_nonessential, context dan tipe kembalian `Tuple[str, bool]`.

Line 1114:
Kode:                      allowed_nonessential, context) -> Tuple[str, bool]:
Penjelasan: Lanjutan header yang dimulai pada baris 1113: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 1115:
Kode:         mapping = {
Penjelasan: Menetapkan variabel `mapping` dengan nilai `{ "Alarm keamanan": (security.alarm_active, "ALARM AKTIF", "ALARM MATI"), "Lampu otomatis (AUTO)": (lightin...`.

Line 1116:
Kode:             "Alarm keamanan": (security.alarm_active, "ALARM AKTIF", "ALARM MATI"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1117:
Kode:             "Lampu otomatis (AUTO)": (lighting.lamp_on, "LAMPU ON", "LAMPU OFF"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1118:
Kode:             "Diagnostik sensor pintu": (mismatch, "TIDAK KONSISTEN", "KONSISTEN"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1119:
Kode:             "Deteksi tidak ada aktivitas": (quiet, "RUMAH SEPI", "ADA AKTIVITAS"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1120:
Kode:             "Kelengkapan diagnostik": (incomplete, "PERLU DIPERIKSA", "LENGKAP"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1121:
Kode:             "Shutdown Non-essential (Strategy 1)": (allowed_nonessential,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1122:
Kode:                                                     "DIIZINKAN", "DIBLOKIR"),
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1123:
Kode:         }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1115 (`mapping = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1124:
Kode:         if name in mapping:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `name in mapping` bernilai True.

Line 1125:
Kode:             value, yes, no = mapping[name]
Penjelasan: Menetapkan variabel `(value, yes, no)` dengan nilai `mapping[name]`.

Line 1126:
Kode:             return (yes if value else no, value)
Penjelasan: Mengembalikan hasil ekspresi `(yes if value else no, value)` kepada pemanggil fungsi.

Line 1127:
Kode:         if name == "Batas penggunaan (Strategy 2)":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `name == "Batas penggunaan (Strategy 2)"` bernilai True.

Line 1128:
Kode:             blocked = [d for d in self.home.manager.devices
Penjelasan: Menetapkan variabel `blocked` dengan nilai `[d for d in self.home.manager.devices if self._is_nonessential(d) and any(usage_flags(d, activation=True))]`.

Line 1129:
Kode:                        if self._is_nonessential(d)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1128 (`blocked = [d for d in self.home.manager.devices`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1130:
Kode:                        and any(usage_flags(d, activation=True))]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1128 (`blocked = [d for d in self.home.manager.devices`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 1131:
Kode:             return (f"{len(blocked)} DIBLOKIR" if blocked else "TIDAK ADA",
Penjelasan: Mengembalikan hasil ekspresi `(f"{len(blocked)} DIBLOKIR" if blocked else "TIDAK ADA", not blocked)` kepada pemanggil fungsi.

Line 1132:
Kode:                     not blocked)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1131 (`return (f"{len(blocked)} DIBLOKIR" if blocked else "TIDAK...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 1133:
Kode:         # Perangkat Conditional
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 1134:
Kode:         devices = [d for d in self.home.manager.devices
Penjelasan: Menetapkan variabel `devices` dengan nilai `[d for d in self.home.manager.devices if d.spec.category == CATEGORY_CONDITIONAL]`.

Line 1135:
Kode:                    if d.spec.category == CATEGORY_CONDITIONAL]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1134 (`devices = [d for d in self.home.manager.devices`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1136:
Kode:         ready = [d for d in devices if em.condition_met(d.spec.condition, context)]
Penjelasan: Menetapkan variabel `ready` dengan nilai `[d for d in devices if em.condition_met(d.spec.condition, context)]`.

Line 1137:
Kode:         return (f"{len(ready)}/{len(devices)} SIAP", bool(devices) and len(ready) == len(devices))
Penjelasan: Mengembalikan hasil ekspresi `(f"{len(ready)}/{len(devices)} SIAP", bool(devices) and len(ready) == len(devices))` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `_rule_result`, baris 1113-1137): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1138:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1139:
Kode:     @staticmethod
Penjelasan: Dekorator `@staticmethod`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 1140:
Kode:     def _is_nonessential(device: Appliance) -> bool:
Penjelasan: Mendefinisikan fungsi `_is_nonessential` dengan parameter: device: Appliance dan tipe kembalian `bool`.

Line 1141:
Kode:         return device.spec.category == CATEGORY_NON_ESSENTIAL
Penjelasan: Mengembalikan hasil ekspresi `device.spec.category == CATEGORY_NON_ESSENTIAL` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_is_nonessential`, baris 1140-1141): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1142:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1143:
Kode:     def _usage_summary(self) -> str:
Penjelasan: Mendefinisikan fungsi `_usage_summary` dengan parameter: self dan tipe kembalian `str`.

Line 1144:
Kode:         lines = []
Penjelasan: Menetapkan variabel `lines` dengan nilai `[]`.

Line 1145:
Kode:         for device in self.home.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.home.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1146:
Kode:             if not self._is_nonessential(device):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not self._is_nonessential(device)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 1147:
Kode:                 continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 1148:
Kode:             duration, frequency, inactivity = usage_flags(device, activation=True)
Penjelasan: Menetapkan variabel `(duration, frequency, inactivity)` dengan nilai `usage_flags(device, activation=True)`.

Line 1149:
Kode:             lines.append(f"{device.spec.name}: durasi={int(duration)} "
Penjelasan: Memanggil `lines.append(f"{device.spec.name}: durasi={int(duration)} " f"frekuensi={int(frequency)} inaktivitas={int(i...` (hasilnya tidak disimpan; yang penting efeknya).

Line 1150:
Kode:                          f"frekuensi={int(frequency)} inaktivitas={int(inactivity)}  →  "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1149 (`lines.append(f"{device.spec.name}: durasi={int(duration)} "`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1151:
Kode:                          f"usage_blocked={int(duration or frequency or inactivity)} "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1149 (`lines.append(f"{device.spec.name}: durasi={int(duration)} "`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1152:
Kode:                          f"(menit={device.minutes_today}, aktivasi={device.activations_today}, "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1149 (`lines.append(f"{device.spec.name}: durasi={int(duration)} "`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1153:
Kode:                          f"idle={device.idle_minutes})")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1149 (`lines.append(f"{device.spec.name}: durasi={int(duration)} "`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1154:
Kode:         return "\n".join(lines) if lines else "Tidak ada perangkat Non-essential pada konfigurasi."
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines) if lines else "Tidak ada perangkat Non-essential pada konfigurasi."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_usage_summary`, baris 1143-1154): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1155:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1156:
Kode:     def _conditional_summary(self, context) -> str:
Penjelasan: Mendefinisikan fungsi `_conditional_summary` dengan parameter: self, context dan tipe kembalian `str`.

Line 1157:
Kode:         lines = []
Penjelasan: Menetapkan variabel `lines` dengan nilai `[]`.

Line 1158:
Kode:         for device in self.home.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `self.home.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1159:
Kode:             if device.spec.category != CATEGORY_CONDITIONAL:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.spec.category != CATEGORY_CONDITIONAL` bernilai True.

Line 1160:
Kode:                 continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 1161:
Kode:             met = em.condition_met(device.spec.condition, context)
Penjelasan: Menetapkan variabel `met` dengan nilai `em.condition_met(device.spec.condition, context)`.

Line 1162:
Kode:             lines.append(f"{device.spec.name}: condition='{device.spec.condition}'  →  "
Penjelasan: Memanggil `lines.append(f"{device.spec.name}: condition='{device.spec.condition}' → " f"terpenuhi={int(met)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 1163:
Kode:                          f"terpenuhi={int(met)}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1162 (`lines.append(f"{device.spec.name}: condition='{device.spe...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1164:
Kode:         return "\n".join(lines) if lines else "Tidak ada perangkat Conditional pada konfigurasi."
Penjelasan: Mengembalikan hasil ekspresi `"\n".join(lines) if lines else "Tidak ada perangkat Conditional pada konfigurasi."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `_conditional_summary`, baris 1156-1164): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1165:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1166:
Kode:     def _next_action(self, context, security, lighting) -> str:
Penjelasan: Mendefinisikan fungsi `_next_action` dengan parameter: self, context, security, lighting dan tipe kembalian `str`.

Line 1167:
Kode:         if security.alarm_active:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `security.alarm_active` bernilai True.

Line 1168:
Kode:             return ("sensor mendeteksi aktivitas → alarm_active = TRUE → "
Penjelasan: Mengembalikan hasil ekspresi `"sensor mendeteksi aktivitas → alarm_active = TRUE → " "sistem menandai status ALARM AKTIF di dashboard."` kepada pemanggil fungsi.

Line 1169:
Kode:                     "sistem menandai status ALARM AKTIF di dashboard.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1168 (`return ("sensor mendeteksi aktivitas → alarm_active = TRU...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1170:
Kode:         if lighting.lamp_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `lighting.lamp_on` bernilai True.

Line 1171:
Kode:             return ("occupied AND dark → lamp_on = TRUE → Main Lighting dinyalakan otomatis "
Penjelasan: Mengembalikan hasil ekspresi `"occupied AND dark → lamp_on = TRUE → Main Lighting dinyalakan otomatis " "oleh refresh()."` kepada pemanggil fungsi.

Line 1172:
Kode:                     "oleh refresh().")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1171 (`return ("occupied AND dark → lamp_on = TRUE → Main Lighti...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1173:
Kode:         if not nonessential_allowed(context, self.home.policy):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not nonessential_allowed(context, self.home.policy)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 1174:
Kode:             return ("occupied AND NOT energy_saving_mode = FALSE → perangkat Non-essential "
Penjelasan: Mengembalikan hasil ekspresi `"occupied AND NOT energy_saving_mode = FALSE → perangkat Non-essential " "dimatikan otomatis."` kepada pemanggil fungsi.

Line 1175:
Kode:                     "dimatikan otomatis.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1174 (`return ("occupied AND NOT energy_saving_mode = FALSE → pe...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1176:
Kode:         return ("semua input saat ini menghasilkan kondisi aman; tidak ada aktuator yang "
Penjelasan: Mengembalikan hasil ekspresi `"semua input saat ini menghasilkan kondisi aman; tidak ada aktuator yang " "berubah pada evaluasi terakhir."` kepada pemanggil fungsi.

Line 1177:
Kode:                 "berubah pada evaluasi terakhir.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1176 (`return ("semua input saat ini menghasilkan kondisi aman; ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `_next_action`, baris 1166-1177): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1178:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1179:
Kode:     # -- sinkronisasi tampilan ---------------------------------------------
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 1180:
Kode:     def refresh_all(self) -> None:
Penjelasan: Mendefinisikan fungsi `refresh_all` dengan parameter: self dan tipe kembalian `None`. Tujuan: Menarik ulang state dari simulasi lalu memperbarui seluruh tampilan.

Line 1181:
Kode:         """Menarik ulang state dari simulasi lalu memperbarui seluruh tampilan."""
Penjelasan: Bagian docstring `refresh_all`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 1182:
Kode:         self._suppress = True
Penjelasan: Menetapkan variabel `self._suppress` dengan nilai `True`.

Line 1183:
Kode:         try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 1184:
Kode:             self._sync_settings()
Penjelasan: Memanggil `self._sync_settings()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1185:
Kode:         finally:
Penjelasan: Blok finally: selalu dijalankan setelah try/except.

Line 1186:
Kode:             self._suppress = False
Penjelasan: Menetapkan variabel `self._suppress` dengan nilai `False`.

Line 1187:
Kode:         self.update_dashboard()
Penjelasan: Memanggil `self.update_dashboard()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1188:
Kode:         self.update_logic()
Penjelasan: Memanggil `self.update_logic()` (hasilnya tidak disimpan; yang penting efeknya).

Line 1189:
Kode:         coverage = f"{sum(1 for d in self.home.manager.devices if d.is_on)}/"\
Penjelasan: Menetapkan variabel `coverage` dengan nilai `f"{sum(1 for d in self.home.manager.devices if d.is_on)}/"\ f"{len(self.home.manager.devices)} perangkat ak...`.

Line 1190:
Kode:                    f"{len(self.home.manager.devices)} perangkat aktif\n"\
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1189 (`coverage = f"{sum(1 for d in self.home.manager.devices if...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1191:
Kode:                    f"Mode lampu: {self.home.mode.value}\n"\
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1189 (`coverage = f"{sum(1 for d in self.home.manager.devices if...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1192:
Kode:                    f"Keamanan: {'ON' if self.home.state.security_mode else 'OFF'}"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1189 (`coverage = f"{sum(1 for d in self.home.manager.devices if...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1193:
Kode:         self.footer_state.configure(text=coverage)
Penjelasan: Memanggil `self.footer_state.configure(text=coverage)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `refresh_all`, baris 1180-1193): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menarik ulang state dari simulasi lalu memperbarui seluruh tampilan.

Line 1194:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1195:
Kode:     def _sync_settings(self) -> None:
Penjelasan: Mendefinisikan fungsi `_sync_settings` dengan parameter: self dan tipe kembalian `None`.

Line 1196:
Kode:         home = self.home
Penjelasan: Menetapkan variabel `home` dengan nilai `self.home`.

Line 1197:
Kode:         state = home.state
Penjelasan: Menetapkan variabel `state` dengan nilai `home.state`.

Line 1198:
Kode:         for field, _label, _yes, _no in SENSOR_ROWS:
Penjelasan: Perulangan for: variabel `(field, _label, _yes, _no)` mengambil tiap elemen dari `SENSOR_ROWS`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1199:
Kode:             self.sensor_toggles[field].set(getattr(state, field))
Penjelasan: Memanggil `self.sensor_toggles[field].set(getattr(state, field))` (hasilnya tidak disimpan; yang penting efeknya).

Line 1200:
Kode:         self.security_toggle.set(state.security_mode)
Penjelasan: Memanggil `self.security_toggle.set(state.security_mode)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1201:
Kode:         self.eco_toggle.set(state.energy_saving_mode)
Penjelasan: Memanggil `self.eco_toggle.set(state.energy_saving_mode)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1202:
Kode:         self.strategy1_toggle.set(home.policy.shutdown_enabled)
Penjelasan: Memanggil `self.strategy1_toggle.set(home.policy.shutdown_enabled)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1203:
Kode:         self.strategy2_toggle.set(home.policy.limits_enabled)
Penjelasan: Memanggil `self.strategy2_toggle.set(home.policy.limits_enabled)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1204:
Kode:         self.mode_var.set(home.mode.value)
Penjelasan: Memanggil `self.mode_var.set(home.mode.value)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1205:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1206:
Kode:         security = evaluate_security(state.security_mode, state.door_open, state.motion_detected)
Penjelasan: Menetapkan variabel `security` dengan nilai `evaluate_security(state.security_mode, state.door_open, state.motion_detected)`.

Line 1207:
Kode:         if security.alarm_active:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `security.alarm_active` bernilai True.

Line 1208:
Kode:             set_pill(self.security_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)
Penjelasan: Memanggil `set_pill(self.security_pill, "ALARM AKTIF", DANGER, DANGER_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1209:
Kode:         elif state.security_mode:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `state.security_mode` bernilai True.

Line 1210:
Kode:             set_pill(self.security_pill, "AMAN / SECURE", OK, OK_SOFT)
Penjelasan: Memanggil `set_pill(self.security_pill, "AMAN / SECURE", OK, OK_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1211:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 1212:
Kode:             set_pill(self.security_pill, "MODE KEAMANAN OFF", MUTED, NEUTRAL_SOFT)
Penjelasan: Memanggil `set_pill(self.security_pill, "MODE KEAMANAN OFF", MUTED, NEUTRAL_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1213:
Kode:         self.security_reason.configure(text=security.reason)
Penjelasan: Memanggil `self.security_reason.configure(text=security.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1214:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1215:
Kode:         lighting = evaluate_lighting(home.mode, state.occupied, state.dark)
Penjelasan: Menetapkan variabel `lighting` dengan nilai `evaluate_lighting(home.mode, state.occupied, state.dark)`.

Line 1216:
Kode:         set_pill(self.lighting_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF",
Penjelasan: Memanggil `set_pill(self.lighting_pill, "LAMPU ON" if lighting.lamp_on else "LAMPU OFF", ACCENT if lighting.lamp_on el...` (hasilnya tidak disimpan; yang penting efeknya).

Line 1217:
Kode:                  ACCENT if lighting.lamp_on else MUTED,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1216 (`set_pill(self.lighting_pill, "LAMPU ON" if lighting.lamp_...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1218:
Kode:                  ACCENT_SOFT if lighting.lamp_on else NEUTRAL_SOFT)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1216 (`set_pill(self.lighting_pill, "LAMPU ON" if lighting.lamp_...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1219:
Kode:         self.lighting_reason.configure(text=lighting.reason)
Penjelasan: Memanggil `self.lighting_reason.configure(text=lighting.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1220:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1221:
Kode:         context = home.context()
Penjelasan: Menetapkan variabel `context` dengan nilai `home.context()`.

Line 1222:
Kode:         self.energy_note.configure(
Penjelasan: Memanggil `self.energy_note.configure( text=f"nonessential_allowed = occupied AND NOT energy_saving_mode → " f"{int(no...` (hasilnya tidak disimpan; yang penting efeknya).

Line 1223:
Kode:             text=f"nonessential_allowed = occupied AND NOT energy_saving_mode → "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1222 (`self.energy_note.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1224:
Kode:                  f"{int(nonessential_allowed(context, home.policy))}   |   "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1222 (`self.energy_note.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1225:
Kode:                  f"total kWh hari ini (simulasi): {total_energy_kwh(home.manager):.4f}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1222 (`self.energy_note.configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1226:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1227:
Kode:         for device in home.manager.devices:
Penjelasan: Perulangan for: variabel `device` mengambil tiap elemen dari `home.manager.devices`, dan blok di bawahnya diulang untuk tiap elemen.

Line 1228:
Kode:             widgets = self.device_rows[device.spec.name]
Penjelasan: Menetapkan variabel `widgets` dengan nilai `self.device_rows[device.spec.name]`.

Line 1229:
Kode:             decision = em.evaluate_device(device, context, home.policy,
Penjelasan: Menetapkan variabel `decision` dengan nilai `em.evaluate_device(device, context, home.policy, activation=not device.is_on)`.

Line 1230:
Kode:                                           activation=not device.is_on)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1229 (`decision = em.evaluate_device(device, context, home.policy,`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1231:
Kode:             if device.is_on:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `device.is_on` bernilai True.

Line 1232:
Kode:                 set_pill(widgets["pill"], "ON", ACCENT, ACCENT_SOFT)
Penjelasan: Memanggil `set_pill(widgets["pill"], "ON", ACCENT, ACCENT_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1233:
Kode:                 widgets["button"].configure(text="Matikan")
Penjelasan: Memanggil `widgets["button"].configure(text="Matikan")` (hasilnya tidak disimpan; yang penting efeknya).

Line 1234:
Kode:             else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 1235:
Kode:                 set_pill(widgets["pill"], "OFF", MUTED, NEUTRAL_SOFT)
Penjelasan: Memanggil `set_pill(widgets["pill"], "OFF", MUTED, NEUTRAL_SOFT)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1236:
Kode:                 widgets["button"].configure(text="Nyalakan")
Penjelasan: Memanggil `widgets["button"].configure(text="Nyalakan")` (hasilnya tidak disimpan; yang penting efeknya).

Line 1237:
Kode:             widgets["meta"].configure(
Penjelasan: Memanggil `widgets["meta"].configure( text=f"{device.spec.category} · {device.spec.power_w:.0f} W · " f"{device.minute...` (hasilnya tidak disimpan; yang penting efeknya).

Line 1238:
Kode:                 text=f"{device.spec.category} · {device.spec.power_w:.0f} W · "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1237 (`widgets["meta"].configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 1239:
Kode:                      f"{device.minutes_today} menit hari ini\n{decision.reason}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 1237 (`widgets["meta"].configure(`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `_sync_settings`, baris 1195-1239): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 1240:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1241:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1242:
Kode: def main() -> None:
Penjelasan: Mendefinisikan fungsi `main` dengan parameter: (tanpa parameter) dan tipe kembalian `None`. Tujuan: Menjalankan aplikasi GUI.

Line 1243:
Kode:     """Menjalankan aplikasi GUI."""
Penjelasan: Bagian docstring `main`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 1244:
Kode:     root = tk.Tk()
Penjelasan: Menetapkan variabel `root` dengan nilai `tk.Tk()`.

Line 1245:
Kode:     SmartHomeApp(root)
Penjelasan: Memanggil `SmartHomeApp(root)` (hasilnya tidak disimpan; yang penting efeknya).

Line 1246:
Kode:     root.mainloop()
Penjelasan: Memanggil `root.mainloop()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `main`, baris 1242-1246): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menjalankan aplikasi GUI.

Line 1247:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1248:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 1249:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 1250:
Kode:     main()
Penjelasan: Memanggil `main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_boolean_operations.py

~~~~text
File: tests/test_boolean_operations.py

Line 1:
Kode: """Unit test enam operator Boolean, tabel kebenaran, dan validasi masukan."""
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: import os
Penjelasan: Mengimpor modul: os.

Line 4:
Kode: import sys
Penjelasan: Mengimpor modul: sys.

Line 5:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 6:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 7:
Kode: sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Penjelasan: Memanggil `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` (hasilnya tidak disimpan; yang penting efeknya).

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: from boolean_operations import (boolean_and, boolean_nand, boolean_nor, boolean_not, boolean_or,
Penjelasan: Mengimpor boolean_and, boolean_nand, boolean_nor, boolean_not, boolean_or, boolean_xor, evaluate_operator, format_truth_table, operator_arity, reference_result, truth_table dari modul `boolean_operations`.

Line 10:
Kode:                                 boolean_xor, evaluate_operator, format_truth_table,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 9 (`from boolean_operations import (boolean_and, boolean_nand...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 11:
Kode:                                 operator_arity, reference_result, truth_table)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 9 (`from boolean_operations import (boolean_and, boolean_nand...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: # Tabel kebenaran yang ditulis manual (urutan: 00, 01, 10, 11).
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 14:
Kode: EXPECTED = {
Penjelasan: Menetapkan konstanta/variabel modul `EXPECTED` dengan nilai `{ "AND": [False, False, False, True], "OR": [False, True, True, True], "XOR": [False, True, True, False], "...`.

Line 15:
Kode:     "AND": [False, False, False, True],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 16:
Kode:     "OR": [False, True, True, True],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 17:
Kode:     "XOR": [False, True, True, False],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 18:
Kode:     "NAND": [True, True, True, False],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 19:
Kode:     "NOR": [True, False, False, False],
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 20:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 14 (`EXPECTED = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 21:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode: class TestBooleanOperations(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestBooleanOperations` turunan unittest.TestCase. Tujuan: Menguji seluruh kombinasi masukan setiap operator.

Line 24:
Kode:     """Menguji seluruh kombinasi masukan setiap operator."""
Penjelasan: Bagian docstring `TestBooleanOperations`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 25:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 26:
Kode:     FUNCS = {"AND": boolean_and, "OR": boolean_or, "XOR": boolean_xor,
Penjelasan: Menetapkan variabel `FUNCS` dengan nilai `{"AND": boolean_and, "OR": boolean_or, "XOR": boolean_xor, "NAND": boolean_nand, "NOR": boolean_nor}`.

Line 27:
Kode:              "NAND": boolean_nand, "NOR": boolean_nor}
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 26 (`FUNCS = {"AND": boolean_and, "OR": boolean_or, "XOR": boo...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     def test_binary_operators_match_manual_tables(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_binary_operators_match_manual_tables` dengan parameter: self dan tipe kembalian `None`.

Line 30:
Kode:         pairs = [(False, False), (False, True), (True, False), (True, True)]
Penjelasan: Menetapkan variabel `pairs` dengan nilai `[(False, False), (False, True), (True, False), (True, True)]`.

Line 31:
Kode:         for name, func in self.FUNCS.items():
Penjelasan: Perulangan for: variabel `(name, func)` mengambil tiap elemen dari `self.FUNCS.items()`, dan blok di bawahnya diulang untuk tiap elemen.

Line 32:
Kode:             for pair, expected in zip(pairs, EXPECTED[name]):
Penjelasan: Perulangan for: variabel `(pair, expected)` mengambil tiap elemen dari `zip(pairs, EXPECTED[name])`, dan blok di bawahnya diulang untuk tiap elemen.

Line 33:
Kode:                 with self.subTest(op=name, inputs=pair):
Penjelasan: Blok with: membuka konteks `self.subTest(op=name, inputs=pair)` dan menutupnya otomatis setelah blok selesai.

Line 34:
Kode:                     self.assertIs(func(*pair), expected)
Penjelasan: Memanggil `self.assertIs(func(*pair), expected)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_binary_operators_match_manual_tables`, baris 29-34): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode:     def test_not(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_not` dengan parameter: self dan tipe kembalian `None`.

Line 37:
Kode:         self.assertIs(boolean_not(True), False)
Penjelasan: Memanggil `self.assertIs(boolean_not(True), False)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator NOT dari boolean_operations.py.

Line 38:
Kode:         self.assertIs(boolean_not(False), True)
Penjelasan: Memanggil `self.assertIs(boolean_not(False), True)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator NOT dari boolean_operations.py.

Hubungan antarbaris (fungsi `test_not`, baris 36-38): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 39:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 40:
Kode:     def test_results_are_real_bool(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_results_are_real_bool` dengan parameter: self dan tipe kembalian `None`.

Line 41:
Kode:         self.assertIs(boolean_and(True, True), True)
Penjelasan: Memanggil `self.assertIs(boolean_and(True, True), True)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator AND dari boolean_operations.py.

Line 42:
Kode:         self.assertIsInstance(boolean_or(False, False), bool)
Penjelasan: Memanggil `self.assertIsInstance(boolean_or(False, False), bool)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator OR dari boolean_operations.py.

Hubungan antarbaris (fungsi `test_results_are_real_bool`, baris 40-42): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode:     def test_evaluate_operator_by_name(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_evaluate_operator_by_name` dengan parameter: self dan tipe kembalian `None`.

Line 45:
Kode:         self.assertIs(evaluate_operator("xor", True, False), True)
Penjelasan: Memanggil `self.assertIs(evaluate_operator("xor", True, False), True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 46:
Kode:         self.assertIs(evaluate_operator("NOT", True), False)
Penjelasan: Memanggil `self.assertIs(evaluate_operator("NOT", True), False)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_evaluate_operator_by_name`, baris 44-46): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 47:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 48:
Kode:     def test_reference_matches_functions(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_reference_matches_functions` dengan parameter: self dan tipe kembalian `None`.

Line 49:
Kode:         for name in list(EXPECTED) + ["NOT"]:
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `list(EXPECTED) + ["NOT"]`, dan blok di bawahnya diulang untuk tiap elemen.

Line 50:
Kode:             for inputs, output in truth_table(name):
Penjelasan: Perulangan for: variabel `(inputs, output)` mengambil tiap elemen dari `truth_table(name)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 51:
Kode:                 self.assertEqual(output, reference_result(name, inputs))
Penjelasan: Memanggil `self.assertEqual(output, reference_result(name, inputs))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_reference_matches_functions`, baris 48-51): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 52:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 53:
Kode:     def test_invalid_operator_and_arity(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_invalid_operator_and_arity` dengan parameter: self dan tipe kembalian `None`.

Line 54:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 55:
Kode:             operator_arity("IMPLIES")
Penjelasan: Memanggil `operator_arity("IMPLIES")` (hasilnya tidak disimpan; yang penting efeknya).

Line 56:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 57:
Kode:             evaluate_operator("AND", True)
Penjelasan: Memanggil `evaluate_operator("AND", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 58:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 59:
Kode:             evaluate_operator("NOT", True, False)
Penjelasan: Memanggil `evaluate_operator("NOT", True, False)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_invalid_operator_and_arity`, baris 53-59): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 60:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 61:
Kode:     def test_truth_table_format(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_truth_table_format` dengan parameter: self dan tipe kembalian `None`.

Line 62:
Kode:         text = format_truth_table("NAND")
Penjelasan: Menetapkan variabel `text` dengan nilai `format_truth_table("NAND")`.

Line 63:
Kode:         self.assertIn("A B | NAND", text)
Penjelasan: Memanggil `self.assertIn("A B | NAND", text)` (hasilnya tidak disimpan; yang penting efeknya).

Line 64:
Kode:         self.assertEqual(len(truth_table("NOT")), 2)
Penjelasan: Memanggil `self.assertEqual(len(truth_table("NOT")), 2)` (hasilnya tidak disimpan; yang penting efeknya).

Line 65:
Kode:         self.assertEqual(len(truth_table("NOR")), 4)
Penjelasan: Memanggil `self.assertEqual(len(truth_table("NOR")), 4)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_truth_table_format`, baris 61-65): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 66:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 67:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 68:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 69:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_security.py

~~~~text
File: tests/test_security.py

Line 1:
Kode: """Unit test logika alarm (8 kombinasi) dan diagnostik sensor."""
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: import os
Penjelasan: Mengimpor modul: os.

Line 4:
Kode: import sys
Penjelasan: Mengimpor modul: sys.

Line 5:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 6:
Kode: from itertools import product
Penjelasan: Mengimpor product dari modul `itertools`.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Penjelasan: Memanggil `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` (hasilnya tidak disimpan; yang penting efeknya).

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from security import evaluate_security
Penjelasan: Mengimpor evaluate_security dari modul `security`.

Line 11:
Kode: from sensors import (SensorState, diagnostics_incomplete, door_mismatch, no_activity, parse_bool)
Penjelasan: Mengimpor SensorState, diagnostics_incomplete, door_mismatch, no_activity, parse_bool dari modul `sensors`.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 14:
Kode: class TestSecurity(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestSecurity` turunan unittest.TestCase. Tujuan: Menguji rumus alarm_active = security_mode AND (door_open OR motion_detected).

Line 15:
Kode:     """Menguji rumus alarm_active = security_mode AND (door_open OR motion_detected)."""
Penjelasan: Bagian docstring `TestSecurity`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode:     def test_all_eight_combinations(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_all_eight_combinations` dengan parameter: self dan tipe kembalian `None`.

Line 18:
Kode:         for mode, door, motion in product([False, True], repeat=3):
Penjelasan: Perulangan for: variabel `(mode, door, motion)` mengambil tiap elemen dari `product([False, True], repeat=3)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 19:
Kode:             expected = mode and (door or motion)
Penjelasan: Menetapkan variabel `expected` dengan nilai `mode and (door or motion)`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 20:
Kode:             with self.subTest(mode=mode, door=door, motion=motion):
Penjelasan: Blok with: membuka konteks `self.subTest(mode=mode, door=door, motion=motion)` dan menutupnya otomatis setelah blok selesai.

Line 21:
Kode:                 self.assertIs(evaluate_security(mode, door, motion).alarm_active, expected)
Penjelasan: Memanggil `self.assertIs(evaluate_security(mode, door, motion).alarm_active, expected)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_all_eight_combinations`, baris 17-21): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode:     def test_mode_off_never_alarms(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_mode_off_never_alarms` dengan parameter: self dan tipe kembalian `None`.

Line 24:
Kode:         result = evaluate_security(False, True, True)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_security(False, True, True)`.

Line 25:
Kode:         self.assertFalse(result.alarm_active)
Penjelasan: Memanggil `self.assertFalse(result.alarm_active)` (hasilnya tidak disimpan; yang penting efeknya).

Line 26:
Kode:         self.assertIn("mode keamanan OFF", result.reason)
Penjelasan: Memanggil `self.assertIn("mode keamanan OFF", result.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_mode_off_never_alarms`, baris 23-26): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 27:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 28:
Kode:     def test_reasons(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_reasons` dengan parameter: self dan tipe kembalian `None`.

Line 29:
Kode:         self.assertIn("pintu terbuka", evaluate_security(True, True, False).reason)
Penjelasan: Memanggil `self.assertIn("pintu terbuka", evaluate_security(True, True, False).reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 30:
Kode:         self.assertIn("gerakan terdeteksi", evaluate_security(True, False, True).reason)
Penjelasan: Memanggil `self.assertIn("gerakan terdeteksi", evaluate_security(True, False, True).reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 31:
Kode:         self.assertIn("tidak ada gerakan", evaluate_security(True, False, False).reason)
Penjelasan: Memanggil `self.assertIn("tidak ada gerakan", evaluate_security(True, False, False).reason)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_reasons`, baris 28-31): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 32:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 33:
Kode:     def test_xor_door_mismatch_and_nor(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_xor_door_mismatch_and_nor` dengan parameter: self dan tipe kembalian `None`.

Line 34:
Kode:         self.assertTrue(door_mismatch(SensorState(door_open=True, door_open_redundant=False)))
Penjelasan: Memanggil `self.assertTrue(door_mismatch(SensorState(door_open=True, door_open_redundant=False)))` (hasilnya tidak disimpan; yang penting efeknya).

Line 35:
Kode:         self.assertFalse(door_mismatch(SensorState(door_open=True, door_open_redundant=True)))
Penjelasan: Memanggil `self.assertFalse(door_mismatch(SensorState(door_open=True, door_open_redundant=True)))` (hasilnya tidak disimpan; yang penting efeknya).

Line 36:
Kode:         self.assertTrue(no_activity(SensorState()))
Penjelasan: Memanggil `self.assertTrue(no_activity(SensorState()))` (hasilnya tidak disimpan; yang penting efeknya).

Line 37:
Kode:         self.assertFalse(no_activity(SensorState(motion_detected=True)))
Penjelasan: Memanggil `self.assertFalse(no_activity(SensorState(motion_detected=True)))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_xor_door_mismatch_and_nor`, baris 33-37): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode:     def test_nand_diagnostics(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_nand_diagnostics` dengan parameter: self dan tipe kembalian `None`.

Line 40:
Kode:         self.assertFalse(diagnostics_incomplete(SensorState()))
Penjelasan: Memanggil `self.assertFalse(diagnostics_incomplete(SensorState()))` (hasilnya tidak disimpan; yang penting efeknya).

Line 41:
Kode:         self.assertTrue(diagnostics_incomplete(SensorState(motion_sensor_online=False)))
Penjelasan: Memanggil `self.assertTrue(diagnostics_incomplete(SensorState(motion_sensor_online=False)))` (hasilnya tidak disimpan; yang penting efeknya).

Line 42:
Kode:         self.assertTrue(diagnostics_incomplete(SensorState(door_open=True)))
Penjelasan: Memanggil `self.assertTrue(diagnostics_incomplete(SensorState(door_open=True)))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_nand_diagnostics`, baris 39-42): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode:     def test_parse_bool_validation(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_parse_bool_validation` dengan parameter: self dan tipe kembalian `None`.

Line 45:
Kode:         self.assertIs(parse_bool(" YES "), True)
Penjelasan: Memanggil `self.assertIs(parse_bool(" YES "), True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 46:
Kode:         self.assertIs(parse_bool("closed"), False)
Penjelasan: Memanggil `self.assertIs(parse_bool("closed"), False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 47:
Kode:         self.assertIsNone(parse_bool("mungkin"))
Penjelasan: Memanggil `self.assertIsNone(parse_bool("mungkin"))` (hasilnya tidak disimpan; yang penting efeknya).

Line 48:
Kode:         self.assertIsNone(parse_bool(""))
Penjelasan: Memanggil `self.assertIsNone(parse_bool(""))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_parse_bool_validation`, baris 44-48): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 49:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 50:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 51:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 52:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_lighting.py

~~~~text
File: tests/test_lighting.py

Line 1:
Kode: """Unit test tiga mode pencahayaan dan prioritas manual override."""
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: import os
Penjelasan: Mengimpor modul: os.

Line 4:
Kode: import sys
Penjelasan: Mengimpor modul: sys.

Line 5:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 6:
Kode: from itertools import product
Penjelasan: Mengimpor product dari modul `itertools`.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Penjelasan: Memanggil `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` (hasilnya tidak disimpan; yang penting efeknya).

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from lighting import LightingMode, evaluate_lighting, parse_lighting_mode
Penjelasan: Mengimpor LightingMode, evaluate_lighting, parse_lighting_mode dari modul `lighting`.

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: class TestLighting(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestLighting` turunan unittest.TestCase. Tujuan: Menguji AUTO (occupied AND dark), ON, dan OFF.

Line 14:
Kode:     """Menguji AUTO (occupied AND dark), ON, dan OFF."""
Penjelasan: Bagian docstring `TestLighting`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 15:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 16:
Kode:     def test_auto_follows_boolean(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_auto_follows_boolean` dengan parameter: self dan tipe kembalian `None`.

Line 17:
Kode:         for occupied, dark in product([False, True], repeat=2):
Penjelasan: Perulangan for: variabel `(occupied, dark)` mengambil tiap elemen dari `product([False, True], repeat=2)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 18:
Kode:             result = evaluate_lighting(LightingMode.AUTO, occupied, dark)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_lighting(LightingMode.AUTO, occupied, dark)`.

Line 19:
Kode:             self.assertIs(result.lamp_on, occupied and dark)
Penjelasan: Memanggil `self.assertIs(result.lamp_on, occupied and dark)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `test_auto_follows_boolean`, baris 16-19): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 20:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 21:
Kode:     def test_on_always_on(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_on_always_on` dengan parameter: self dan tipe kembalian `None`.

Line 22:
Kode:         for occupied, dark in product([False, True], repeat=2):
Penjelasan: Perulangan for: variabel `(occupied, dark)` mengambil tiap elemen dari `product([False, True], repeat=2)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 23:
Kode:             self.assertTrue(evaluate_lighting(LightingMode.ON, occupied, dark).lamp_on)
Penjelasan: Memanggil `self.assertTrue(evaluate_lighting(LightingMode.ON, occupied, dark).lamp_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_on_always_on`, baris 21-23): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode:     def test_off_always_off(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_off_always_off` dengan parameter: self dan tipe kembalian `None`.

Line 26:
Kode:         for occupied, dark in product([False, True], repeat=2):
Penjelasan: Perulangan for: variabel `(occupied, dark)` mengambil tiap elemen dari `product([False, True], repeat=2)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 27:
Kode:             self.assertFalse(evaluate_lighting(LightingMode.OFF, occupied, dark).lamp_on)
Penjelasan: Memanggil `self.assertFalse(evaluate_lighting(LightingMode.OFF, occupied, dark).lamp_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_off_always_off`, baris 25-27): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     def test_override_has_priority_over_auto_decision(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_override_has_priority_over_auto_decision` dengan parameter: self dan tipe kembalian `None`.

Line 30:
Kode:         result = evaluate_lighting(LightingMode.OFF, True, True)
Penjelasan: Menetapkan variabel `result` dengan nilai `evaluate_lighting(LightingMode.OFF, True, True)`.

Line 31:
Kode:         self.assertTrue(result.auto_decision)
Penjelasan: Memanggil `self.assertTrue(result.auto_decision)` (hasilnya tidak disimpan; yang penting efeknya).

Line 32:
Kode:         self.assertFalse(result.lamp_on)
Penjelasan: Memanggil `self.assertFalse(result.lamp_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_override_has_priority_over_auto_decision`, baris 29-32): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 33:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 34:
Kode:     def test_reason_texts(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_reason_texts` dengan parameter: self dan tipe kembalian `None`.

Line 35:
Kode:         self.assertIn("tidak ditempati", evaluate_lighting(LightingMode.AUTO, False, True).reason)
Penjelasan: Memanggil `self.assertIn("tidak ditempati", evaluate_lighting(LightingMode.AUTO, False, True).reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 36:
Kode:         self.assertIn("tidak gelap", evaluate_lighting(LightingMode.AUTO, True, False).reason)
Penjelasan: Memanggil `self.assertIn("tidak gelap", evaluate_lighting(LightingMode.AUTO, True, False).reason)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_reason_texts`, baris 34-36): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 37:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 38:
Kode:     def test_parse_mode(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_parse_mode` dengan parameter: self dan tipe kembalian `None`.

Line 39:
Kode:         self.assertIs(parse_lighting_mode("auto"), LightingMode.AUTO)
Penjelasan: Memanggil `self.assertIs(parse_lighting_mode("auto"), LightingMode.AUTO)` (hasilnya tidak disimpan; yang penting efeknya).

Line 40:
Kode:         self.assertIs(parse_lighting_mode("2"), LightingMode.ON)
Penjelasan: Memanggil `self.assertIs(parse_lighting_mode("2"), LightingMode.ON)` (hasilnya tidak disimpan; yang penting efeknya).

Line 41:
Kode:         self.assertIs(parse_lighting_mode("OFF"), LightingMode.OFF)
Penjelasan: Memanggil `self.assertIs(parse_lighting_mode("OFF"), LightingMode.OFF)` (hasilnya tidak disimpan; yang penting efeknya).

Line 42:
Kode:         self.assertIsNone(parse_lighting_mode("dim"))
Penjelasan: Memanggil `self.assertIsNone(parse_lighting_mode("dim"))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_parse_mode`, baris 38-42): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 45:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 46:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_appliances.py

~~~~text
File: tests/test_appliances.py

Line 1:
Kode: """Unit test klasifikasi perangkat, pencarian, waktu simulasi, dan validasi konfigurasi."""
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: import os
Penjelasan: Mengimpor modul: os.

Line 4:
Kode: import sys
Penjelasan: Mengimpor modul: sys.

Line 5:
Kode: import tempfile
Penjelasan: Mengimpor modul: tempfile.

Line 6:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 7:
Kode: from pathlib import Path
Penjelasan: Mengimpor Path dari modul `pathlib`.

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Penjelasan: Memanggil `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` (hasilnya tidak disimpan; yang penting efeknya).

Line 10:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 11:
Kode: from appliances import ApplianceManager
Penjelasan: Mengimpor ApplianceManager dari modul `appliances`.

Line 12:
Kode: from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL, CATEGORY_NON_ESSENTIAL, AppConfig,
Penjelasan: Mengimpor CATEGORY_CONDITIONAL, CATEGORY_ESSENTIAL, CATEGORY_NON_ESSENTIAL, AppConfig, DeviceSpec, UsageLimits, default_config, load_config, save_config, validate_config, validate_device_spec dari modul `config`.

Line 13:
Kode:                     DeviceSpec, UsageLimits, default_config, load_config, save_config,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 12 (`from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENT...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 14:
Kode:                     validate_config, validate_device_spec)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 12 (`from config import (CATEGORY_CONDITIONAL, CATEGORY_ESSENT...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 15:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode: class TestAppliances(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestAppliances` turunan unittest.TestCase. Tujuan: Menguji ApplianceManager dan config.

Line 18:
Kode:     """Menguji ApplianceManager dan config."""
Penjelasan: Bagian docstring `TestAppliances`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 19:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 20:
Kode:     def setUp(self) -> None:
Penjelasan: Mendefinisikan fungsi `setUp` dengan parameter: self dan tipe kembalian `None`.

Line 21:
Kode:         self.manager = ApplianceManager(default_config().devices)
Penjelasan: Menetapkan variabel `self.manager` dengan nilai `ApplianceManager(default_config().devices)`.

Hubungan antarbaris (fungsi `setUp`, baris 20-21): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode:     def test_default_classification(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_default_classification` dengan parameter: self dan tipe kembalian `None`.

Line 24:
Kode:         cats = {d.spec.name: d.spec.category for d in self.manager.devices}
Penjelasan: Menetapkan variabel `cats` dengan nilai `{d.spec.name: d.spec.category for d in self.manager.devices}`.

Line 25:
Kode:         self.assertEqual(cats["Refrigerator"], CATEGORY_ESSENTIAL)
Penjelasan: Memanggil `self.assertEqual(cats["Refrigerator"], CATEGORY_ESSENTIAL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 26:
Kode:         self.assertEqual(cats["Main Lighting"], CATEGORY_CONDITIONAL)
Penjelasan: Memanggil `self.assertEqual(cats["Main Lighting"], CATEGORY_CONDITIONAL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 27:
Kode:         self.assertEqual(cats["Fan"], CATEGORY_CONDITIONAL)
Penjelasan: Memanggil `self.assertEqual(cats["Fan"], CATEGORY_CONDITIONAL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 28:
Kode:         self.assertEqual(cats["Television"], CATEGORY_NON_ESSENTIAL)
Penjelasan: Memanggil `self.assertEqual(cats["Television"], CATEGORY_NON_ESSENTIAL)` (hasilnya tidak disimpan; yang penting efeknya).

Line 29:
Kode:         self.assertEqual(cats["Decorative Lighting"], CATEGORY_NON_ESSENTIAL)
Penjelasan: Memanggil `self.assertEqual(cats["Decorative Lighting"], CATEGORY_NON_ESSENTIAL)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_default_classification`, baris 23-29): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 30:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 31:
Kode:     def test_default_power_values(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_default_power_values` dengan parameter: self dan tipe kembalian `None`.

Line 32:
Kode:         power = {d.spec.name: d.spec.power_w for d in self.manager.devices}
Penjelasan: Menetapkan variabel `power` dengan nilai `{d.spec.name: d.spec.power_w for d in self.manager.devices}`.

Line 33:
Kode:         self.assertEqual(power, {"Refrigerator": 150.0, "Main Lighting": 12.0, "Fan": 45.0,
Penjelasan: Memanggil `self.assertEqual(power, {"Refrigerator": 150.0, "Main Lighting": 12.0, "Fan": 45.0, "Television": 80.0, "De...` (hasilnya tidak disimpan; yang penting efeknya).

Line 34:
Kode:                                  "Television": 80.0, "Decorative Lighting": 20.0})
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 33 (`self.assertEqual(power, {"Refrigerator": 150.0, "Main Lig...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `test_default_power_values`, baris 31-34): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode:     def test_find_by_name_and_number(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_find_by_name_and_number` dengan parameter: self dan tipe kembalian `None`.

Line 37:
Kode:         self.assertEqual(self.manager.find("television").spec.name, "Television")
Penjelasan: Memanggil `self.assertEqual(self.manager.find("television").spec.name, "Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 38:
Kode:         self.assertEqual(self.manager.find("1").spec.name, "Refrigerator")
Penjelasan: Memanggil `self.assertEqual(self.manager.find("1").spec.name, "Refrigerator")` (hasilnya tidak disimpan; yang penting efeknya).

Line 39:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 40:
Kode:             self.manager.find("99")
Penjelasan: Memanggil `self.manager.find("99")` (hasilnya tidak disimpan; yang penting efeknya).

Line 41:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 42:
Kode:             self.manager.find("Oven")
Penjelasan: Memanggil `self.manager.find("Oven")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_find_by_name_and_number`, baris 36-42): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 43:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 44:
Kode:     def test_turn_on_off_and_counters(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_turn_on_off_and_counters` dengan parameter: self dan tipe kembalian `None`.

Line 45:
Kode:         self.assertTrue(self.manager.turn_on("Fan"))
Penjelasan: Memanggil `self.assertTrue(self.manager.turn_on("Fan"))` (hasilnya tidak disimpan; yang penting efeknya).

Line 46:
Kode:         self.assertFalse(self.manager.turn_on("Fan"))
Penjelasan: Memanggil `self.assertFalse(self.manager.turn_on("Fan"))` (hasilnya tidak disimpan; yang penting efeknya).

Line 47:
Kode:         self.assertEqual(self.manager.find("Fan").activations_today, 1)
Penjelasan: Memanggil `self.assertEqual(self.manager.find("Fan").activations_today, 1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 48:
Kode:         self.manager.advance_minutes(30)
Penjelasan: Memanggil `self.manager.advance_minutes(30)` (hasilnya tidak disimpan; yang penting efeknya).

Line 49:
Kode:         fan = self.manager.find("Fan")
Penjelasan: Menetapkan variabel `fan` dengan nilai `self.manager.find("Fan")`.

Line 50:
Kode:         self.assertEqual((fan.minutes_today, fan.idle_minutes), (30, 30))
Penjelasan: Memanggil `self.assertEqual((fan.minutes_today, fan.idle_minutes), (30, 30))` (hasilnya tidak disimpan; yang penting efeknya).

Line 51:
Kode:         self.manager.touch("Fan")
Penjelasan: Memanggil `self.manager.touch("Fan")` (hasilnya tidak disimpan; yang penting efeknya).

Line 52:
Kode:         self.assertEqual(fan.idle_minutes, 0)
Penjelasan: Memanggil `self.assertEqual(fan.idle_minutes, 0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 53:
Kode:         self.assertTrue(self.manager.turn_off("Fan"))
Penjelasan: Memanggil `self.assertTrue(self.manager.turn_off("Fan"))` (hasilnya tidak disimpan; yang penting efeknya).

Line 54:
Kode:         self.assertFalse(self.manager.turn_off("Fan"))
Penjelasan: Memanggil `self.assertFalse(self.manager.turn_off("Fan"))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_turn_on_off_and_counters`, baris 44-54): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 55:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 56:
Kode:     def test_off_device_does_not_accumulate_time(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_off_device_does_not_accumulate_time` dengan parameter: self dan tipe kembalian `None`.

Line 57:
Kode:         self.manager.advance_minutes(100)
Penjelasan: Memanggil `self.manager.advance_minutes(100)` (hasilnya tidak disimpan; yang penting efeknya).

Line 58:
Kode:         self.assertEqual(self.manager.find("Television").minutes_today, 0)
Penjelasan: Memanggil `self.assertEqual(self.manager.find("Television").minutes_today, 0)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_off_device_does_not_accumulate_time`, baris 56-58): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 59:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 60:
Kode:     def test_invalid_minutes(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_invalid_minutes` dengan parameter: self dan tipe kembalian `None`.

Line 61:
Kode:         for bad in (-1, 1.5, True):
Penjelasan: Perulangan for: variabel `bad` mengambil tiap elemen dari `(-1, 1.5, True)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 62:
Kode:             with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 63:
Kode:                 self.manager.advance_minutes(bad)
Penjelasan: Memanggil `self.manager.advance_minutes(bad)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_invalid_minutes`, baris 60-63): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 64:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 65:
Kode:     def test_duplicate_names_rejected(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_duplicate_names_rejected` dengan parameter: self dan tipe kembalian `None`.

Line 66:
Kode:         spec = DeviceSpec("X", CATEGORY_ESSENTIAL, 1.0)
Penjelasan: Menetapkan variabel `spec` dengan nilai `DeviceSpec("X", CATEGORY_ESSENTIAL, 1.0)`.

Line 67:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 68:
Kode:             ApplianceManager([spec, spec])
Penjelasan: Memanggil `ApplianceManager([spec, spec])` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_duplicate_names_rejected`, baris 65-68): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 69:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 70:
Kode:     def test_reset_day(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_reset_day` dengan parameter: self dan tipe kembalian `None`.

Line 71:
Kode:         self.manager.turn_on("Fan")
Penjelasan: Memanggil `self.manager.turn_on("Fan")` (hasilnya tidak disimpan; yang penting efeknya).

Line 72:
Kode:         self.manager.advance_minutes(10)
Penjelasan: Memanggil `self.manager.advance_minutes(10)` (hasilnya tidak disimpan; yang penting efeknya).

Line 73:
Kode:         self.manager.reset_day()
Penjelasan: Memanggil `self.manager.reset_day()` (hasilnya tidak disimpan; yang penting efeknya).

Line 74:
Kode:         fan = self.manager.find("Fan")
Penjelasan: Menetapkan variabel `fan` dengan nilai `self.manager.find("Fan")`.

Line 75:
Kode:         self.assertEqual((fan.minutes_today, fan.activations_today, fan.idle_minutes), (0, 0, 0))
Penjelasan: Memanggil `self.assertEqual((fan.minutes_today, fan.activations_today, fan.idle_minutes), (0, 0, 0))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_reset_day`, baris 70-75): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 76:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 77:
Kode:     def test_config_validation(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_config_validation` dengan parameter: self dan tipe kembalian `None`.

Line 78:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 79:
Kode:             validate_device_spec(DeviceSpec("A", "Unknown", 1.0))
Penjelasan: Memanggil `validate_device_spec(DeviceSpec("A", "Unknown", 1.0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 80:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 81:
Kode:             validate_device_spec(DeviceSpec("A", CATEGORY_ESSENTIAL, -5.0))
Penjelasan: Memanggil `validate_device_spec(DeviceSpec("A", CATEGORY_ESSENTIAL, -5.0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 82:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 83:
Kode:             validate_device_spec(DeviceSpec("A", CATEGORY_NON_ESSENTIAL, 5.0, limits=UsageLimits(0, None, None)))
Penjelasan: Memanggil `validate_device_spec(DeviceSpec("A", CATEGORY_NON_ESSENTIAL, 5.0, limits=UsageLimits(0, None, None)))` (hasilnya tidak disimpan; yang penting efeknya).

Line 84:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 85:
Kode:             validate_config(AppConfig([DeviceSpec("A", CATEGORY_ESSENTIAL, 1.0),
Penjelasan: Memanggil `validate_config(AppConfig([DeviceSpec("A", CATEGORY_ESSENTIAL, 1.0), DeviceSpec("a", CATEGORY_ESSENTIAL, 1....` (hasilnya tidak disimpan; yang penting efeknya).

Line 86:
Kode:                                        DeviceSpec("a", CATEGORY_ESSENTIAL, 1.0)]))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 85 (`validate_config(AppConfig([DeviceSpec("A", CATEGORY_ESSEN...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `test_config_validation`, baris 77-86): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 87:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 88:
Kode:     def test_config_roundtrip_and_bad_json(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_config_roundtrip_and_bad_json` dengan parameter: self dan tipe kembalian `None`.

Line 89:
Kode:         with tempfile.TemporaryDirectory() as folder:
Penjelasan: Blok with: membuka konteks `tempfile.TemporaryDirectory() as folder` dan menutupnya otomatis setelah blok selesai.

Line 90:
Kode:             path = Path(folder) / "config.json"
Penjelasan: Menetapkan variabel `path` dengan nilai `Path(folder) / "config.json"`.

Line 91:
Kode:             self.assertEqual(len(load_config(path).devices), 5)   # file tidak ada -> default
Penjelasan: Memanggil `self.assertEqual(len(load_config(path).devices), 5)` (hasilnya tidak disimpan; yang penting efeknya).

Line 92:
Kode:             save_config(default_config(), path)
Penjelasan: Memanggil `save_config(default_config(), path)` (hasilnya tidak disimpan; yang penting efeknya).

Line 93:
Kode:             self.assertEqual(load_config(path).devices, default_config().devices)
Penjelasan: Memanggil `self.assertEqual(load_config(path).devices, default_config().devices)` (hasilnya tidak disimpan; yang penting efeknya).

Line 94:
Kode:             path.write_text("{bukan json", encoding="utf-8")
Penjelasan: Memanggil `path.write_text("{bukan json", encoding="utf-8")` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 95:
Kode:             with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 96:
Kode:                 load_config(path)
Penjelasan: Memanggil `load_config(path)` (hasilnya tidak disimpan; yang penting efeknya).

Line 97:
Kode:             path.write_text("{}", encoding="utf-8")
Penjelasan: Memanggil `path.write_text("{}", encoding="utf-8")` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 98:
Kode:             with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 99:
Kode:                 load_config(path)
Penjelasan: Memanggil `load_config(path)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_config_roundtrip_and_bad_json`, baris 88-99): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 100:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 101:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 102:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 103:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_energy_manager.py

~~~~text
File: tests/test_energy_manager.py

Line 1:
Kode: """Unit test kebijakan energi, batas penggunaan, kalkulasi kWh, dan simulasi riset."""
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: import os
Penjelasan: Mengimpor modul: os.

Line 4:
Kode: import sys
Penjelasan: Mengimpor modul: sys.

Line 5:
Kode: import tempfile
Penjelasan: Mengimpor modul: tempfile.

Line 6:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 7:
Kode: from itertools import product
Penjelasan: Mengimpor product dari modul `itertools`.

Line 8:
Kode: from pathlib import Path
Penjelasan: Mengimpor Path dari modul `pathlib`.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Penjelasan: Memanggil `sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` (hasilnya tidak disimpan; yang penting efeknya).

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: import research
Penjelasan: Mengimpor modul: research.

Line 13:
Kode: from appliances import ApplianceManager
Penjelasan: Mengimpor ApplianceManager dari modul `appliances`.

Line 14:
Kode: from config import default_config
Penjelasan: Mengimpor default_config dari modul `config`.

Line 15:
Kode: from energy_manager import (Context, EnergyPolicy, compute_savings, device_energy_kwh, energy_kwh,
Penjelasan: Mengimpor Context, EnergyPolicy, compute_savings, device_energy_kwh, energy_kwh, enforce_policy, evaluate_device, nonessential_allowed, percent_change, request_turn_on, total_energy_kwh, usage_flags dari modul `energy_manager`.

Line 16:
Kode:                             enforce_policy, evaluate_device, nonessential_allowed, percent_change,
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 15 (`from energy_manager import (Context, EnergyPolicy, comput...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 17:
Kode:                             request_turn_on, total_energy_kwh, usage_flags)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 15 (`from energy_manager import (Context, EnergyPolicy, comput...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 18:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 19:
Kode: HOME_OK = Context(occupied=True, energy_saving_mode=False, lamp_on=True)
Penjelasan: Menetapkan konstanta/variabel modul `HOME_OK` dengan nilai `Context(occupied=True, energy_saving_mode=False, lamp_on=True)`.

Line 20:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 21:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 22:
Kode: def make() -> ApplianceManager:
Penjelasan: Mendefinisikan fungsi `make` dengan parameter: (tanpa parameter) dan tipe kembalian `ApplianceManager`. Tujuan: Manager baru dari konfigurasi default (deterministik).

Line 23:
Kode:     """Manager baru dari konfigurasi default (deterministik)."""
Penjelasan: Bagian docstring `make`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 24:
Kode:     return ApplianceManager(default_config().devices)
Penjelasan: Mengembalikan hasil ekspresi `ApplianceManager(default_config().devices)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `make`, baris 22-24): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Manager baru dari konfigurasi default (deterministik).

Line 25:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 26:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 27:
Kode: class TestStrategy1(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestStrategy1` turunan unittest.TestCase. Tujuan: Strategy 1: occupied AND NOT energy_saving_mode.

Line 28:
Kode:     """Strategy 1: occupied AND NOT energy_saving_mode."""
Penjelasan: Bagian docstring `TestStrategy1`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 29:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 30:
Kode:     def test_formula_all_combinations(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_formula_all_combinations` dengan parameter: self dan tipe kembalian `None`.

Line 31:
Kode:         policy = EnergyPolicy()
Penjelasan: Menetapkan variabel `policy` dengan nilai `EnergyPolicy()`.

Line 32:
Kode:         for occupied, saving in product([False, True], repeat=2):
Penjelasan: Perulangan for: variabel `(occupied, saving)` mengambil tiap elemen dari `product([False, True], repeat=2)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 33:
Kode:             ctx = Context(occupied, saving, True)
Penjelasan: Menetapkan variabel `ctx` dengan nilai `Context(occupied, saving, True)`.

Line 34:
Kode:             self.assertIs(nonessential_allowed(ctx, policy), occupied and not saving)
Penjelasan: Memanggil `self.assertIs(nonessential_allowed(ctx, policy), occupied and not saving)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `test_formula_all_combinations`, baris 30-34): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode:     def test_disabled_strategy_always_allows(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_disabled_strategy_always_allows` dengan parameter: self dan tipe kembalian `None`.

Line 37:
Kode:         self.assertTrue(nonessential_allowed(Context(False, True, False), EnergyPolicy(shutdown_enabled=False)))
Penjelasan: Memanggil `self.assertTrue(nonessential_allowed(Context(False, True, False), EnergyPolicy(shutdown_enabled=False)))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_disabled_strategy_always_allows`, baris 36-37): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode:     def test_nonessential_shutdown_when_unoccupied_or_saving(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_nonessential_shutdown_when_unoccupied_or_saving` dengan parameter: self dan tipe kembalian `None`.

Line 40:
Kode:         for ctx in (Context(False, False, True), Context(True, True, True)):
Penjelasan: Perulangan for: variabel `ctx` mengambil tiap elemen dari `(Context(False, False, True), Context(True, True, True))`, dan blok di bawahnya diulang untuk tiap elemen.

Line 41:
Kode:             manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 42:
Kode:             policy = EnergyPolicy()
Penjelasan: Menetapkan variabel `policy` dengan nilai `EnergyPolicy()`.

Line 43:
Kode:             for name in ("Television", "Decorative Lighting"):
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `("Television", "Decorative Lighting")`, dan blok di bawahnya diulang untuk tiap elemen.

Line 44:
Kode:                 manager.turn_on(name)
Penjelasan: Memanggil `manager.turn_on(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 45:
Kode:             turned_off = enforce_policy(manager, ctx, policy)
Penjelasan: Menetapkan variabel `turned_off` dengan nilai `enforce_policy(manager, ctx, policy)`.

Line 46:
Kode:             self.assertEqual(len(turned_off), 2)
Penjelasan: Memanggil `self.assertEqual(len(turned_off), 2)` (hasilnya tidak disimpan; yang penting efeknya).

Line 47:
Kode:             self.assertFalse(manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertFalse(manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_nonessential_shutdown_when_unoccupied_or_saving`, baris 39-47): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 48:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 49:
Kode:     def test_essential_never_shut_down(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_essential_never_shut_down` dengan parameter: self dan tipe kembalian `None`.

Line 50:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 51:
Kode:         manager.turn_on("Refrigerator")
Penjelasan: Memanggil `manager.turn_on("Refrigerator")` (hasilnya tidak disimpan; yang penting efeknya).

Line 52:
Kode:         enforce_policy(manager, Context(False, True, False), EnergyPolicy())
Penjelasan: Memanggil `enforce_policy(manager, Context(False, True, False), EnergyPolicy())` (hasilnya tidak disimpan; yang penting efeknya).

Line 53:
Kode:         self.assertTrue(manager.find("Refrigerator").is_on)
Penjelasan: Memanggil `self.assertTrue(manager.find("Refrigerator").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 54:
Kode:         decision = evaluate_device(manager.find("Refrigerator"), Context(False, True, False), EnergyPolicy(), False)
Penjelasan: Menetapkan variabel `decision` dengan nilai `evaluate_device(manager.find("Refrigerator"), Context(False, True, False), EnergyPolicy(), False)`.

Line 55:
Kode:         self.assertTrue(decision.allowed)
Penjelasan: Memanggil `self.assertTrue(decision.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_essential_never_shut_down`, baris 49-55): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 56:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 57:
Kode:     def test_essential_exempt_from_usage_limits(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_essential_exempt_from_usage_limits` dengan parameter: self dan tipe kembalian `None`.

Line 58:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 59:
Kode:         manager.turn_on("Refrigerator")
Penjelasan: Memanggil `manager.turn_on("Refrigerator")` (hasilnya tidak disimpan; yang penting efeknya).

Line 60:
Kode:         manager.advance_minutes(5000)
Penjelasan: Memanggil `manager.advance_minutes(5000)` (hasilnya tidak disimpan; yang penting efeknya).

Line 61:
Kode:         self.assertTrue(evaluate_device(manager.find("Refrigerator"), HOME_OK, EnergyPolicy(), False).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Refrigerator"), HOME_OK, EnergyPolicy(), False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_essential_exempt_from_usage_limits`, baris 57-61): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 62:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 63:
Kode:     def test_conditional_rules(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_conditional_rules` dengan parameter: self dan tipe kembalian `None`.

Line 64:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 65:
Kode:         fan = manager.find("Fan")
Penjelasan: Menetapkan variabel `fan` dengan nilai `manager.find("Fan")`.

Line 66:
Kode:         self.assertTrue(evaluate_device(fan, Context(True, False, False), EnergyPolicy(), True).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(fan, Context(True, False, False), EnergyPolicy(), True).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 67:
Kode:         self.assertFalse(evaluate_device(fan, Context(False, False, True), EnergyPolicy(), True).allowed)
Penjelasan: Memanggil `self.assertFalse(evaluate_device(fan, Context(False, False, True), EnergyPolicy(), True).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 68:
Kode:         lamp = manager.find("Main Lighting")
Penjelasan: Menetapkan variabel `lamp` dengan nilai `manager.find("Main Lighting")`.

Line 69:
Kode:         self.assertTrue(evaluate_device(lamp, Context(True, False, True), EnergyPolicy(), True).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(lamp, Context(True, False, True), EnergyPolicy(), True).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 70:
Kode:         self.assertFalse(evaluate_device(lamp, Context(True, False, False), EnergyPolicy(), True).allowed)
Penjelasan: Memanggil `self.assertFalse(evaluate_device(lamp, Context(True, False, False), EnergyPolicy(), True).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_conditional_rules`, baris 63-70): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 71:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 72:
Kode:     def test_request_turn_on_respects_policy(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_request_turn_on_respects_policy` dengan parameter: self dan tipe kembalian `None`.

Line 73:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 74:
Kode:         denied = request_turn_on(manager, "Television", Context(True, True, True), EnergyPolicy())
Penjelasan: Menetapkan variabel `denied` dengan nilai `request_turn_on(manager, "Television", Context(True, True, True), EnergyPolicy())`.

Line 75:
Kode:         self.assertFalse(denied.allowed)
Penjelasan: Memanggil `self.assertFalse(denied.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 76:
Kode:         self.assertFalse(manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertFalse(manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 77:
Kode:         allowed = request_turn_on(manager, "Television", HOME_OK, EnergyPolicy())
Penjelasan: Menetapkan variabel `allowed` dengan nilai `request_turn_on(manager, "Television", HOME_OK, EnergyPolicy())`.

Line 78:
Kode:         self.assertTrue(allowed.allowed)
Penjelasan: Memanggil `self.assertTrue(allowed.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 79:
Kode:         self.assertTrue(manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertTrue(manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_request_turn_on_respects_policy`, baris 72-79): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 80:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 81:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 82:
Kode: class TestStrategy2(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestStrategy2` turunan unittest.TestCase. Tujuan: Strategy 2: durasi, frekuensi, dan inactivity timeout (waktu simulasi, tanpa jam nyata).

Line 83:
Kode:     """Strategy 2: durasi, frekuensi, dan inactivity timeout (waktu simulasi, tanpa jam nyata)."""
Penjelasan: Bagian docstring `TestStrategy2`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 84:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 85:
Kode:     def test_duration_limit_shuts_down_tv(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_duration_limit_shuts_down_tv` dengan parameter: self dan tipe kembalian `None`.

Line 86:
Kode:         manager, policy = make(), EnergyPolicy()
Penjelasan: Menetapkan variabel `(manager, policy)` dengan nilai `make(), EnergyPolicy()`.

Line 87:
Kode:         request_turn_on(manager, "Television", HOME_OK, policy)
Penjelasan: Memanggil `request_turn_on(manager, "Television", HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 88:
Kode:         manager.advance_minutes(239)
Penjelasan: Memanggil `manager.advance_minutes(239)` (hasilnya tidak disimpan; yang penting efeknya).

Line 89:
Kode:         manager.touch("Television")
Penjelasan: Memanggil `manager.touch("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 90:
Kode:         self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 91:
Kode:         manager.advance_minutes(1)
Penjelasan: Memanggil `manager.advance_minutes(1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 92:
Kode:         manager.touch("Television")
Penjelasan: Memanggil `manager.touch("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 93:
Kode:         self.assertFalse(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)
Penjelasan: Memanggil `self.assertFalse(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 94:
Kode:         enforce_policy(manager, HOME_OK, policy)
Penjelasan: Memanggil `enforce_policy(manager, HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 95:
Kode:         self.assertFalse(manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertFalse(manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_duration_limit_shuts_down_tv`, baris 85-95): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 96:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 97:
Kode:     def test_duration_limit_blocks_reactivation(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_duration_limit_blocks_reactivation` dengan parameter: self dan tipe kembalian `None`.

Line 98:
Kode:         manager, policy = make(), EnergyPolicy()
Penjelasan: Menetapkan variabel `(manager, policy)` dengan nilai `make(), EnergyPolicy()`.

Line 99:
Kode:         request_turn_on(manager, "Television", HOME_OK, policy)
Penjelasan: Memanggil `request_turn_on(manager, "Television", HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 100:
Kode:         manager.advance_minutes(240)
Penjelasan: Memanggil `manager.advance_minutes(240)` (hasilnya tidak disimpan; yang penting efeknya).

Line 101:
Kode:         manager.turn_off("Television")
Penjelasan: Memanggil `manager.turn_off("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 102:
Kode:         decision = request_turn_on(manager, "Television", HOME_OK, policy)
Penjelasan: Menetapkan variabel `decision` dengan nilai `request_turn_on(manager, "Television", HOME_OK, policy)`.

Line 103:
Kode:         self.assertFalse(decision.allowed)
Penjelasan: Memanggil `self.assertFalse(decision.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 104:
Kode:         self.assertIn("durasi", decision.reason)
Penjelasan: Memanggil `self.assertIn("durasi", decision.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 105:
Kode:         manager.reset_day()
Penjelasan: Memanggil `manager.reset_day()` (hasilnya tidak disimpan; yang penting efeknya).

Line 106:
Kode:         self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)
Penjelasan: Memanggil `self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_duration_limit_blocks_reactivation`, baris 97-106): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 107:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 108:
Kode:     def test_frequency_limit_blocks_activation_not_running_device(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_frequency_limit_blocks_activation_not_running_device` dengan parameter: self dan tipe kembalian `None`.

Line 109:
Kode:         manager, policy = make(), EnergyPolicy()
Penjelasan: Menetapkan variabel `(manager, policy)` dengan nilai `make(), EnergyPolicy()`.

Line 110:
Kode:         for _ in range(6):
Penjelasan: Perulangan for: variabel `_` mengambil tiap elemen dari `range(6)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 111:
Kode:             self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)
Penjelasan: Memanggil `self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 112:
Kode:             manager.turn_off("Television")
Penjelasan: Memanggil `manager.turn_off("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 113:
Kode:         denied = request_turn_on(manager, "Television", HOME_OK, policy)
Penjelasan: Menetapkan variabel `denied` dengan nilai `request_turn_on(manager, "Television", HOME_OK, policy)`.

Line 114:
Kode:         self.assertFalse(denied.allowed)
Penjelasan: Memanggil `self.assertFalse(denied.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 115:
Kode:         self.assertIn("frekuensi", denied.reason)
Penjelasan: Memanggil `self.assertIn("frekuensi", denied.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Line 116:
Kode:         # perangkat yang sedang ON pada aktivasi terakhir yang sah tidak dimatikan karena frekuensi
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 117:
Kode:         manager.reset_day()
Penjelasan: Memanggil `manager.reset_day()` (hasilnya tidak disimpan; yang penting efeknya).

Line 118:
Kode:         for _ in range(5):
Penjelasan: Perulangan for: variabel `_` mengambil tiap elemen dari `range(5)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 119:
Kode:             request_turn_on(manager, "Television", HOME_OK, policy)
Penjelasan: Memanggil `request_turn_on(manager, "Television", HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 120:
Kode:             manager.turn_off("Television")
Penjelasan: Memanggil `manager.turn_off("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 121:
Kode:         self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)
Penjelasan: Memanggil `self.assertTrue(request_turn_on(manager, "Television", HOME_OK, policy).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 122:
Kode:         self.assertEqual(manager.find("Television").activations_today, 6)
Penjelasan: Memanggil `self.assertEqual(manager.find("Television").activations_today, 6)` (hasilnya tidak disimpan; yang penting efeknya).

Line 123:
Kode:         self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK, policy, False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_frequency_limit_blocks_activation_not_running_device`, baris 108-123): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 124:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 125:
Kode:     def test_inactivity_timeout(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_inactivity_timeout` dengan parameter: self dan tipe kembalian `None`.

Line 126:
Kode:         manager, policy = make(), EnergyPolicy()
Penjelasan: Menetapkan variabel `(manager, policy)` dengan nilai `make(), EnergyPolicy()`.

Line 127:
Kode:         request_turn_on(manager, "Decorative Lighting", HOME_OK, policy)
Penjelasan: Memanggil `request_turn_on(manager, "Decorative Lighting", HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 128:
Kode:         manager.advance_minutes(59)
Penjelasan: Memanggil `manager.advance_minutes(59)` (hasilnya tidak disimpan; yang penting efeknya).

Line 129:
Kode:         self.assertTrue(evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 130:
Kode:         manager.advance_minutes(1)
Penjelasan: Memanggil `manager.advance_minutes(1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 131:
Kode:         decision = evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False)
Penjelasan: Menetapkan variabel `decision` dengan nilai `evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False)`.

Line 132:
Kode:         self.assertFalse(decision.allowed)
Penjelasan: Memanggil `self.assertFalse(decision.allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Line 133:
Kode:         self.assertIn("inactivity", decision.reason)
Penjelasan: Memanggil `self.assertIn("inactivity", decision.reason)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_inactivity_timeout`, baris 125-133): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 134:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 135:
Kode:     def test_touch_resets_inactivity(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_touch_resets_inactivity` dengan parameter: self dan tipe kembalian `None`.

Line 136:
Kode:         manager, policy = make(), EnergyPolicy()
Penjelasan: Menetapkan variabel `(manager, policy)` dengan nilai `make(), EnergyPolicy()`.

Line 137:
Kode:         request_turn_on(manager, "Decorative Lighting", HOME_OK, policy)
Penjelasan: Memanggil `request_turn_on(manager, "Decorative Lighting", HOME_OK, policy)` (hasilnya tidak disimpan; yang penting efeknya).

Line 138:
Kode:         manager.advance_minutes(59)
Penjelasan: Memanggil `manager.advance_minutes(59)` (hasilnya tidak disimpan; yang penting efeknya).

Line 139:
Kode:         manager.touch("Decorative Lighting")
Penjelasan: Memanggil `manager.touch("Decorative Lighting")` (hasilnya tidak disimpan; yang penting efeknya).

Line 140:
Kode:         manager.advance_minutes(59)
Penjelasan: Memanggil `manager.advance_minutes(59)` (hasilnya tidak disimpan; yang penting efeknya).

Line 141:
Kode:         self.assertTrue(evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False).allowed)
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Decorative Lighting"), HOME_OK, policy, False).allowed)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_touch_resets_inactivity`, baris 135-141): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 142:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 143:
Kode:     def test_usage_flags_are_booleans(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_usage_flags_are_booleans` dengan parameter: self dan tipe kembalian `None`.

Line 144:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 145:
Kode:         flags = usage_flags(manager.find("Television"), activation=True)
Penjelasan: Menetapkan variabel `flags` dengan nilai `usage_flags(manager.find("Television"), activation=True)`.

Line 146:
Kode:         self.assertTrue(all(isinstance(f, bool) for f in flags))
Penjelasan: Memanggil `self.assertTrue(all(isinstance(f, bool) for f in flags))` (hasilnya tidak disimpan; yang penting efeknya).

Line 147:
Kode:         self.assertEqual(flags, (False, False, False))
Penjelasan: Memanggil `self.assertEqual(flags, (False, False, False))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_usage_flags_are_booleans`, baris 143-147): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 148:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 149:
Kode:     def test_limits_can_be_disabled(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_limits_can_be_disabled` dengan parameter: self dan tipe kembalian `None`.

Line 150:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 151:
Kode:         manager.turn_on("Television")
Penjelasan: Memanggil `manager.turn_on("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 152:
Kode:         manager.advance_minutes(1000)
Penjelasan: Memanggil `manager.advance_minutes(1000)` (hasilnya tidak disimpan; yang penting efeknya).

Line 153:
Kode:         self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK,
Penjelasan: Memanggil `self.assertTrue(evaluate_device(manager.find("Television"), HOME_OK, EnergyPolicy(limits_enabled=False), Fa...` (hasilnya tidak disimpan; yang penting efeknya).

Line 154:
Kode:                                         EnergyPolicy(limits_enabled=False), False).allowed)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 153 (`self.assertTrue(evaluate_device(manager.find("Television"...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `test_limits_can_be_disabled`, baris 149-154): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 155:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 156:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 157:
Kode: class TestEnergyCalculation(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestEnergyCalculation` turunan unittest.TestCase. Tujuan: Rumus kWh = W x jam / 1000.

Line 158:
Kode:     """Rumus kWh = W x jam / 1000."""
Penjelasan: Bagian docstring `TestEnergyCalculation`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 159:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 160:
Kode:     def test_formula(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_formula` dengan parameter: self dan tipe kembalian `None`.

Line 161:
Kode:         self.assertAlmostEqual(energy_kwh(150, 24), 3.6)
Penjelasan: Memanggil `self.assertAlmostEqual(energy_kwh(150, 24), 3.6)` (hasilnya tidak disimpan; yang penting efeknya).

Line 162:
Kode:         self.assertAlmostEqual(energy_kwh(80, 1.5), 0.12)
Penjelasan: Memanggil `self.assertAlmostEqual(energy_kwh(80, 1.5), 0.12)` (hasilnya tidak disimpan; yang penting efeknya).

Line 163:
Kode:         self.assertEqual(energy_kwh(100, 0), 0.0)
Penjelasan: Memanggil `self.assertEqual(energy_kwh(100, 0), 0.0)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_formula`, baris 160-163): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 164:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 165:
Kode:     def test_negative_rejected(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_negative_rejected` dengan parameter: self dan tipe kembalian `None`.

Line 166:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 167:
Kode:             energy_kwh(-1, 1)
Penjelasan: Memanggil `energy_kwh(-1, 1)` (hasilnya tidak disimpan; yang penting efeknya).

Line 168:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 169:
Kode:             energy_kwh(1, -1)
Penjelasan: Memanggil `energy_kwh(1, -1)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_negative_rejected`, baris 165-169): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 170:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 171:
Kode:     def test_off_device_zero_and_essential_counted(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_off_device_zero_and_essential_counted` dengan parameter: self dan tipe kembalian `None`.

Line 172:
Kode:         manager = make()
Penjelasan: Menetapkan variabel `manager` dengan nilai `make()`.

Line 173:
Kode:         manager.turn_on("Refrigerator")
Penjelasan: Memanggil `manager.turn_on("Refrigerator")` (hasilnya tidak disimpan; yang penting efeknya).

Line 174:
Kode:         manager.advance_minutes(60)
Penjelasan: Memanggil `manager.advance_minutes(60)` (hasilnya tidak disimpan; yang penting efeknya).

Line 175:
Kode:         self.assertEqual(device_energy_kwh(manager.find("Television")), 0.0)
Penjelasan: Memanggil `self.assertEqual(device_energy_kwh(manager.find("Television")), 0.0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 176:
Kode:         self.assertAlmostEqual(total_energy_kwh(manager), 0.15)
Penjelasan: Memanggil `self.assertAlmostEqual(total_energy_kwh(manager), 0.15)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_off_device_zero_and_essential_counted`, baris 171-176): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 177:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 178:
Kode:     def test_savings(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_savings` dengan parameter: self dan tipe kembalian `None`.

Line 179:
Kode:         saving, percent = compute_savings(5.0, 4.0)
Penjelasan: Menetapkan variabel `(saving, percent)` dengan nilai `compute_savings(5.0, 4.0)`.

Line 180:
Kode:         self.assertAlmostEqual(saving, 1.0)
Penjelasan: Memanggil `self.assertAlmostEqual(saving, 1.0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 181:
Kode:         self.assertAlmostEqual(percent, 20.0)
Penjelasan: Memanggil `self.assertAlmostEqual(percent, 20.0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 182:
Kode:         self.assertAlmostEqual(percent_change(5.0, 4.0), -20.0)
Penjelasan: Memanggil `self.assertAlmostEqual(percent_change(5.0, 4.0), -20.0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 183:
Kode:         self.assertEqual(compute_savings(0.0, 0.0), (0.0, 0.0))
Penjelasan: Memanggil `self.assertEqual(compute_savings(0.0, 0.0), (0.0, 0.0))` (hasilnya tidak disimpan; yang penting efeknya).

Line 184:
Kode:         with self.assertRaises(ValueError):
Penjelasan: Blok with: membuka konteks `self.assertRaises(ValueError)` dan menutupnya otomatis setelah blok selesai.

Line 185:
Kode:             compute_savings(4.0, 5.0)
Penjelasan: Memanggil `compute_savings(4.0, 5.0)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_savings`, baris 178-185): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 186:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 187:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 188:
Kode: class TestResearch(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestResearch` turunan unittest.TestCase. Tujuan: Eksperimen harus deterministik dan konsisten.

Line 189:
Kode:     """Eksperimen harus deterministik dan konsisten."""
Penjelasan: Bagian docstring `TestResearch`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 190:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 191:
Kode:     def test_experiment_1_accuracy_100(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_experiment_1_accuracy_100` dengan parameter: self dan tipe kembalian `None`.

Line 192:
Kode:         results = research.run_experiment_1()
Penjelasan: Menetapkan variabel `results` dengan nilai `research.run_experiment_1()`.

Line 193:
Kode:         self.assertEqual(sum(r[1] for r in results), 22)
Penjelasan: Memanggil `self.assertEqual(sum(r[1] for r in results), 22)` (hasilnya tidak disimpan; yang penting efeknya).

Line 194:
Kode:         self.assertTrue(all(r[3] == 100.0 for r in results))
Penjelasan: Memanggil `self.assertTrue(all(r[3] == 100.0 for r in results))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_experiment_1_accuracy_100`, baris 191-194): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 195:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 196:
Kode:     def test_experiment_2_eight_cases_all_pass(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_experiment_2_eight_cases_all_pass` dengan parameter: self dan tipe kembalian `None`.

Line 197:
Kode:         rows = research.run_experiment_2()
Penjelasan: Menetapkan variabel `rows` dengan nilai `research.run_experiment_2()`.

Line 198:
Kode:         self.assertEqual(len(rows), 8)
Penjelasan: Memanggil `self.assertEqual(len(rows), 8)` (hasilnya tidak disimpan; yang penting efeknya).

Line 199:
Kode:         self.assertTrue(all(r[3] == r[4] for r in rows))
Penjelasan: Memanggil `self.assertTrue(all(r[3] == r[4] for r in rows))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_experiment_2_eight_cases_all_pass`, baris 196-199): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 200:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 201:
Kode:     def test_experiment_3_ordering_and_nonnegative_savings(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_experiment_3_ordering_and_nonnegative_savings` dengan parameter: self dan tipe kembalian `None`.

Line 202:
Kode:         a, b, c = research.run_experiment_3()
Penjelasan: Menetapkan variabel `(a, b, c)` dengan nilai `research.run_experiment_3()`.

Line 203:
Kode:         self.assertGreaterEqual(a.total_kwh, b.total_kwh)
Penjelasan: Memanggil `self.assertGreaterEqual(a.total_kwh, b.total_kwh)` (hasilnya tidak disimpan; yang penting efeknya).

Line 204:
Kode:         self.assertGreaterEqual(b.total_kwh, c.total_kwh)
Penjelasan: Memanggil `self.assertGreaterEqual(b.total_kwh, c.total_kwh)` (hasilnya tidak disimpan; yang penting efeknya).

Line 205:
Kode:         self.assertGreater(a.total_kwh, c.total_kwh)
Penjelasan: Memanggil `self.assertGreater(a.total_kwh, c.total_kwh)` (hasilnya tidak disimpan; yang penting efeknya).

Line 206:
Kode:         for result in (b, c):
Penjelasan: Perulangan for: variabel `result` mengambil tiap elemen dari `(b, c)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 207:
Kode:             saving, percent = compute_savings(a.total_kwh, result.total_kwh)
Penjelasan: Menetapkan variabel `(saving, percent)` dengan nilai `compute_savings(a.total_kwh, result.total_kwh)`.

Line 208:
Kode:             self.assertGreaterEqual(saving, 0)
Penjelasan: Memanggil `self.assertGreaterEqual(saving, 0)` (hasilnya tidak disimpan; yang penting efeknya).

Line 209:
Kode:             self.assertGreaterEqual(percent, 0)
Penjelasan: Memanggil `self.assertGreaterEqual(percent, 0)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_experiment_3_ordering_and_nonnegative_savings`, baris 201-209): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 210:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 211:
Kode:     def test_experiment_3_essential_always_full_day(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_experiment_3_essential_always_full_day` dengan parameter: self dan tipe kembalian `None`.

Line 212:
Kode:         for result in research.run_experiment_3():
Penjelasan: Perulangan for: variabel `result` mengambil tiap elemen dari `research.run_experiment_3()`, dan blok di bawahnya diulang untuk tiap elemen.

Line 213:
Kode:             fridge = [row for row in result.rows if row[0] == "Refrigerator"][0]
Penjelasan: Menetapkan variabel `fridge` dengan nilai `[row for row in result.rows if row[0] == "Refrigerator"][0]`.

Line 214:
Kode:             self.assertEqual(fridge[1], 1440)
Penjelasan: Memanggil `self.assertEqual(fridge[1], 1440)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_experiment_3_essential_always_full_day`, baris 211-214): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 215:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 216:
Kode:     def test_experiment_3_is_deterministic(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_experiment_3_is_deterministic` dengan parameter: self dan tipe kembalian `None`.

Line 217:
Kode:         first = [r.total_kwh for r in research.run_experiment_3()]
Penjelasan: Menetapkan variabel `first` dengan nilai `[r.total_kwh for r in research.run_experiment_3()]`.

Line 218:
Kode:         second = [r.total_kwh for r in research.run_experiment_3()]
Penjelasan: Menetapkan variabel `second` dengan nilai `[r.total_kwh for r in research.run_experiment_3()]`.

Line 219:
Kode:         self.assertEqual(first, second)
Penjelasan: Memanggil `self.assertEqual(first, second)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_experiment_3_is_deterministic`, baris 216-219): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 220:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 221:
Kode:     def test_csv_written(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_csv_written` dengan parameter: self dan tipe kembalian `None`.

Line 222:
Kode:         with tempfile.TemporaryDirectory() as folder:
Penjelasan: Blok with: membuka konteks `tempfile.TemporaryDirectory() as folder` dan menutupnya otomatis setelah blok selesai.

Line 223:
Kode:             path = Path(folder) / "out.csv"
Penjelasan: Menetapkan variabel `path` dengan nilai `Path(folder) / "out.csv"`.

Line 224:
Kode:             research.run_all(csv_path=path)
Penjelasan: Memanggil `research.run_all(csv_path=path)` (hasilnya tidak disimpan; yang penting efeknya).

Line 225:
Kode:             lines = path.read_text(encoding="utf-8").splitlines()
Penjelasan: Menetapkan variabel `lines` dengan nilai `path.read_text(encoding="utf-8").splitlines()`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 226:
Kode:             self.assertEqual(lines[0], "experiment,case,item,metric,value,unit,data_type")
Penjelasan: Memanggil `self.assertEqual(lines[0], "experiment,case,item,metric,value,unit,data_type")` (hasilnya tidak disimpan; yang penting efeknya).

Line 227:
Kode:             self.assertGreater(len(lines), 50)
Penjelasan: Memanggil `self.assertGreater(len(lines), 50)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_csv_written`, baris 221-227): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 228:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 229:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 230:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 231:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tests/test_gui.py

~~~~text
File: tests/test_gui.py

Line 1:
Kode: """Unit test lapisan GUI (butuh display). Dilewati otomatis bila Tk tidak tersedia.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tes ini TIDAK menguji logika Boolean/kebijakan (sudah diuji modul aslinya);
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode: yang diuji adalah kontrak GUI: setiap kontrol memanggil simulasi asli dan
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode: tampilan mengikuti state setelah refresh().
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 8:
Kode: import unittest
Penjelasan: Mengimpor modul: unittest.

Line 9:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 10:
Kode: from config import default_config
Penjelasan: Mengimpor default_config dari modul `config`.

Line 11:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 12:
Kode: _root = None
Penjelasan: Menetapkan konstanta/variabel modul `_root` dengan nilai `None`.

Line 13:
Kode: TK_AVAILABLE = False
Penjelasan: Menetapkan konstanta/variabel modul `TK_AVAILABLE` dengan nilai `False`.

Line 14:
Kode: try:
Penjelasan: Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except. Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.

Line 15:
Kode:     import tkinter as tk
Penjelasan: Mengimpor modul: tkinter.

Line 16:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 17:
Kode:     _probe = tk.Tk()
Penjelasan: Menetapkan variabel `_probe` dengan nilai `tk.Tk()`.

Line 18:
Kode:     _probe.withdraw()
Penjelasan: Memanggil `_probe.withdraw()` (hasilnya tidak disimpan; yang penting efeknya).

Line 19:
Kode:     _root = _probe
Penjelasan: Menetapkan variabel `_root` dengan nilai `_probe`.

Line 20:
Kode:     TK_AVAILABLE = True
Penjelasan: Menetapkan variabel `TK_AVAILABLE` dengan nilai `True`.

Line 21:
Kode: except Exception:  # pragma: no cover - lingkungan tanpa display
Penjelasan: Penangkap kesalahan `except Exception: # pragma: no cover - lingkungan tanpa display`: dijalankan bila blok try melempar exception yang sesuai, sehingga program tidak berhenti mendadak.

Line 22:
Kode:     TK_AVAILABLE = False
Penjelasan: Menetapkan variabel `TK_AVAILABLE` dengan nilai `False`.

Line 23:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 24:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 25:
Kode: @unittest.skipUnless(TK_AVAILABLE, "Tkinter/display tidak tersedia")
Penjelasan: Dekorator `@unittest.skipUnless(TK_AVAILABLE, "Tkinter/display tidak tersedia")`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 26:
Kode: class TestGuiStateSync(unittest.TestCase):
Penjelasan: Mendefinisikan class `TestGuiStateSync` turunan unittest.TestCase dengan dekorator @unittest.skipUnless(TK_AVAILABLE, 'Tkinter/display tidak tersedia'). Tujuan: Memastikan GUI tidak menyimpan salinan state sendiri.

Line 27:
Kode:     """Memastikan GUI tidak menyimpan salinan state sendiri."""
Penjelasan: Bagian docstring `TestGuiStateSync`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 28:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 29:
Kode:     @classmethod
Penjelasan: Dekorator `@classmethod`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 30:
Kode:     def setUpClass(cls) -> None:
Penjelasan: Mendefinisikan fungsi `setUpClass` dengan parameter: cls dan tipe kembalian `None`.

Line 31:
Kode:         import gui
Penjelasan: Mengimpor modul: gui.

Line 32:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 33:
Kode:         cls.gui = gui
Penjelasan: Menetapkan variabel `cls.gui` dengan nilai `gui`.

Line 34:
Kode:         assert _root is not None
Penjelasan: Memastikan kondisi `_root is not None` benar. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 35:
Kode:         cls.root = _root
Penjelasan: Menetapkan variabel `cls.root` dengan nilai `_root`.

Line 36:
Kode:         cls.app = gui.SmartHomeApp(cls.root)
Penjelasan: Menetapkan variabel `cls.app` dengan nilai `gui.SmartHomeApp(cls.root)`.

Line 37:
Kode:         cls.root.update_idletasks()
Penjelasan: Memanggil `cls.root.update_idletasks()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `setUpClass`, baris 30-37): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 38:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 39:
Kode:     @classmethod
Penjelasan: Dekorator `@classmethod`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass).

Line 40:
Kode:     def tearDownClass(cls) -> None:
Penjelasan: Mendefinisikan fungsi `tearDownClass` dengan parameter: cls dan tipe kembalian `None`.

Line 41:
Kode:         cls.root.destroy()
Penjelasan: Memanggil `cls.root.destroy()` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `tearDownClass`, baris 40-41): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 42:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 43:
Kode:     def test_three_pages_exist(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_three_pages_exist` dengan parameter: self dan tipe kembalian `None`.

Line 44:
Kode:         self.assertEqual(sorted(self.app.pages), ["dashboard", "logic", "settings"])
Penjelasan: Memanggil `self.assertEqual(sorted(self.app.pages), ["dashboard", "logic", "settings"])` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_three_pages_exist`, baris 43-44): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 45:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 46:
Kode:     def test_sensor_toggle_updates_simulation(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_sensor_toggle_updates_simulation` dengan parameter: self dan tipe kembalian `None`.

Line 47:
Kode:         self.app.on_sensor("door_open", True)
Penjelasan: Memanggil `self.app.on_sensor("door_open", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 48:
Kode:         self.assertTrue(self.app.home.state.door_open)
Penjelasan: Memanggil `self.assertTrue(self.app.home.state.door_open)` (hasilnya tidak disimpan; yang penting efeknya).

Line 49:
Kode:         self.app.on_sensor("door_open", False)
Penjelasan: Memanggil `self.app.on_sensor("door_open", False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 50:
Kode:         self.assertFalse(self.app.home.state.door_open)
Penjelasan: Memanggil `self.assertFalse(self.app.home.state.door_open)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_sensor_toggle_updates_simulation`, baris 46-50): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 51:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 52:
Kode:     def test_alarm_follows_security_rule(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_alarm_follows_security_rule` dengan parameter: self dan tipe kembalian `None`.

Line 53:
Kode:         from security import evaluate_security
Penjelasan: Mengimpor evaluate_security dari modul `security`.

Line 54:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 55:
Kode:         self.app.on_security_mode(True)
Penjelasan: Memanggil `self.app.on_security_mode(True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 56:
Kode:         self.app.on_sensor("motion_detected", True)
Penjelasan: Memanggil `self.app.on_sensor("motion_detected", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 57:
Kode:         expected = evaluate_security(True, self.app.home.state.door_open, True).alarm_active
Penjelasan: Menetapkan variabel `expected` dengan nilai `evaluate_security(True, self.app.home.state.door_open, True).alarm_active`.

Line 58:
Kode:         self.assertEqual(expected, self.app.home.state.security_mode and True)
Penjelasan: Memanggil `self.assertEqual(expected, self.app.home.state.security_mode and True)` (hasilnya tidak disimpan; yang penting efeknya). Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 59:
Kode:         self.assertEqual(self.app.rule_widgets[0]["pill"].cget("text"),
Penjelasan: Memanggil `self.assertEqual(self.app.rule_widgets[0]["pill"].cget("text"), "ALARM AKTIF" if expected else "ALARM MATI")` (hasilnya tidak disimpan; yang penting efeknya).

Line 60:
Kode:                          "ALARM AKTIF" if expected else "ALARM MATI")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 59 (`self.assertEqual(self.app.rule_widgets[0]["pill"].cget("t...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 61:
Kode:         self.app.on_sensor("motion_detected", False)
Penjelasan: Memanggil `self.app.on_sensor("motion_detected", False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 62:
Kode:         self.app.on_security_mode(False)
Penjelasan: Memanggil `self.app.on_security_mode(False)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_alarm_follows_security_rule`, baris 52-62): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 63:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 64:
Kode:     def test_lighting_toggle_drives_conditional_device(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_lighting_toggle_drives_conditional_device` dengan parameter: self dan tipe kembalian `None`.

Line 65:
Kode:         self.app.on_lighting_mode_value("AUTO")
Penjelasan: Memanggil `self.app.on_lighting_mode_value("AUTO")` (hasilnya tidak disimpan; yang penting efeknya).

Line 66:
Kode:         self.app.on_sensor("occupied", True)
Penjelasan: Memanggil `self.app.on_sensor("occupied", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 67:
Kode:         self.app.on_sensor("dark", True)
Penjelasan: Memanggil `self.app.on_sensor("dark", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 68:
Kode:         self.assertTrue(self.app.home.manager.find("Main Lighting").is_on)
Penjelasan: Memanggil `self.assertTrue(self.app.home.manager.find("Main Lighting").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 69:
Kode:         self.app.on_sensor("dark", False)
Penjelasan: Memanggil `self.app.on_sensor("dark", False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 70:
Kode:         self.assertFalse(self.app.home.manager.find("Main Lighting").is_on)
Penjelasan: Memanggil `self.assertFalse(self.app.home.manager.find("Main Lighting").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_lighting_toggle_drives_conditional_device`, baris 64-70): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 71:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 72:
Kode:     def test_essential_device_cannot_be_switched_off(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_essential_device_cannot_be_switched_off` dengan parameter: self dan tipe kembalian `None`.

Line 73:
Kode:         self.app.on_device("Refrigerator")
Penjelasan: Memanggil `self.app.on_device("Refrigerator")` (hasilnya tidak disimpan; yang penting efeknya).

Line 74:
Kode:         self.assertTrue(self.app.home.manager.find("Refrigerator").is_on)
Penjelasan: Memanggil `self.assertTrue(self.app.home.manager.find("Refrigerator").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_essential_device_cannot_be_switched_off`, baris 72-74): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 75:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 76:
Kode:     def test_energy_saving_blocks_nonessential(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_energy_saving_blocks_nonessential` dengan parameter: self dan tipe kembalian `None`.

Line 77:
Kode:         self.app.on_energy_saving(False)
Penjelasan: Memanggil `self.app.on_energy_saving(False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 78:
Kode:         self.app.on_device("Television")
Penjelasan: Memanggil `self.app.on_device("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 79:
Kode:         self.assertTrue(self.app.home.manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertTrue(self.app.home.manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 80:
Kode:         self.app.on_energy_saving(True)
Penjelasan: Memanggil `self.app.on_energy_saving(True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 81:
Kode:         self.assertFalse(self.app.home.manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertFalse(self.app.home.manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 82:
Kode:         self.app.on_energy_saving(False)
Penjelasan: Memanggil `self.app.on_energy_saving(False)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_energy_saving_blocks_nonessential`, baris 76-82): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 83:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 84:
Kode:     def test_appliance_count_matches_simulation(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_appliance_count_matches_simulation` dengan parameter: self dan tipe kembalian `None`.

Line 85:
Kode:         on = sum(1 for d in self.app.home.manager.devices if d.is_on)
Penjelasan: Menetapkan variabel `on` dengan nilai `sum(1 for d in self.app.home.manager.devices if d.is_on)`.

Line 86:
Kode:         self.assertIn(f"{on} /", self.app.stat["devices"][0].cget("text"))
Penjelasan: Memanggil `self.assertIn(f"{on} /", self.app.stat["devices"][0].cget("text"))` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_appliance_count_matches_simulation`, baris 84-86): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 87:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 88:
Kode:     def test_all_operators_render_correct_arity(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_all_operators_render_correct_arity` dengan parameter: self dan tipe kembalian `None`.

Line 89:
Kode:         from boolean_operations import OPERATOR_NAMES, operator_arity, truth_table
Penjelasan: Mengimpor OPERATOR_NAMES, operator_arity, truth_table dari modul `boolean_operations`.

Line 90:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 91:
Kode:         for name in OPERATOR_NAMES:
Penjelasan: Perulangan for: variabel `name` mengambil tiap elemen dari `OPERATOR_NAMES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 92:
Kode:             self.app.select_operator(name)
Penjelasan: Memanggil `self.app.select_operator(name)` (hasilnya tidak disimpan; yang penting efeknya).

Line 93:
Kode:             rows = self.app.truth_table.get_children()
Penjelasan: Menetapkan variabel `rows` dengan nilai `self.app.truth_table.get_children()`.

Line 94:
Kode:             self.assertEqual(len(rows), 2 ** operator_arity(name))
Penjelasan: Memanggil `self.assertEqual(len(rows), 2 ** operator_arity(name))` (hasilnya tidak disimpan; yang penting efeknya).

Line 95:
Kode:             shown = [tuple(self.app.truth_table.item(r, "values")[:-1]) for r in rows]
Penjelasan: Menetapkan variabel `shown` dengan nilai `[tuple(self.app.truth_table.item(r, "values")[:-1]) for r in rows]`.

Line 96:
Kode:             expected = [tuple(str(int(v)) for v in inputs) for inputs, _ in truth_table(name)]
Penjelasan: Menetapkan variabel `expected` dengan nilai `[tuple(str(int(v)) for v in inputs) for inputs, _ in truth_table(name)]`.

Line 97:
Kode:             self.assertEqual(shown, expected)
Penjelasan: Memanggil `self.assertEqual(shown, expected)` (hasilnya tidak disimpan; yang penting efeknya).

Line 98:
Kode:             outputs = [self.app.truth_table.item(r, "values")[-1] for r in rows]
Penjelasan: Menetapkan variabel `outputs` dengan nilai `[self.app.truth_table.item(r, "values")[-1] for r in rows]`.

Line 99:
Kode:             self.assertEqual(outputs, [str(int(o)) for _, o in truth_table(name)])
Penjelasan: Memanggil `self.assertEqual(outputs, [str(int(o)) for _, o in truth_table(name)])` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_all_operators_render_correct_arity`, baris 88-99): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 100:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 101:
Kode:     def test_operator_result_matches_module(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_operator_result_matches_module` dengan parameter: self dan tipe kembalian `None`.

Line 102:
Kode:         from boolean_operations import evaluate_operator
Penjelasan: Mengimpor evaluate_operator dari modul `boolean_operations`.

Line 103:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 104:
Kode:         self.app.select_operator("NOT")
Penjelasan: Memanggil `self.app.select_operator("NOT")` (hasilnya tidak disimpan; yang penting efeknya).

Line 105:
Kode:         expected = evaluate_operator("NOT", self.app.input_a)
Penjelasan: Menetapkan variabel `expected` dengan nilai `evaluate_operator("NOT", self.app.input_a)`.

Line 106:
Kode:         self.assertEqual(self.app.output_label.cget("text"),
Penjelasan: Memanggil `self.assertEqual(self.app.output_label.cget("text"), f"NOT({int(self.app.input_a)}) = {int(expected)}")` (hasilnya tidak disimpan; yang penting efeknya).

Line 107:
Kode:                          f"NOT({int(self.app.input_a)}) = {int(expected)}")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 106 (`self.assertEqual(self.app.output_label.cget("text"),`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Hubungan antarbaris (fungsi `test_operator_result_matches_module`, baris 101-107): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 108:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 109:
Kode:     def test_rules_mirror_application_state(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_rules_mirror_application_state` dengan parameter: self dan tipe kembalian `None`.

Line 110:
Kode:         state = self.app.home.state
Penjelasan: Menetapkan variabel `state` dengan nilai `self.app.home.state`.

Line 111:
Kode:         self.app.refresh_all()
Penjelasan: Memanggil `self.app.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Line 112:
Kode:         self.assertEqual(len(self.app.rule_widgets), 8)
Penjelasan: Memanggil `self.assertEqual(len(self.app.rule_widgets), 8)` (hasilnya tidak disimpan; yang penting efeknya).

Line 113:
Kode:         expressions = [w["expr"].cget("text") for w in self.app.rule_widgets]
Penjelasan: Menetapkan variabel `expressions` dengan nilai `[w["expr"].cget("text") for w in self.app.rule_widgets]`.

Line 114:
Kode:         self.assertIn("alarm_active = security_mode AND (door_open OR motion_detected)",
Penjelasan: Memanggil `self.assertIn("alarm_active = security_mode AND (door_open OR motion_detected)", expressions)` (hasilnya tidak disimpan; yang penting efeknya).

Line 115:
Kode:                       expressions)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 114 (`self.assertIn("alarm_active = security_mode AND (door_ope...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 116:
Kode:         self.assertTrue(any("lamp_on = occupied AND dark" in e for e in expressions))
Penjelasan: Memanggil `self.assertTrue(any("lamp_on = occupied AND dark" in e for e in expressions))` (hasilnya tidak disimpan; yang penting efeknya).

Line 117:
Kode:         self.assertTrue(any("nonessential_allowed = occupied AND NOT energy_saving_mode" in e
Penjelasan: Memanggil `self.assertTrue(any("nonessential_allowed = occupied AND NOT energy_saving_mode" in e for e in expressions))` (hasilnya tidak disimpan; yang penting efeknya).

Line 118:
Kode:                             for e in expressions))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 117 (`self.assertTrue(any("nonessential_allowed = occupied AND ...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 119:
Kode:         self.app.on_sensor("door_open", True)
Penjelasan: Memanggil `self.app.on_sensor("door_open", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 120:
Kode:         self.assertIn("door_open=1", self.app.rule_widgets[0]["values"].cget("text"))
Penjelasan: Memanggil `self.assertIn("door_open=1", self.app.rule_widgets[0]["values"].cget("text"))` (hasilnya tidak disimpan; yang penting efeknya).

Line 121:
Kode:         self.app.on_sensor("door_open", False)
Penjelasan: Memanggil `self.app.on_sensor("door_open", False)` (hasilnya tidak disimpan; yang penting efeknya).

Line 122:
Kode:         self.assertFalse(state.door_open)
Penjelasan: Memanggil `self.assertFalse(state.door_open)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_rules_mirror_application_state`, baris 109-122): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 123:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 124:
Kode:     def test_reset_restores_initial_state_and_widgets(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_reset_restores_initial_state_and_widgets` dengan parameter: self dan tipe kembalian `None`.

Line 125:
Kode:         self.app.on_security_mode(True)
Penjelasan: Memanggil `self.app.on_security_mode(True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 126:
Kode:         self.app.on_sensor("dark", True)
Penjelasan: Memanggil `self.app.on_sensor("dark", True)` (hasilnya tidak disimpan; yang penting efeknya).

Line 127:
Kode:         self.app.on_device("Television")
Penjelasan: Memanggil `self.app.on_device("Television")` (hasilnya tidak disimpan; yang penting efeknya).

Line 128:
Kode:         self.app.on_advance()
Penjelasan: Memanggil `self.app.on_advance()` (hasilnya tidak disimpan; yang penting efeknya).

Line 129:
Kode:         self.app.home = self.app._new_home()
Penjelasan: Menetapkan variabel `self.app.home` dengan nilai `self.app._new_home()`.

Line 130:
Kode:         self.app._rebuild_device_rows()
Penjelasan: Memanggil `self.app._rebuild_device_rows()` (hasilnya tidak disimpan; yang penting efeknya).

Line 131:
Kode:         self.app.refresh_all()
Penjelasan: Memanggil `self.app.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Line 132:
Kode:         self.root.update_idletasks()
Penjelasan: Memanggil `self.root.update_idletasks()` (hasilnya tidak disimpan; yang penting efeknya).

Line 133:
Kode:         state = self.app.home.state
Penjelasan: Menetapkan variabel `state` dengan nilai `self.app.home.state`.

Line 134:
Kode:         self.assertFalse(state.security_mode)
Penjelasan: Memanggil `self.assertFalse(state.security_mode)` (hasilnya tidak disimpan; yang penting efeknya).

Line 135:
Kode:         self.assertFalse(state.dark)
Penjelasan: Memanggil `self.assertFalse(state.dark)` (hasilnya tidak disimpan; yang penting efeknya).

Line 136:
Kode:         self.assertFalse(self.app.home.manager.find("Television").is_on)
Penjelasan: Memanggil `self.assertFalse(self.app.home.manager.find("Television").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Line 137:
Kode:         on_names = [d.spec.name for d in self.app.home.manager.devices if d.is_on]
Penjelasan: Menetapkan variabel `on_names` dengan nilai `[d.spec.name for d in self.app.home.manager.devices if d.is_on]`.

Line 138:
Kode:         self.assertEqual(on_names, ["Refrigerator"])
Penjelasan: Memanggil `self.assertEqual(on_names, ["Refrigerator"])` (hasilnya tidak disimpan; yang penting efeknya).

Line 139:
Kode:         self.assertEqual(len(self.app.device_rows), 5)
Penjelasan: Memanggil `self.assertEqual(len(self.app.device_rows), 5)` (hasilnya tidak disimpan; yang penting efeknya).

Line 140:
Kode:         # widget hasil rebuild tetap terhubung ke simulasi
Penjelasan: Komentar: penjelasan untuk pembaca, tidak dieksekusi Python.

Line 141:
Kode:         self.app.on_device("Fan")
Penjelasan: Memanggil `self.app.on_device("Fan")` (hasilnya tidak disimpan; yang penting efeknya).

Line 142:
Kode:         self.assertTrue(self.app.home.manager.find("Fan").is_on)
Penjelasan: Memanggil `self.assertTrue(self.app.home.manager.find("Fan").is_on)` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_reset_restores_initial_state_and_widgets`, baris 124-142): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 143:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 144:
Kode:     def test_energy_uses_simulation_values(self) -> None:
Penjelasan: Mendefinisikan fungsi `test_energy_uses_simulation_values` dengan parameter: self dan tipe kembalian `None`.

Line 145:
Kode:         from energy_manager import total_energy_kwh
Penjelasan: Mengimpor total_energy_kwh dari modul `energy_manager`.

Line 146:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 147:
Kode:         self.app.refresh_all()
Penjelasan: Memanggil `self.app.refresh_all()` (hasilnya tidak disimpan; yang penting efeknya).

Line 148:
Kode:         expected = f"{total_energy_kwh(self.app.home.manager):.4f} kWh"
Penjelasan: Menetapkan variabel `expected` dengan nilai `f"{total_energy_kwh(self.app.home.manager):.4f} kWh"`.

Line 149:
Kode:         self.assertEqual(self.app.stat["energy"][0].cget("text"), expected)
Penjelasan: Memanggil `self.assertEqual(self.app.stat["energy"][0].cget("text"), expected)` (hasilnya tidak disimpan; yang penting efeknya).

Line 150:
Kode:         self.assertIn("simulasi", self.app.stat["energy"][1].cget("text").lower())
Penjelasan: Memanggil `self.assertIn("simulasi", self.app.stat["energy"][1].cget("text").lower())` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `test_energy_uses_simulation_values`, baris 144-150): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran.

Line 151:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 152:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 153:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 154:
Kode:     unittest.main()
Penjelasan: Memanggil `unittest.main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~

## tools/generate_line_guide.py

~~~~text
File: tools/generate_line_guide.py

Line 1:
Kode: """Pembuat docs/LINE_BY_LINE_GUIDE.md secara otomatis dari source code final.
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 2:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 3:
Kode: Tujuan file:
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 4:
Kode:     Menjamin nomor baris pada panduan SELALU sama dengan source code. Setiap
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 5:
Kode:     baris dibaca memakai modul `ast` (Standard Library) sehingga penjelasan
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 6:
Kode:     mengacu pada struktur program yang sebenarnya (import, fungsi, parameter,
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 7:
Kode:     return, kondisi, loop, ekspresi Boolean, file handling, exception, dll.).
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 8:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 9:
Kode: Cara pakai (jalankan dari folder proyek, ulangi setiap kali kode berubah):
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 10:
Kode:     python tools/generate_line_guide.py
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 11:
Kode: """
Penjelasan: Bagian docstring modul: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 12:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 13:
Kode: import ast
Penjelasan: Mengimpor modul: ast.

Line 14:
Kode: import re
Penjelasan: Mengimpor modul: re.

Line 15:
Kode: from pathlib import Path
Penjelasan: Mengimpor Path dari modul `pathlib`.

Line 16:
Kode: from typing import Dict, List, Optional, Set, Tuple
Penjelasan: Mengimpor Dict, List, Optional, Set, Tuple dari modul `typing`.

Line 17:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 18:
Kode: ROOT = Path(__file__).resolve().parent.parent
Penjelasan: Menetapkan konstanta/variabel modul `ROOT` dengan nilai `Path(__file__).resolve().parent.parent`.

Line 19:
Kode: OUTPUT = ROOT / "docs" / "LINE_BY_LINE_GUIDE.md"
Penjelasan: Menetapkan konstanta/variabel modul `OUTPUT` dengan nilai `ROOT / "docs" / "LINE_BY_LINE_GUIDE.md"`.

Line 20:
Kode: FENCE = "~~~~"
Penjelasan: Menetapkan konstanta/variabel modul `FENCE` dengan nilai `"~~~~"`.

Line 21:
Kode: COMPOUND = (ast.FunctionDef, ast.ClassDef, ast.If, ast.For, ast.While, ast.Try, ast.With)
Penjelasan: Menetapkan konstanta/variabel modul `COMPOUND` dengan nilai `(ast.FunctionDef, ast.ClassDef, ast.If, ast.For, ast.While, ast.Try, ast.With)`.

Line 22:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 23:
Kode: SOURCE_FILES = [
Penjelasan: Menetapkan konstanta/variabel modul `SOURCE_FILES` dengan nilai `[ "boolean_operations.py", "config.py", "sensors.py", "security.py", "lighting.py", "appliances.py", "energ...`.

Line 24:
Kode:     "boolean_operations.py", "config.py", "sensors.py", "security.py", "lighting.py",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 25:
Kode:     "appliances.py", "energy_manager.py", "research.py", "main.py", "gui.py",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 26:
Kode:     "tests/test_boolean_operations.py", "tests/test_security.py", "tests/test_lighting.py",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 27:
Kode:     "tests/test_appliances.py", "tests/test_energy_manager.py", "tests/test_gui.py",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 28:
Kode:     "tools/generate_line_guide.py",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 29:
Kode: ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 23 (`SOURCE_FILES = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 30:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 31:
Kode: BOOLEAN_FUNCTIONS = {
Penjelasan: Menetapkan konstanta/variabel modul `BOOLEAN_FUNCTIONS` dengan nilai `{ "boolean_and(": "AND", "boolean_or(": "OR", "boolean_not(": "NOT", "boolean_xor(": "XOR", "boolean_nand("...`.

Line 32:
Kode:     "boolean_and(": "AND", "boolean_or(": "OR", "boolean_not(": "NOT",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 31 (`BOOLEAN_FUNCTIONS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 33:
Kode:     "boolean_xor(": "XOR", "boolean_nand(": "NAND", "boolean_nor(": "NOR",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 31 (`BOOLEAN_FUNCTIONS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 34:
Kode: }
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 31 (`BOOLEAN_FUNCTIONS = {`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 35:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 36:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 37:
Kode: def short(text: str, limit: int = 110) -> str:
Penjelasan: Mendefinisikan fungsi `short` dengan parameter: text: str, limit: int=110 dan tipe kembalian `str`. Tujuan: Memendekkan teks panjang agar penjelasan tetap terbaca.

Line 38:
Kode:     """Memendekkan teks panjang agar penjelasan tetap terbaca."""
Penjelasan: Bagian docstring `short`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 39:
Kode:     text = " ".join(text.split())
Penjelasan: Menetapkan variabel `text` dengan nilai `" ".join(text.split())`.

Line 40:
Kode:     return text if len(text) <= limit else text[: limit - 3] + "..."
Penjelasan: Mengembalikan hasil ekspresi `text if len(text) <= limit else text[: limit - 3] + "..."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `short`, baris 37-40): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Memendekkan teks panjang agar penjelasan tetap terbaca.

Line 41:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 42:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 43:
Kode: def segment(source: str, node: Optional[ast.AST]) -> str:
Penjelasan: Mendefinisikan fungsi `segment` dengan parameter: source: str, node: Optional[ast.AST] dan tipe kembalian `str`. Tujuan: Mengambil potongan kode sumber suatu node (string kosong bila tidak ada).

Line 44:
Kode:     """Mengambil potongan kode sumber suatu node (string kosong bila tidak ada)."""
Penjelasan: Bagian docstring `segment`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 45:
Kode:     if node is None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `node is None` bernilai True.

Line 46:
Kode:         return ""
Penjelasan: Mengembalikan hasil ekspresi `""` kepada pemanggil fungsi.

Line 47:
Kode:     return short(ast.get_source_segment(source, node) or "")
Penjelasan: Mengembalikan hasil ekspresi `short(ast.get_source_segment(source, node) or "")` kepada pemanggil fungsi. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Hubungan antarbaris (fungsi `segment`, baris 43-47): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Mengambil potongan kode sumber suatu node (string kosong bila tidak ada).

Line 48:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 49:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 50:
Kode: def first_sentence(doc: Optional[str]) -> str:
Penjelasan: Mendefinisikan fungsi `first_sentence` dengan parameter: doc: Optional[str] dan tipe kembalian `str`. Tujuan: Kalimat/baris pertama sebuah docstring.

Line 51:
Kode:     """Kalimat/baris pertama sebuah docstring."""
Penjelasan: Bagian docstring `first_sentence`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 52:
Kode:     if not doc:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not doc` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 53:
Kode:         return ""
Penjelasan: Mengembalikan hasil ekspresi `""` kepada pemanggil fungsi.

Line 54:
Kode:     return doc.strip().splitlines()[0].strip()
Penjelasan: Mengembalikan hasil ekspresi `doc.strip().splitlines()[0].strip()` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `first_sentence`, baris 50-54): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Kalimat/baris pertama sebuah docstring.

Line 55:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 56:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 57:
Kode: def extra_notes(code: str) -> str:
Penjelasan: Mendefinisikan fungsi `extra_notes` dengan parameter: code: str dan tipe kembalian `str`. Tujuan: Catatan tambahan: ekspresi Boolean, file handling, dan exception handling.

Line 58:
Kode:     """Catatan tambahan: ekspresi Boolean, file handling, dan exception handling."""
Penjelasan: Bagian docstring `extra_notes`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 59:
Kode:     notes = []
Penjelasan: Menetapkan variabel `notes` dengan nilai `[]`.

Line 60:
Kode:     code = re.sub(r"(\"[^\"]*\"|'[^']*')", '""', code)   # abaikan isi string literal
Penjelasan: Menetapkan variabel `code` dengan nilai `re.sub(r"(\"[^\"]*\"|'[^']*')", '""', code)`.

Line 61:
Kode:     ops = [name for token, name in BOOLEAN_FUNCTIONS.items() if token in code]
Penjelasan: Menetapkan variabel `ops` dengan nilai `[name for token, name in BOOLEAN_FUNCTIONS.items() if token in code]`.

Line 62:
Kode:     if ops:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `ops` bernilai True.

Line 63:
Kode:         notes.append(f"Ekspresi Boolean: memakai operator {', '.join(ops)} dari boolean_operations.py.")
Penjelasan: Memanggil `notes.append(f"Ekspresi Boolean: memakai operator {', '.join(ops)} dari boolean_operations.py.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 64:
Kode:     if any(f" {word} " in f" {code} " for word in ("and", "or")) or " not " in f" {code} " \
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `any(f" {word} " in f" {code} " for word in ("and", "or")) or " not " in f" {code} " \ or code.strip().start...` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 65:
Kode:             or code.strip().startswith("not "):
Penjelasan: Lanjutan header yang dimulai pada baris 64: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 66:
Kode:         notes.append("Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).")
Penjelasan: Memanggil `notes.append("Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).")` (hasilnya tidak disimpan; yang penting efeknya).

Line 67:
Kode:     if any(token in code for token in ("read_text", "write_text", "open(", "csv.writer", "writerow",
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `any(token in code for token in ("read_text", "write_text", "open(", "csv.writer", "writerow", "json.loads",...` bernilai True.

Line 68:
Kode:                                        "json.loads", "json.dumps", "mkdir")):
Penjelasan: Lanjutan header yang dimulai pada baris 67: bagian parameter/kondisi yang ditulis lebih dari satu baris.

Line 69:
Kode:         notes.append("File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).")
Penjelasan: Memanggil `notes.append("File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).")` (hasilnya tidak disimpan; yang penting efeknya).

Line 70:
Kode:     if code.strip().startswith(("raise ", "except")) or code.strip() == "try:":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `code.strip().startswith(("raise ", "except")) or code.strip() == "try:"` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 71:
Kode:         notes.append("Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.")
Penjelasan: Memanggil `notes.append("Exception handling: menangani atau melaporkan kesalahan agar program tidak berhenti mendadak.")` (hasilnya tidak disimpan; yang penting efeknya).

Line 72:
Kode:     return " ".join(notes)
Penjelasan: Mengembalikan hasil ekspresi `" ".join(notes)` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `extra_notes`, baris 57-72): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Catatan tambahan: ekspresi Boolean, file handling, dan exception handling.

Line 73:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 74:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 75:
Kode: def describe_function(node: ast.FunctionDef, source: str) -> str:
Penjelasan: Mendefinisikan fungsi `describe_function` dengan parameter: node: ast.FunctionDef, source: str dan tipe kembalian `str`. Tujuan: Penjelasan baris `def`.

Line 76:
Kode:     """Penjelasan baris `def`."""
Penjelasan: Bagian docstring `describe_function`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 77:
Kode:     args = ast.unparse(node.args) or "(tanpa parameter)"
Penjelasan: Menetapkan variabel `args` dengan nilai `ast.unparse(node.args) or "(tanpa parameter)"`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 78:
Kode:     returns = f" dan tipe kembalian `{ast.unparse(node.returns)}`" if node.returns else ""
Penjelasan: Menetapkan variabel `returns` dengan nilai `f" dan tipe kembalian `{ast.unparse(node.returns)}`" if node.returns else ""`.

Line 79:
Kode:     purpose = first_sentence(ast.get_docstring(node))
Penjelasan: Menetapkan variabel `purpose` dengan nilai `first_sentence(ast.get_docstring(node))`.

Line 80:
Kode:     text = f"Mendefinisikan fungsi `{node.name}` dengan parameter: {args}{returns}."
Penjelasan: Menetapkan variabel `text` dengan nilai `f"Mendefinisikan fungsi `{node.name}` dengan parameter: {args}{returns}."`.

Line 81:
Kode:     return text + (f" Tujuan: {purpose}" if purpose else "")
Penjelasan: Mengembalikan hasil ekspresi `text + (f" Tujuan: {purpose}" if purpose else "")` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `describe_function`, baris 75-81): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Penjelasan baris `def`.

Line 82:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 83:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 84:
Kode: def describe_statement(node: ast.stmt, source: str, text: str, in_class: bool, at_module: bool) -> str:
Penjelasan: Mendefinisikan fungsi `describe_statement` dengan parameter: node: ast.stmt, source: str, text: str, in_class: bool, at_module: bool dan tipe kembalian `str`. Tujuan: Penjelasan satu pernyataan berdasarkan jenis node AST-nya.

Line 85:
Kode:     """Penjelasan satu pernyataan berdasarkan jenis node AST-nya."""
Penjelasan: Bagian docstring `describe_statement`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 86:
Kode:     if isinstance(node, ast.Import):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Import)` bernilai True.

Line 87:
Kode:         return "Mengimpor modul: " + ", ".join(a.name for a in node.names) + "."
Penjelasan: Mengembalikan hasil ekspresi `"Mengimpor modul: " + ", ".join(a.name for a in node.names) + "."` kepada pemanggil fungsi.

Line 88:
Kode:     if isinstance(node, ast.ImportFrom):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.ImportFrom)` bernilai True.

Line 89:
Kode:         names = ", ".join(a.name for a in node.names)
Penjelasan: Menetapkan variabel `names` dengan nilai `", ".join(a.name for a in node.names)`.

Line 90:
Kode:         return f"Mengimpor {names} dari modul `{node.module}`."
Penjelasan: Mengembalikan hasil ekspresi `f"Mengimpor {names} dari modul `{node.module}`."` kepada pemanggil fungsi.

Line 91:
Kode:     if isinstance(node, ast.FunctionDef):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.FunctionDef)` bernilai True.

Line 92:
Kode:         return describe_function(node, source)
Penjelasan: Mengembalikan hasil ekspresi `describe_function(node, source)` kepada pemanggil fungsi.

Line 93:
Kode:     if isinstance(node, ast.ClassDef):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.ClassDef)` bernilai True.

Line 94:
Kode:         bases = ", ".join(ast.unparse(b) for b in node.bases)
Penjelasan: Menetapkan variabel `bases` dengan nilai `", ".join(ast.unparse(b) for b in node.bases)`.

Line 95:
Kode:         decorators = ", ".join("@" + ast.unparse(d) for d in node.decorator_list)
Penjelasan: Menetapkan variabel `decorators` dengan nilai `", ".join("@" + ast.unparse(d) for d in node.decorator_list)`.

Line 96:
Kode:         purpose = first_sentence(ast.get_docstring(node))
Penjelasan: Menetapkan variabel `purpose` dengan nilai `first_sentence(ast.get_docstring(node))`.

Line 97:
Kode:         extra = (f" turunan {bases}" if bases else "") + (f" dengan dekorator {decorators}" if decorators else "")
Penjelasan: Menetapkan variabel `extra` dengan nilai `(f" turunan {bases}" if bases else "") + (f" dengan dekorator {decorators}" if decorators else "")`.

Line 98:
Kode:         return f"Mendefinisikan class `{node.name}`{extra}." + (f" Tujuan: {purpose}" if purpose else "")
Penjelasan: Mengembalikan hasil ekspresi `f"Mendefinisikan class `{node.name}`{extra}." + (f" Tujuan: {purpose}" if purpose else "")` kepada pemanggil fungsi.

Line 99:
Kode:     if isinstance(node, ast.Return):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Return)` bernilai True.

Line 100:
Kode:         value = segment(source, node.value)
Penjelasan: Menetapkan variabel `value` dengan nilai `segment(source, node.value)`.

Line 101:
Kode:         return f"Mengembalikan hasil ekspresi `{value}` kepada pemanggil fungsi." if value else \
Penjelasan: Mengembalikan hasil ekspresi `f"Mengembalikan hasil ekspresi `{value}` kepada pemanggil fungsi." if value else \ "Keluar dari fungsi tanp...` kepada pemanggil fungsi.

Line 102:
Kode:             "Keluar dari fungsi tanpa nilai (None)."
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 101 (`return f"Mengembalikan hasil ekspresi `{value}` kepada pe...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 103:
Kode:     if isinstance(node, ast.AnnAssign):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.AnnAssign)` bernilai True.

Line 104:
Kode:         target = ast.unparse(node.target)
Penjelasan: Menetapkan variabel `target` dengan nilai `ast.unparse(node.target)`.

Line 105:
Kode:         kind = "atribut class" if in_class else "variabel"
Penjelasan: Menetapkan variabel `kind` dengan nilai `"atribut class" if in_class else "variabel"`.

Line 106:
Kode:         default = f" dengan nilai awal `{segment(source, node.value)}`" if node.value else ""
Penjelasan: Menetapkan variabel `default` dengan nilai `f" dengan nilai awal `{segment(source, node.value)}`" if node.value else ""`.

Line 107:
Kode:         return f"Mendeklarasikan {kind} `{target}` bertipe `{ast.unparse(node.annotation)}`{default}."
Penjelasan: Mengembalikan hasil ekspresi `f"Mendeklarasikan {kind} `{target}` bertipe `{ast.unparse(node.annotation)}`{default}."` kepada pemanggil fungsi.

Line 108:
Kode:     if isinstance(node, ast.Assign):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Assign)` bernilai True.

Line 109:
Kode:         targets = ", ".join(ast.unparse(t) for t in node.targets)
Penjelasan: Menetapkan variabel `targets` dengan nilai `", ".join(ast.unparse(t) for t in node.targets)`.

Line 110:
Kode:         kind = "konstanta/variabel modul" if at_module else "variabel"
Penjelasan: Menetapkan variabel `kind` dengan nilai `"konstanta/variabel modul" if at_module else "variabel"`.

Line 111:
Kode:         return f"Menetapkan {kind} `{targets}` dengan nilai `{segment(source, node.value)}`."
Penjelasan: Mengembalikan hasil ekspresi `f"Menetapkan {kind} `{targets}` dengan nilai `{segment(source, node.value)}`."` kepada pemanggil fungsi.

Line 112:
Kode:     if isinstance(node, ast.AugAssign):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.AugAssign)` bernilai True.

Line 113:
Kode:         return f"Memperbarui `{ast.unparse(node.target)}` dengan operasi `{type(node.op).__name__}` terhadap `{segment(source, node.value)}`."
Penjelasan: Mengembalikan hasil ekspresi `f"Memperbarui `{ast.unparse(node.target)}` dengan operasi `{type(node.op).__name__}` terhadap `{segment(sou...` kepada pemanggil fungsi.

Line 114:
Kode:     if isinstance(node, ast.If):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.If)` bernilai True.

Line 115:
Kode:         kind = "Percabangan alternatif (elif)" if text.lstrip().startswith("elif") else "Percabangan (if)"
Penjelasan: Menetapkan variabel `kind` dengan nilai `"Percabangan alternatif (elif)" if text.lstrip().startswith("elif") else "Percabangan (if)"`.

Line 116:
Kode:         return f"{kind}: blok di bawahnya hanya dijalankan jika kondisi `{segment(source, node.test)}` bernilai True."
Penjelasan: Mengembalikan hasil ekspresi `f"{kind}: blok di bawahnya hanya dijalankan jika kondisi `{segment(source, node.test)}` bernilai True."` kepada pemanggil fungsi.

Line 117:
Kode:     if isinstance(node, ast.For):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.For)` bernilai True.

Line 118:
Kode:         return (f"Perulangan for: variabel `{ast.unparse(node.target)}` mengambil tiap elemen dari "
Penjelasan: Mengembalikan hasil ekspresi `f"Perulangan for: variabel `{ast.unparse(node.target)}` mengambil tiap elemen dari " f"`{segment(source, no...` kepada pemanggil fungsi.

Line 119:
Kode:                 f"`{segment(source, node.iter)}`, dan blok di bawahnya diulang untuk tiap elemen.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 118 (`return (f"Perulangan for: variabel `{ast.unparse(node.tar...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 120:
Kode:     if isinstance(node, ast.While):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.While)` bernilai True.

Line 121:
Kode:         return f"Perulangan while: blok di bawahnya diulang selama `{segment(source, node.test)}` bernilai True."
Penjelasan: Mengembalikan hasil ekspresi `f"Perulangan while: blok di bawahnya diulang selama `{segment(source, node.test)}` bernilai True."` kepada pemanggil fungsi.

Line 122:
Kode:     if isinstance(node, ast.Try):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Try)` bernilai True.

Line 123:
Kode:         return "Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except."
Penjelasan: Mengembalikan hasil ekspresi `"Awal blok try: kode di bawahnya dijalankan dan kesalahan yang mungkin muncul ditangkap oleh blok except."` kepada pemanggil fungsi.

Line 124:
Kode:     if isinstance(node, ast.With):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.With)` bernilai True.

Line 125:
Kode:         items = ", ".join(ast.unparse(i) for i in node.items)
Penjelasan: Menetapkan variabel `items` dengan nilai `", ".join(ast.unparse(i) for i in node.items)`.

Line 126:
Kode:         return f"Blok with: membuka konteks `{items}` dan menutupnya otomatis setelah blok selesai."
Penjelasan: Mengembalikan hasil ekspresi `f"Blok with: membuka konteks `{items}` dan menutupnya otomatis setelah blok selesai."` kepada pemanggil fungsi.

Line 127:
Kode:     if isinstance(node, ast.Raise):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Raise)` bernilai True.

Line 128:
Kode:         return f"Melempar exception `{segment(source, node.exc)}` untuk melaporkan kondisi tidak valid."
Penjelasan: Mengembalikan hasil ekspresi `f"Melempar exception `{segment(source, node.exc)}` untuk melaporkan kondisi tidak valid."` kepada pemanggil fungsi.

Line 129:
Kode:     if isinstance(node, ast.Assert):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Assert)` bernilai True.

Line 130:
Kode:         return f"Memastikan kondisi `{segment(source, node.test)}` benar."
Penjelasan: Mengembalikan hasil ekspresi `f"Memastikan kondisi `{segment(source, node.test)}` benar."` kepada pemanggil fungsi.

Line 131:
Kode:     if isinstance(node, ast.Pass):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Pass)` bernilai True.

Line 132:
Kode:         return "Pernyataan kosong; tidak melakukan apa pun."
Penjelasan: Mengembalikan hasil ekspresi `"Pernyataan kosong; tidak melakukan apa pun."` kepada pemanggil fungsi.

Line 133:
Kode:     if isinstance(node, ast.Break):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Break)` bernilai True.

Line 134:
Kode:         return "Menghentikan perulangan terdekat."
Penjelasan: Mengembalikan hasil ekspresi `"Menghentikan perulangan terdekat."` kepada pemanggil fungsi.

Line 135:
Kode:     if isinstance(node, ast.Continue):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Continue)` bernilai True.

Line 136:
Kode:         return "Melanjutkan ke iterasi berikutnya pada perulangan terdekat."
Penjelasan: Mengembalikan hasil ekspresi `"Melanjutkan ke iterasi berikutnya pada perulangan terdekat."` kepada pemanggil fungsi.

Line 137:
Kode:     if isinstance(node, ast.Expr):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, ast.Expr)` bernilai True.

Line 138:
Kode:         if isinstance(node.value, ast.Call):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node.value, ast.Call)` bernilai True.

Line 139:
Kode:             return f"Memanggil `{segment(source, node.value)}` (hasilnya tidak disimpan; yang penting efeknya)."
Penjelasan: Mengembalikan hasil ekspresi `f"Memanggil `{segment(source, node.value)}` (hasilnya tidak disimpan; yang penting efeknya)."` kepada pemanggil fungsi.

Line 140:
Kode:         return f"Ekspresi `{segment(source, node.value)}`."
Penjelasan: Mengembalikan hasil ekspresi `f"Ekspresi `{segment(source, node.value)}`."` kepada pemanggil fungsi.

Line 141:
Kode:     return f"Pernyataan `{short(text.strip())}`."
Penjelasan: Mengembalikan hasil ekspresi `f"Pernyataan `{short(text.strip())}`."` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `describe_statement`, baris 84-141): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Penjelasan satu pernyataan berdasarkan jenis node AST-nya.

Line 142:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 143:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 144:
Kode: def analyse(source: str) -> Tuple[Dict[int, ast.stmt], Dict[int, str], Dict[int, ast.AST], Set[int], List[ast.AST]]:
Penjelasan: Mendefinisikan fungsi `analyse` dengan parameter: source: str dan tipe kembalian `Tuple[Dict[int, ast.stmt], Dict[int, str], Dict[int, ast.AST], Set[int], List[ast.AST]]`. Tujuan: Membangun peta baris -> node, docstring, dan daftar blok fungsi/class dari AST.

Line 145:
Kode:     """Membangun peta baris -> node, docstring, dan daftar blok fungsi/class dari AST."""
Penjelasan: Bagian docstring `analyse`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 146:
Kode:     tree = ast.parse(source)
Penjelasan: Menetapkan variabel `tree` dengan nilai `ast.parse(source)`.

Line 147:
Kode:     starts: Dict[int, ast.stmt] = {}
Penjelasan: Mendeklarasikan variabel `starts` bertipe `Dict[int, ast.stmt]` dengan nilai awal `{}`.

Line 148:
Kode:     docstring_lines: Dict[int, str] = {}
Penjelasan: Mendeklarasikan variabel `docstring_lines` bertipe `Dict[int, str]` dengan nilai awal `{}`.

Line 149:
Kode:     simple_spans: List[ast.stmt] = []
Penjelasan: Mendeklarasikan variabel `simple_spans` bertipe `List[ast.stmt]` dengan nilai awal `[]`.

Line 150:
Kode:     blocks: List[ast.AST] = []
Penjelasan: Mendeklarasikan variabel `blocks` bertipe `List[ast.AST]` dengan nilai awal `[]`.

Line 151:
Kode:     parents: Dict[ast.AST, ast.AST] = {}
Penjelasan: Mendeklarasikan variabel `parents` bertipe `Dict[ast.AST, ast.AST]` dengan nilai awal `{}`.

Line 152:
Kode:     for parent in ast.walk(tree):
Penjelasan: Perulangan for: variabel `parent` mengambil tiap elemen dari `ast.walk(tree)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 153:
Kode:         for child in ast.iter_child_nodes(parent):
Penjelasan: Perulangan for: variabel `child` mengambil tiap elemen dari `ast.iter_child_nodes(parent)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 154:
Kode:             parents[child] = parent
Penjelasan: Menetapkan variabel `parents[child]` dengan nilai `parent`.

Line 155:
Kode:     for node in ast.walk(tree):
Penjelasan: Perulangan for: variabel `node` mengambil tiap elemen dari `ast.walk(tree)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 156:
Kode:         if not isinstance(node, ast.stmt):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not isinstance(node, ast.stmt)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 157:
Kode:             continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 158:
Kode:         parent = parents.get(node)
Penjelasan: Menetapkan variabel `parent` dengan nilai `parents.get(node)`.

Line 159:
Kode:         is_doc = (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
Penjelasan: Menetapkan variabel `is_doc` dengan nilai `isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) a...`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 160:
Kode:                   and isinstance(node.value.value, str)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 159 (`is_doc = (isinstance(node, ast.Expr) and isinstance(node....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 161:
Kode:                   and isinstance(parent, (ast.Module, ast.FunctionDef, ast.ClassDef))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 159 (`is_doc = (isinstance(node, ast.Expr) and isinstance(node....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 162:
Kode:                   and parent.body and parent.body[0] is node)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 159 (`is_doc = (isinstance(node, ast.Expr) and isinstance(node....`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 163:
Kode:         if is_doc:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `is_doc` bernilai True.

Line 164:
Kode:             owner = "modul" if isinstance(parent, ast.Module) else f"`{parent.name}`"
Penjelasan: Menetapkan variabel `owner` dengan nilai `"modul" if isinstance(parent, ast.Module) else f"`{parent.name}`"`.

Line 165:
Kode:             for line in range(node.lineno, node.end_lineno + 1):
Penjelasan: Perulangan for: variabel `line` mengambil tiap elemen dari `range(node.lineno, node.end_lineno + 1)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 166:
Kode:                 docstring_lines[line] = owner
Penjelasan: Menetapkan variabel `docstring_lines[line]` dengan nilai `owner`.

Line 167:
Kode:             continue
Penjelasan: Melanjutkan ke iterasi berikutnya pada perulangan terdekat.

Line 168:
Kode:         starts.setdefault(node.lineno, node)
Penjelasan: Memanggil `starts.setdefault(node.lineno, node)` (hasilnya tidak disimpan; yang penting efeknya).

Line 169:
Kode:         if not isinstance(node, COMPOUND):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not isinstance(node, COMPOUND)` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 170:
Kode:             simple_spans.append(node)
Penjelasan: Memanggil `simple_spans.append(node)` (hasilnya tidak disimpan; yang penting efeknya).

Line 171:
Kode:         if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `isinstance(node, (ast.FunctionDef, ast.ClassDef))` bernilai True.

Line 172:
Kode:             blocks.append(node)
Penjelasan: Memanggil `blocks.append(node)` (hasilnya tidak disimpan; yang penting efeknya).

Line 173:
Kode:     return starts, docstring_lines, parents, set(), blocks + simple_spans
Penjelasan: Mengembalikan hasil ekspresi `starts, docstring_lines, parents, set(), blocks + simple_spans` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `analyse`, baris 144-173): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membangun peta baris -> node, docstring, dan daftar blok fungsi/class dari AST.

Line 174:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 175:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 176:
Kode: def explain_file(relative: str) -> List[str]:
Penjelasan: Mendefinisikan fungsi `explain_file` dengan parameter: relative: str dan tipe kembalian `List[str]`. Tujuan: Membuat seluruh entri penjelasan untuk satu file Python.

Line 177:
Kode:     """Membuat seluruh entri penjelasan untuk satu file Python."""
Penjelasan: Bagian docstring `explain_file`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 178:
Kode:     path = ROOT / relative
Penjelasan: Menetapkan variabel `path` dengan nilai `ROOT / relative`.

Line 179:
Kode:     source = path.read_text(encoding="utf-8")
Penjelasan: Menetapkan variabel `source` dengan nilai `path.read_text(encoding="utf-8")`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 180:
Kode:     lines = source.splitlines()
Penjelasan: Menetapkan variabel `lines` dengan nilai `source.splitlines()`.

Line 181:
Kode:     out = [f"File: {relative}", ""]
Penjelasan: Menetapkan variabel `out` dengan nilai `[f"File: {relative}", ""]`.

Line 182:
Kode:     if not lines:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not lines` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 183:
Kode:         out += ["(File kosong: sengaja kosong agar folder `tests` dikenali sebagai package.)", ""]
Penjelasan: Memperbarui `out` dengan operasi `Add` terhadap `["(File kosong: sengaja kosong agar folder `tests` dikenali sebagai package.)", ""]`.

Line 184:
Kode:         return out
Penjelasan: Mengembalikan hasil ekspresi `out` kepada pemanggil fungsi.

Line 185:
Kode:     tree = ast.parse(source)
Penjelasan: Menetapkan variabel `tree` dengan nilai `ast.parse(source)`.

Line 186:
Kode:     starts, docstring_lines, parents, _, extra = analyse(source)
Penjelasan: Menetapkan variabel `(starts, docstring_lines, parents, _, extra)` dengan nilai `analyse(source)`.

Line 187:
Kode:     simple = [n for n in extra if not isinstance(n, (ast.FunctionDef, ast.ClassDef))]
Penjelasan: Menetapkan variabel `simple` dengan nilai `[n for n in extra if not isinstance(n, (ast.FunctionDef, ast.ClassDef))]`. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 188:
Kode:     block_ends = {n.end_lineno: n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
Penjelasan: Menetapkan variabel `block_ends` dengan nilai `{n.end_lineno: n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}`.

Line 189:
Kode:     for number, raw in enumerate(lines, 1):
Penjelasan: Perulangan for: variabel `(number, raw)` mengambil tiap elemen dari `enumerate(lines, 1)`, dan blok di bawahnya diulang untuk tiap elemen.

Line 190:
Kode:         text = raw.rstrip()
Penjelasan: Menetapkan variabel `text` dengan nilai `raw.rstrip()`.

Line 191:
Kode:         stripped = text.strip()
Penjelasan: Menetapkan variabel `stripped` dengan nilai `text.strip()`.

Line 192:
Kode:         if not stripped:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `not stripped` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 193:
Kode:             note = "Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi."
Penjelasan: Menetapkan variabel `note` dengan nilai `"Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi."`.

Line 194:
Kode:         elif number in docstring_lines:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `number in docstring_lines` bernilai True.

Line 195:
Kode:             note = (f"Bagian docstring {docstring_lines[number]}: dokumentasi (bukan logika program) "
Penjelasan: Menetapkan variabel `note` dengan nilai `f"Bagian docstring {docstring_lines[number]}: dokumentasi (bukan logika program) " "yang menjelaskan tujuan...`.

Line 196:
Kode:                     "yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 195 (`note = (f"Bagian docstring {docstring_lines[number]}: dok...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 197:
Kode:         elif stripped.startswith("#"):
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `stripped.startswith("#")` bernilai True.

Line 198:
Kode:             note = "Komentar: penjelasan untuk pembaca, tidak dieksekusi Python."
Penjelasan: Menetapkan variabel `note` dengan nilai `"Komentar: penjelasan untuk pembaca, tidak dieksekusi Python."`.

Line 199:
Kode:         elif number in starts:
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `number in starts` bernilai True.

Line 200:
Kode:             node = starts[number]
Penjelasan: Menetapkan variabel `node` dengan nilai `starts[number]`.

Line 201:
Kode:             parent = parents.get(node)
Penjelasan: Menetapkan variabel `parent` dengan nilai `parents.get(node)`.

Line 202:
Kode:             note = describe_statement(node, source, text, isinstance(parent, ast.ClassDef),
Penjelasan: Menetapkan variabel `note` dengan nilai `describe_statement(node, source, text, isinstance(parent, ast.ClassDef), isinstance(parent, ast.Module))`.

Line 203:
Kode:                                       isinstance(parent, ast.Module))
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 202 (`note = describe_statement(node, source, text, isinstance(...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 204:
Kode:             extra_note = "" if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else extra_notes(text)
Penjelasan: Menetapkan variabel `extra_note` dengan nilai `"" if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else extra_notes(text)`.

Line 205:
Kode:             if extra_note:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `extra_note` bernilai True.

Line 206:
Kode:                 note += " " + extra_note
Penjelasan: Memperbarui `note` dengan operasi `Add` terhadap `" " + extra_note`.

Line 207:
Kode:         elif stripped.startswith("@"):
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `stripped.startswith("@")` bernilai True.

Line 208:
Kode:             note = f"Dekorator `{stripped}`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass)."
Penjelasan: Menetapkan variabel `note` dengan nilai `f"Dekorator `{stripped}`: memodifikasi class/fungsi di bawahnya (mis. membuat dataclass)."`.

Line 209:
Kode:         elif stripped.startswith("else:"):
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `stripped.startswith("else:")` bernilai True.

Line 210:
Kode:             note = "Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi."
Penjelasan: Menetapkan variabel `note` dengan nilai `"Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi."`.

Line 211:
Kode:         elif stripped.startswith("except"):
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `stripped.startswith("except")` bernilai True.

Line 212:
Kode:             note = (f"Penangkap kesalahan `{short(stripped)}`: dijalankan bila blok try melempar exception "
Penjelasan: Menetapkan variabel `note` dengan nilai `f"Penangkap kesalahan `{short(stripped)}`: dijalankan bila blok try melempar exception " "yang sesuai, sehi...`.

Line 213:
Kode:                     "yang sesuai, sehingga program tidak berhenti mendadak.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 212 (`note = (f"Penangkap kesalahan `{short(stripped)}`: dijala...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 214:
Kode:         elif stripped.startswith("finally"):
Penjelasan: Percabangan alternatif (elif): blok di bawahnya hanya dijalankan jika kondisi `stripped.startswith("finally")` bernilai True.

Line 215:
Kode:             note = "Blok finally: selalu dijalankan setelah try/except."
Penjelasan: Menetapkan variabel `note` dengan nilai `"Blok finally: selalu dijalankan setelah try/except."`.

Line 216:
Kode:         else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 217:
Kode:             owner = next((n for n in simple if n.lineno < number <= n.end_lineno), None)
Penjelasan: Menetapkan variabel `owner` dengan nilai `next((n for n in simple if n.lineno < number <= n.end_lineno), None)`.

Line 218:
Kode:             if owner is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `owner is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 219:
Kode:                 note = (f"Lanjutan dari pernyataan yang dimulai pada baris {owner.lineno} "
Penjelasan: Menetapkan variabel `note` dengan nilai `f"Lanjutan dari pernyataan yang dimulai pada baris {owner.lineno} " f"(`{short(lines[owner.lineno - 1].stri...`.

Line 220:
Kode:                         f"(`{short(lines[owner.lineno - 1].strip(), 60)}`): bagian ini adalah elemen/argumen/"
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 219 (`note = (f"Lanjutan dari pernyataan yang dimulai pada bari...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 221:
Kode:                         "ekspresi yang memperpanjang pernyataan tersebut.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 219 (`note = (f"Lanjutan dari pernyataan yang dimulai pada bari...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 222:
Kode:                 extra_note = extra_notes(text)
Penjelasan: Menetapkan variabel `extra_note` dengan nilai `extra_notes(text)`.

Line 223:
Kode:                 if extra_note:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `extra_note` bernilai True.

Line 224:
Kode:                     note += " " + extra_note
Penjelasan: Memperbarui `note` dengan operasi `Add` terhadap `" " + extra_note`.

Line 225:
Kode:             else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 226:
Kode:                 header = next((n for n in ast.walk(tree) if isinstance(n, COMPOUND)
Penjelasan: Menetapkan variabel `header` dengan nilai `next((n for n in ast.walk(tree) if isinstance(n, COMPOUND) and n.lineno < number < n.body[0].lineno), None)`.

Line 227:
Kode:                                and n.lineno < number < n.body[0].lineno), None)
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 226 (`header = next((n for n in ast.walk(tree) if isinstance(n,...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 228:
Kode:                 if header is not None:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `header is not None` bernilai True. Ekspresi Boolean: memakai operator Python and/or/not (padanan AND/OR/NOT).

Line 229:
Kode:                     note = (f"Lanjutan header yang dimulai pada baris {header.lineno}: "
Penjelasan: Menetapkan variabel `note` dengan nilai `f"Lanjutan header yang dimulai pada baris {header.lineno}: " "bagian parameter/kondisi yang ditulis lebih d...`.

Line 230:
Kode:                             "bagian parameter/kondisi yang ditulis lebih dari satu baris.")
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 229 (`note = (f"Lanjutan header yang dimulai pada baris {header...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 231:
Kode:                 else:
Penjelasan: Cabang else: dijalankan bila semua kondisi if/elif/for di atasnya tidak terpenuhi.

Line 232:
Kode:                     note = "Lanjutan dari pernyataan di atasnya."
Penjelasan: Menetapkan variabel `note` dengan nilai `"Lanjutan dari pernyataan di atasnya."`.

Line 233:
Kode:         out += [f"Line {number}:", f"Kode: {text}", f"Penjelasan: {note}", ""]
Penjelasan: Memperbarui `out` dengan operasi `Add` terhadap `[f"Line {number}:", f"Kode: {text}", f"Penjelasan: {note}", ""]`.

Line 234:
Kode:         if number in block_ends:
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `number in block_ends` bernilai True.

Line 235:
Kode:             block = block_ends[number]
Penjelasan: Menetapkan variabel `block` dengan nilai `block_ends[number]`.

Line 236:
Kode:             kind = "class" if isinstance(block, ast.ClassDef) else "fungsi"
Penjelasan: Menetapkan variabel `kind` dengan nilai `"class" if isinstance(block, ast.ClassDef) else "fungsi"`.

Line 237:
Kode:             purpose = first_sentence(ast.get_docstring(block))
Penjelasan: Menetapkan variabel `purpose` dengan nilai `first_sentence(ast.get_docstring(block))`.

Line 238:
Kode:             out += [(f"Hubungan antarbaris ({kind} `{block.name}`, baris {block.lineno}-{block.end_lineno}): "
Penjelasan: Memperbarui `out` dengan operasi `Add` terhadap `[(f"Hubungan antarbaris ({kind} `{block.name}`, baris {block.lineno}-{block.end_lineno}): " f"baris pertama...`.

Line 239:
Kode:                      f"baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan "
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 238 (`out += [(f"Hubungan antarbaris ({kind} `{block.name}`, ba...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 240:
Kode:                      f"dari atas ke bawah, lalu return/raise menentukan keluaran."
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 238 (`out += [(f"Hubungan antarbaris ({kind} `{block.name}`, ba...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 241:
Kode:                      + (f" Tujuan blok: {purpose}" if purpose else "")), ""]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 238 (`out += [(f"Hubungan antarbaris ({kind} `{block.name}`, ba...`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 242:
Kode:     return out
Penjelasan: Mengembalikan hasil ekspresi `out` kepada pemanggil fungsi.

Hubungan antarbaris (fungsi `explain_file`, baris 176-242): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Membuat seluruh entri penjelasan untuk satu file Python.

Line 243:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 244:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 245:
Kode: def main() -> None:
Penjelasan: Mendefinisikan fungsi `main` dengan parameter: (tanpa parameter) dan tipe kembalian `None`. Tujuan: Menyusun seluruh panduan dan menulisnya ke docs/LINE_BY_LINE_GUIDE.md.

Line 246:
Kode:     """Menyusun seluruh panduan dan menulisnya ke docs/LINE_BY_LINE_GUIDE.md."""
Penjelasan: Bagian docstring `main`: dokumentasi (bukan logika program) yang menjelaskan tujuan, parameter, nilai kembalian, atau rumus.

Line 247:
Kode:     parts = [
Penjelasan: Menetapkan variabel `parts` dengan nilai `[ "# Line-by-Line Guide", "", "Panduan ini dibuat OTOMATIS oleh `tools/generate_line_guide.py` dari source ...`.

Line 248:
Kode:         "# Line-by-Line Guide", "",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 249:
Kode:         "Panduan ini dibuat OTOMATIS oleh `tools/generate_line_guide.py` dari source code final, sehingga",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 250:
Kode:         "nomor baris selalu cocok. **Jalankan ulang generator setiap kali source code berubah.**", "",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 251:
Kode:         "Cara membaca: setiap entri berisi nomor baris, kode asli, dan penjelasan. Penjelasan disusun dari",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 252:
Kode:         "struktur program (AST): jenis pernyataan, nama variabel/fungsi, parameter, ekspresi, serta tujuan",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 253:
Kode:         "fungsi yang diambil dari docstring-nya. Setelah setiap fungsi/class ada paragraf *Hubungan antarbaris*.", "",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 254:
Kode:         "Perintah: `python tools/generate_line_guide.py`", "",
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 255:
Kode:     ]
Penjelasan: Lanjutan dari pernyataan yang dimulai pada baris 247 (`parts = [`): bagian ini adalah elemen/argumen/ekspresi yang memperpanjang pernyataan tersebut.

Line 256:
Kode:     for relative in SOURCE_FILES:
Penjelasan: Perulangan for: variabel `relative` mengambil tiap elemen dari `SOURCE_FILES`, dan blok di bawahnya diulang untuk tiap elemen.

Line 257:
Kode:         parts += [f"## {relative}", "", FENCE + "text"]
Penjelasan: Memperbarui `parts` dengan operasi `Add` terhadap `[f"## {relative}", "", FENCE + "text"]`.

Line 258:
Kode:         parts += explain_file(relative)
Penjelasan: Memperbarui `parts` dengan operasi `Add` terhadap `explain_file(relative)`.

Line 259:
Kode:         parts += [FENCE, ""]
Penjelasan: Memperbarui `parts` dengan operasi `Add` terhadap `[FENCE, ""]`.

Line 260:
Kode:     OUTPUT.write_text("\n".join(parts), encoding="utf-8")
Penjelasan: Memanggil `OUTPUT.write_text("\n".join(parts), encoding="utf-8")` (hasilnya tidak disimpan; yang penting efeknya). File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 261:
Kode:     total = sum(len((ROOT / f).read_text(encoding="utf-8").splitlines()) for f in SOURCE_FILES)
Penjelasan: Menetapkan variabel `total` dengan nilai `sum(len((ROOT / f).read_text(encoding="utf-8").splitlines()) for f in SOURCE_FILES)`. File handling: membaca/menulis/menyiapkan file data (JSON atau CSV).

Line 262:
Kode:     print(f"Ditulis: {OUTPUT} ({total} baris kode dijelaskan)")
Penjelasan: Memanggil `print(f"Ditulis: {OUTPUT} ({total} baris kode dijelaskan)")` (hasilnya tidak disimpan; yang penting efeknya).

Hubungan antarbaris (fungsi `main`, baris 245-262): baris pertama menetapkan nama dan parameter, baris-baris badan dijalankan berurutan dari atas ke bawah, lalu return/raise menentukan keluaran. Tujuan blok: Menyusun seluruh panduan dan menulisnya ke docs/LINE_BY_LINE_GUIDE.md.

Line 263:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 264:
Kode: 
Penjelasan: Baris kosong: pemisah visual antarbagian agar kode mudah dibaca; tidak menjalankan instruksi.

Line 265:
Kode: if __name__ == "__main__":
Penjelasan: Percabangan (if): blok di bawahnya hanya dijalankan jika kondisi `__name__ == "__main__"` bernilai True.

Line 266:
Kode:     main()
Penjelasan: Memanggil `main()` (hasilnya tidak disimpan; yang penting efeknya).

~~~~
