# Greedy Best-First Search (GBFS) for UTS AI
# Adhi Prasetyo - (isi NIM Anda)

import heapq  # digunakan untuk priority queue (min-heap)

def greedy_bfs(graph, heuristics, start, goal):
    visited = set()
    priority_queue = []  # berisi (h(n), path)

    # mulai dengan path start saja
    heapq.heappush(priority_queue, (heuristics[start], [start]))

    while priority_queue:
        h, path = heapq.heappop(priority_queue)
        node = path[-1]

        if node in visited:
            continue

        visited.add(node)

        # jika goal ditemukan
        if node == goal:
            return path

        # tambahkan tetangga berdasarkan heuristic
        for neighbor in graph.get(node, []):
            new_path = list(path)
            new_path.append(neighbor)
            heapq.heappush(priority_queue, (heuristics[neighbor], new_path))

    return None


if __name__ == "__main__":
    # Graph contoh
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["G"],
        "F": [],
        "G": []
    }

    # Heuristic untuk tiap node (misal jarak ke goal)
    # Semakin kecil = semakin dekat ke goal
    heuristics = {
        "A": 6,
        "B": 4,
        "C": 5,
        "D": 7,
        "E": 2,
        "F": 6,
        "G": 0  # goal pasti 0
    }

    start = "A"
    goal = "G"

    result = greedy_bfs(graph, heuristics, start, goal)

    print("Graph:", graph)
    print("Heuristics:", heuristics)
    print(f"Start: {start}")
    print(f"Goal: {goal}")
    print("Hasil Greedy BFS:", result)
