import sys

def format_kotak(k):
    return f"{k['ID_Kotak']}({k['Kalori']})"

class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, kotak):
        self.items.append(kotak)
        print(f"{kotak['ID_Kotak']} masuk antrean.")

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insertLast(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def display(self, prefix, direction="forward"):
        if self.head is None:
            print(f"{prefix}: ")
            return
        
        current = self.head if direction == "forward" else self.tail
        result = []
        while current:
            result.append(format_kotak(current.data))
            current = current.next if direction == "forward" else current.prev
        
        sep = " <-> "
        print(f"{prefix}: {sep.join(result) if result else ''}")

    def get_display_string(self, direction="forward"):
        if self.head is None: return ""
        current = self.head if direction == "forward" else self.tail
        result = []
        while current:
            result.append(format_kotak(current.data))
            current = current.next if direction == "forward" else current.prev
        return " <-> ".join(result)

    def sortByCalories(self):
        if self.head is None:
            return
        
        changed = True
        while changed:
            changed = False
            current = self.head
            while current.next:
                if current.data['Kalori'] > current.next.data['Kalori']:
                    # Token data
                    current.data, current.next.data = current.next.data, current.data
                    changed = True
                current = current.next

class Stack:
    def __init__(self):
        self.items = []

    def push(self, data):
        self.items.append(data)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def pop_bottom(self):
        """Khusus untuk Fase 5: Ambil dari dasar stack."""
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def __str__(self):
        # Tampilkan dari terluar (top) ke terdalam (bottom)
        return ", ".join(format_kotak(item) for item in reversed(self.items))

if __name__ == "__main__":
    q = Queue()

    total_data_input = input("Banyak data awal yang ingin dimasukkan: ").strip()
    total_data = int(total_data_input) 
    data_pesanan = []
    for i in range(total_data):
        data_input = input()
        id_k, sekolah, menu, kalori = data_input.split()
        data_pesanan.append({
            "ID_Kotak": id_k,
            "Nama_Sekolah": sekolah,
            "Menu_Utama": menu,
            "Kalori": int(kalori)
        })  

    line_q = input("Banyak perintah: ").strip()
    Q = int(line_q) 

    perintah = []
    for _ in range(Q):
        perintah.append(input().strip())
    
    print("=== FASE 1: Antrean Dapur ===")
    antrean_dapur = Queue()
    for kotak in data_pesanan:
        antrean_dapur.enqueue(kotak) 
    print("Semua pesanan diproses ke meja inspeksi.\n")
    
    meja_inspeksi= DoublyLinkedList()
    while not antrean_dapur.is_empty():
        meja_inspeksi.insertLast(antrean_dapur.dequeue())

    print("=== FASE 2: Meja Inspeksi ===")
    print(f"Maju : {meja_inspeksi.get_display_string('forward')}")
    print(f"Mundur : {meja_inspeksi.get_display_string('backward')}\n")

    print("=== FASE 3: Pengurutan Kalori ===")
    meja_inspeksi.sortByCalories()
    print(f"Maju: {meja_inspeksi.get_display_string('forward')}\n")

    print("=== FASE 4: Pemuatan Mobil Boks ===")
    mobil_bok = Stack()
    current=meja_inspeksi.tail
    while current :
        mobil_bok.push(current.data)
        current = current.prev    
    
    print(f"Isi Bagasi (Terluar ke Terdalam): {mobil_bok}\n")


    print("=== FASE 5: Pembagian di Sekolah ===")
    for cmd in perintah:
        if cmd == "NORMAL":
            kotak = mobil_bok.pop()
            if kotak:
                print(f"Bagikan {cmd}: {format_kotak(kotak)} keluar.")
        elif cmd == "KHUSUS":
            kotak = mobil_bok.pop_bottom()
            if kotak:
                print(f"Bagikan {cmd}: {format_kotak(kotak)} keluar.")
    
    print(f"Sisa di Bagasi: {mobil_bok}")