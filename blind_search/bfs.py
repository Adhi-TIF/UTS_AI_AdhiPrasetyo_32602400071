# BFS Implementation for UTS AI
# Adhi Prasetyo - 32602400071

from collections import deque

def bfs(graph, start, goal):
    visited = set()
    queue = deque([[start]])  # queue berisi path, bukan node saja

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node in visited:
            continue

        visited.add(node)

        # Jika goal ditemukan, kembalikan path
        if node == goal:
            return path

        # Masukkan tetangga node ke queue
        for neighbor in graph.get(node, []):
            new_path = list(path)
            new_path.append(neighbor)
            queue.append(new_path)

    return None


if __name__ == "__main__":
    # Contoh graph sederhana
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

    result = bfs(graph, start, goal)

    print("Graph:", graph)
    print(f"Start: {start}")
    print(f"Goal: {goal}")
    print("Hasil BFS:", result)
