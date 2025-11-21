# DFS Implementation for UTS AI
# Adhi Prasetyo - (isi NIM Anda)

def dfs(graph, start, goal):
    visited = set()
    stack = [[start]]  # stack berisi path, bukan node saja

    while stack:
        path = stack.pop()  # ambil path terakhir (LIFO)
        node = path[-1]

        if node in visited:
            continue

        visited.add(node)

        # Jika goal ditemukan
        if node == goal:
            return path

        # Tambahkan semua tetangga ke stack
        # Dibalik agar urutan pencarian konsisten (opsional)
        for neighbor in reversed(graph.get(node, [])):
            new_path = list(path)
            new_path.append(neighbor)
            stack.append(new_path)

    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["G"],
        "F": [],
        "G": []
    }

    start = "A"
    goal = "G"

    result = dfs(graph, start, goal)

    print("Graph:", graph)
    print(f"Start: {start}")
    print(f"Goal: {goal}")
    print("Hasil DFS:", result)
