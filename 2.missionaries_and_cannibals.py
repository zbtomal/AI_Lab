from collections import deque

class MissionariesCannibals:
    def __init__(self):
        self.start = (3, 3, 'L', 0, 0)  # (M_left, C_left, Boat, M_right, C_right)
        self.goal = (0, 0, 'R', 3, 3)
        self.moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]  # possible boat moves

    def is_valid(self, state):
        M_left, C_left, _, M_right, C_right = state
        # No negative values
        if min(M_left, C_left, M_right, C_right) < 0:
            return False
        # Missionaries >= Cannibals on each side (unless missionaries=0)
        if (M_left > 0 and M_left < C_left):
            return False
        if (M_right > 0 and M_right < C_right):
            return False
        return True

    def get_successors(self, state):
        successors = []
        M_left, C_left, boat, M_right, C_right = state
        for m, c in self.moves:
            if boat == 'L':
                new_state = (M_left - m, C_left - c, 'R', M_right + m, C_right + c)
            else:
                new_state = (M_left + m, C_left + c, 'L', M_right - m, C_right - c)
            if self.is_valid(new_state):
                successors.append(new_state)
        return successors

    # Breadth-First Search
    def bfs(self):
        queue = deque([(self.start, [self.start])])
        visited = set()
        while queue:
            state, path = queue.popleft()
            if state == self.goal:
                return path
            if state not in visited:
                visited.add(state)
                for succ in self.get_successors(state):
                    queue.append((succ, path + [succ]))
        return None

    # Depth-First Search
    def dfs(self):
        stack = [(self.start, [self.start])]
        visited = set()
        while stack:
            state, path = stack.pop()
            if state == self.goal:
                return path
            if state not in visited:
                visited.add(state)
                for succ in self.get_successors(state):
                    stack.append((succ, path + [succ]))
        return None

    # Depth-Limited Search
    def dls(self, limit=20):
        def recursive_dls(state, path, depth):
            if state == self.goal:
                return path
            if depth == 0:
                return None
            for succ in self.get_successors(state):
                if succ not in path:
                    result = recursive_dls(succ, path + [succ], depth - 1)
                    if result:
                        return result
            return None

        return recursive_dls(self.start, [self.start], limit)

    # Iterative Deepening Search
    def ids(self, max_depth=50):
        for depth in range(max_depth + 1):
            result = self.dls(limit=depth)
            if result:
                return result
        return None


if __name__ == "__main__":
    problem = MissionariesCannibals()

    print("BFS Solution:", problem.bfs())
    print("DFS Solution:", problem.dfs())
    print("DLS Solution (limit=20):", problem.dls(limit=20))
    print("IDS Solution (max_depth=50):", problem.ids(max_depth=50))