class Node:
    """Node untuk merepresentasikan sebuah lagu"""
    def __init__(self, judul_lagu, artis):
        self.judul = judul_lagu
        self.artis = artis
        self.next = None  # pointer ke lagu berikutnya


class Playlist:
    """Linked List untuk mengelola daftar putar musik"""
    
    def __init__(self):
        self.head = None  # Node pertama (lagu pertama)
    
    # 1. Menambah lagu di akhir playlist
    def tambah_lagu(self, judul, artis):
        lagu_baru = Node(judul, artis)
        
        if self.head is None:
            self.head = lagu_baru
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = lagu_baru
        
        print(f"✓ Lagu '{judul}' - {artis} ditambahkan ke playlist")
    
    # 2. Menghapus lagu berdasarkan judul
    def hapus_lagu(self, judul):
        if self.head is None:
            print("✗ Playlist kosong!")
            return
        
        # Jika lagu yang dihapus adalah head
        if self.head.judul.lower() == judul.lower():
            self.head = self.head.next
            print(f"✓ Lagu '{judul}' dihapus dari playlist")
            return
        
        # Cari lagu yang akan dihapus
        current = self.head
        while current.next:
            if current.next.judul.lower() == judul.lower():
                current.next = current.next.next
                print(f"✓ Lagu '{judul}' dihapus dari playlist")
                return
            current = current.next
        
        print(f"✗ Lagu '{judul}' tidak ditemukan dalam playlist")
    
    # 3. Mengubah urutan lagu (memindahkan lagu ke posisi tertentu)
    def pindahkan_lagu(self, judul, posisi_baru):
        if self.head is None:
            print("✗ Playlist kosong!")
            return
        
        # Cari lagu yang akan dipindahkan dan hapus dari posisi lama
        prev = None
        current = self.head
        lagu_dipindah = None
        
        # Jika lagu yang dipindah adalah head
        if self.head.judul.lower() == judul.lower():
            lagu_dipindah = self.head
            self.head = self.head.next
        else:
            while current:
                if current.judul.lower() == judul.lower():
                    prev.next = current.next
                    lagu_dipindah = current
                    break
                prev = current
                current = current.next
        
        if lagu_dipindah is None:
            print(f"✗ Lagu '{judul}' tidak ditemukan")
            return
        
        # Sisipkan lagu ke posisi baru (1 = pertama, 2 = kedua, dst)
        if posisi_baru == 1:
            lagu_dipindah.next = self.head
            self.head = lagu_dipindah
        else:
            current = self.head
            for _ in range(posisi_baru - 2):
                if current is None:
                    break
                current = current.next
            
            if current is None:
                # Jika posisi melebihi panjang playlist, tambah di akhir
                current = self.head
                while current.next:
                    current = current.next
                current.next = lagu_dipindah
                lagu_dipindah.next = None
            else:
                lagu_dipindah.next = current.next
                current.next = lagu_dipindah
        
        print(f"✓ Lagu '{judul}' dipindahkan ke posisi ke-{posisi_baru}")
    
    # 4. Menampilkan semua lagu dalam playlist
    def tampilkan_playlist(self):
        if self.head is None:
            print("\n📭 Playlist kosong!\n")
            return
        
        print("\n" + "="*50)
        print("🎵 DAFTAR PUTAR MUSIK 🎵")
        print("="*50)
        
        current = self.head
        nomor = 1
        while current:
            print(f"{nomor}. {current.judul} - {current.artis}")
            current = current.next
            nomor += 1
        print("="*50 + "\n")


# ========== PROGRAM UTAMA (CONTOH PENGGUNAAN) ==========
if __name__ == "__main__":
    # Membuat playlist baru
    playlist_saya = Playlist()
    
    print("=== DEMO PLAYLIST DENGAN LINKED LIST ===\n")
    
    # Menambah lagu
    print("--- MENAMBAH LAGU ---")
    playlist_saya.tambah_lagu("Bohemian Rhapsody", "Queen")
    playlist_saya.tambah_lagu("Shape of You", "Ed Sheeran")
    playlist_saya.tambah_lagu("Blinding Lights", "The Weeknd")
    playlist_saya.tambah_lagu("Someone Like You", "Adele")
    
    # Menampilkan playlist
    playlist_saya.tampilkan_playlist()
    
    # Menghapus lagu
    print("--- MENGHAPUS LAGU ---")
    playlist_saya.hapus_lagu("Shape of You")
    playlist_saya.tampilkan_playlist()
    
    # Mengubah urutan lagu
    print("--- MENGUBAH URUTAN LAGU ---")
    playlist_saya.pindahkan_lagu("Someone Like You", 2)
    playlist_saya.tampilkan_playlist()
    
    # Menambah lagu lagi
    playlist_saya.tambah_lagu("Rolling in the Deep", "Adele")
    playlist_saya.tampilkan_playlist()
    
    # Menghapus lagu yang tidak ada
    print("--- COBA HAPUS LAGU YANG TIDAK ADA ---")
    playlist_saya.hapus_lagu("Lagu Fiktif")
    
    # Menampilkan akhir playlist
    playlist_saya.tampilkan_playlist()
