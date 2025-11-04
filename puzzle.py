#1b moi
#random
from queue import Queue
from graphviz import Digraph
import heapq
import random

class EightPuzzle:
  def __init__(self, state, action=None, parent=None, g=0, h=0):
    self.state = state
    self.id = str(self)
    self.action = action
    self.parent = parent
    self.g = g
    self.h = h
    self.f = self.g + self.h

  def __str__(self):
    str_state = ""
    for row in self.state:
        str_state += ''.join(str(num) if num != 0 else '_' for num in row) + "\n"
    return str_state.strip()

  def __eq__(self, other):
    return self.state == other.state

  def __lt__(self, other):
    return self.state < other.state

  def __hash__(self):
    return hash(str(self.state))

  def get_successors(self):
    successors = []
    actions = ['L', 'R', 'U', 'D']
    for action in actions:
        new_state = self.get_successor(action, self.state)
        if new_state is not None:
            successors.append(EightPuzzle(new_state, action=action, parent=self))
    return successors

  def get_successor(self, action, state):
    pi, pj = self.get_blank_pos(state)
    pi, pj = self.get_dest_pos(action, pi, pj)
    if 0 <= pi < 3 and 0 <= pj < 3:
      new_state = [row[:] for row in state]
      new_pi, new_pj = self.get_blank_pos(new_state)
      new_state[new_pi][new_pj], new_state[pi][pj] = new_state[pi][pj], new_state[new_pi][new_pj]
      return new_state
    return None

  def get_dest_pos(self, action, pi, pj):
    if action == 'L':
        pj += 1
    elif action == 'R':
        pj -= 1
    elif action == 'U':
        pi += 1
    elif action == 'D':
        pi -= 1
    return pi, pj

  def get_blank_pos(self, state):
    for i, row in enumerate(state):
        if 0 in row:
            return i, row.index(0)
    return None

  def get_id(self):
    return self.id

  def get_node_str(self):
    return str(self)

  def get_action(self):
    return self.action


  def calculate_heuristic(self, goal_state):
    #Manhattan distance heuristic
    # distance = 0
    # for i in range(3):
    #   for j in range(3):
    #       if self.state[i][j] != goal_state[i][j]:
    #           goal_i, goal_j = divmod(goal_state[i][j], 3)
    #           distance += abs(i - goal_i) + abs(j - goal_j)
    # return distance
    distance = 0
    for i in range(3):
        for j in range(3):
            if self.state[i][j] != goal_state[i][j]:
                for goal_i in range(3):
                    for goal_j in range(3):
                        if self.state[i][j] == goal_state[goal_i][goal_j]:
                            distance += abs(i - goal_i) + abs(j - goal_j)
    return distance

def BFS(start_state, goal_state) -> tuple:
  start_node = EightPuzzle(start_state)
  goal_node = EightPuzzle(goal_state)

  frontier = Queue()
  frontier.put(start_node)
  explored = set()
  explored.add(start_node)

  while not frontier.empty():
    current_node = frontier.get()
    if current_node == goal_node:
      return current_node, current_node.g

    for successor in current_node.get_successors():
      if successor not in explored:
        frontier.put(successor)
        explored.add(successor)
        successor.g = current_node.g + 1

  return None, 0


def AStart(start_state, goal_state) -> tuple:
  start_node = EightPuzzle(start_state)
  goal_node = EightPuzzle(goal_state)

  visited = list()
  expanded = set()
  heapq.heappush(visited, (start_node.f, start_node))

  while visited:
    _, current_node = heapq.heappop(visited)
    expanded.add(current_node)
    if current_node == goal_node:
      return current_node, current_node.g

    for successor in current_node.get_successors():
        successor.g = current_node.g + 1
        successor.h = successor.calculate_heuristic(goal_state)
        successor.f = successor.g + successor.h

        if successor not in expanded:
            heapq.heappush(visited, (successor.f, successor))
            expanded.add(successor)

  return None, 0

def extract_actions(goal_node):
  actions = []
  current_node = goal_node
  while current_node.parent is not None:
      actions.append(current_node.action)
      current_node = current_node.parent
  actions.reverse()
  return actions

def visualize_path(start_state, goal_state, al):
  if al == "BFS":
    goal_node, total_cost = BFS(start_state, goal_state)
  elif al == "A*":
    goal_node, total_cost = AStart(start_state, goal_state)
  if goal_node is None:
      print("No solution found.")
      return
  return extract_actions(goal_node)


goal_state = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 0]]


def generate_random_state():
    state = np.random.permutation(9).reshape(3,3)
    return state.tolist()

initial_states = [generate_random_state() for _ in range(5)]

def average_cost(algorithm, initial_states):
    total_cost = 0
    for start_state in initial_states:
        print(start_state)
        if algorithm == "BFS":
          goal_node, cost = BFS(start_state, goal_state)
        else:
          goal_node, cost = AStart(start_state, goal_state)
        if goal_node is not None:
          total_cost += cost
          actions = visualize_path(start_state, goal_state, algorithm)
          print(f"Actions to solve the puzzle using {algorithm}:", actions)
          print("Total cost:", total_cost)
        else:
          print(f"No solution found for the initial state using {algorithm}: {start_state}")
        print()
    return total_cost / len(initial_states)


average_cost_bfs = average_cost("BFS", initial_states)
print("Average cost for BFS:", average_cost_bfs)
print()
average_cost_astar = average_cost("A*", initial_states)
print("Average cost for A*:", average_cost_astar)
