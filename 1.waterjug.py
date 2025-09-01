from collections import deque

# State represented as (x, y) where x = water in Jug X, y = water in Jug Y
class WaterJugProblem:
    def __init__(self, capacity_x, capacity_y, goal):
        self.capacity_x = capacity_x
        self.capacity_y = capacity_y
        self.goal = goal

    def is_goal(self, state):
        return state[0] == self.goal or state[1] == self.goal

    def get_successors(self, state):
        x, y = state
        successors = []

        # Fill Jug X
        successors.append((self.capacity_x, y))
        # Fill Jug Y
        successors.append((x, self.capacity_y))
        # Empty Jug X
        successors.append((0, y))
        # Empty Jug Y
        successors.append((x, 0))
        # Pour X -> Y
        transfer = min(x, self.capacity_y - y)
        successors.append((x - transfer, y + transfer))
        # Pour Y -> X
        transfer = min(y, self.capacity_x - x)
        successors.append((x + transfer, y - transfer))

        return successors

    # Breadth-First Search
    def bfs(self, start=(0,0)):
        visited = set()
        queue = deque([(start, [start])])

        while queue:
            state, path = queue.popleft()
            if self.is_goal(state):
                return path
            if state not in visited:
                visited.add(state)
                for succ in self.get_successors(state):
                    queue.append((succ, path + [succ]))
        return None

    # Depth-First Search
    def dfs(self, start=(0,0)):
        visited = set()
        stack = [(start, [start])]

        while stack:
            state, path = stack.pop()
            if self.is_goal(state):
                return path
            if state not in visited:
                visited.add(state)
                for succ in self.get_successors(state):
                    stack.append((succ, path + [succ]))
        return None

    # Depth-Limited Search
    def dls(self, start=(0,0), limit=5):
        def recursive_dls(state, path, depth):
            if self.is_goal(state):
                return path
            if depth == 0:
                return None
            for succ in self.get_successors(state):
                if succ not in path:  # avoid cycles
                    result = recursive_dls(succ, path + [succ], depth - 1)
                    if result:
                        return result
            return None

        return recursive_dls(start, [start], limit)

    # Iterative Deepening Search
    def ids(self, start=(0,0), max_depth=10):
        for depth in range(max_depth + 1):
            result = self.dls(start, depth)
            if result:
                return result
        return None


if __name__ == "__main__":
    problem = WaterJugProblem(4, 3, 2)  # 4L jug, 3L jug, goal = 2L

    print("BFS Solution:", problem.bfs())
    print("DFS Solution:", problem.dfs())
    print("DLS Solution (limit=5):", problem.dls(limit=5))
    print("IDS Solution (max_depth=10):", problem.ids(max_depth=10))
