UTS – Kecerdasan Buatan



Nama: Adhi Prasetyo

NIM: 32602400071

Kelas Mitra 2024/2025



Repository ini berisi implementasi tiga materi utama dalam Kecerdasan Buatan: Blind Search, Heuristic Search, dan Fuzzy Logic. Semua contoh dibuat menggunakan Python.



Struktur Folder:



blind\_search/

&nbsp;   bfs.py

&nbsp;   dfs.py



heuristic\_search/

&nbsp;   greedy\_bfs.py



fuzzy\_tip/

&nbsp;   fuzzy\_tip.py



1\. **Blind Search**

✔ BFS (Breadth-First Search)



Implementasi pencarian level-by-level menggunakan queue.



✔ DFS (Depth-First Search)



Implementasi pencarian terdalam menggunakan stack (rekursif).



2\. **Heuristic Search**

✔ Greedy Best First Search



Menggunakan heuristic function untuk memilih node yang paling dekat dengan tujuan.



3\. **Fuzzy Logic – Tip Recommendation**



Sistem fuzzy untuk menentukan persentase tip berdasarkan:



Food Quality (0–10)



Service Quality (0–10)



Fuzzy Sets



Food: Bad, Good



Service: Poor, Excellent



Tip: Low, High



Aturan Fuzzy



IF Service is Poor OR Food is Bad → Tip is Low



IF Service is Excellent AND Food is Good → Tip is High



Hasil Perhitungan



Input:



Food = 7



Service = 3



Output:



Tip = 5.00%



Kode lengkap terdapat pada fuzzy\_tip/fuzzy\_tip.py.



▶ Cara Menjalankan



Gunakan Python:



python blind\_search/bfs.py

python blind\_search/dfs.py

python heuristic\_search/greedy\_bfs.py

python fuzzy\_tip/fuzzy\_tip.py

