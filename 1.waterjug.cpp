#include <iostream>
#include <queue>
#include <set>
#include <vector>
using namespace std;

struct State {
    int x, y;
    vector<pair<int, int>> path;
    State(int x, int y, vector<pair<int, int>> path) : x(x), y(y), path(path) {}
};

class WaterJugProblem {
    int capacity_x, capacity_y, goal;
public:
    WaterJugProblem(int cx, int cy, int g) : capacity_x(cx), capacity_y(cy), goal(g) {}

    bool is_goal(pair<int, int> state) {
        return state.first == goal || state.second == goal;
    }

    vector<pair<int, int>> get_successors(pair<int, int> state) {
        int x = state.first, y = state.second;
        vector<pair<int, int>> successors;
        // Fill Jug X
        successors.push_back({capacity_x, y});
        // Fill Jug Y
        successors.push_back({x, capacity_y});
        // Empty Jug X
        successors.push_back({0, y});
        // Empty Jug Y
        successors.push_back({x, 0});
        // Pour X -> Y
        int transfer = min(x, capacity_y - y);
        successors.push_back({x - transfer, y + transfer});
        // Pour Y -> X
        transfer = min(y, capacity_x - x);
        successors.push_back({x + transfer, y - transfer});
        return successors;
    }

    vector<pair<int, int>> bfs(pair<int, int> start = {0, 0}) {
        set<pair<int, int>> visited;
        queue<State> q;
        q.push(State(start.first, start.second, {start}));
        while (!q.empty()) {
            State curr = q.front(); q.pop();
            pair<int, int> state = {curr.x, curr.y};
            if (is_goal(state)) return curr.path;
            if (visited.count(state)) continue;
            visited.insert(state);
            for (auto succ : get_successors(state)) {
                vector<pair<int, int>> new_path = curr.path;
                new_path.push_back(succ);
                q.push(State(succ.first, succ.second, new_path));
            }
        }
        return {};
    }
};

int main() {
    WaterJugProblem problem(4, 3, 2); // 4L jug, 3L jug, goal = 2L
    auto solution = problem.bfs();
    cout << "BFS Solution:" << endl;
    for (auto s : solution) {
        cout << "(" << s.first << ", " << s.second << ") ";
    }
    cout << endl;
    return 0;
}
