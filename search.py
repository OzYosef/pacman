# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""
import util

FIELD = 0
DIRECTION = 1
WEIGHT = 2

class node:
    def __init__(self, successor, parent):
        self.successor = successor
        self.parent = parent




class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """

    from util import Stack as st
    
    checked = []
    path = []
    nodes = st()

    checked.append(problem.getStartState())

    # checking if the end point is the starting point
    if problem.isGoalState(problem.getStartState()):
        return []

    # adding the childerns of the starting point
    for i in problem.getSuccessors(problem.getStartState()):
        nodes.push(node(i, None))

    current = nodes.pop()

    # searching the goal
    while not problem.isGoalState(current.successor[FIELD]):
        checked.append(current.successor[FIELD])
        
        # adding unchecked fields to stack
        for i in problem.getSuccessors(current.successor[FIELD]):
            if i[FIELD] not in checked:
                nodes.push(node(i, current))

        # preppering the next iteration
        current = nodes.pop()


    # restoring the path
    while current is not None:
        path.insert(0, current.successor[DIRECTION])
        current = current.parent
    
    return path
  
    
    
    util.raiseNotDefined()





def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    from util import Queue as que

    checked = []
    path = []
    nodes = que()
    


    checked.append(problem.getStartState())

    # checking if the end point is the starting point
    if problem.isGoalState(problem.getStartState()):
        return []

    # adding the childerns of the starting point
    for i in problem.getSuccessors(problem.getStartState()):
        nodes.push(node(i, None))
        checked.append(i[FIELD])

    current = nodes.pop()

    # searching the goal
    while not problem.isGoalState(current.successor[FIELD]):
        
        # adding unchecked fields to qeue
        for i in problem.getSuccessors(current.successor[FIELD]):
            if i[FIELD] not in checked:
                nodes.push(node(i, current))
                checked.append(i[FIELD])

        # preppering the next iteration
        current = nodes.pop()


    # restoring the path
    while current is not None:
        path.insert(0, current.successor[DIRECTION])
        current = current.parent
    
    return path


    util.raiseNotDefined()

def getPath(current):
    # restoring the path
    path = []
    while current is not None:
        path.insert(0, current.successor[DIRECTION])
        current = current.parent
    return path


def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    from util import PriorityQueue as priQue

    class nodeUCF:
        def __init__(self, successor, parent, weight):
            self.successor = successor
            self.parent = parent
            self.weight = weight

    checked = []
    nodes = priQue()
    bestScore = -1
    bestPath = []
    

    checked.append((problem.getStartState(), 0))

    # checking if the end point is the starting point
    if problem.isGoalState(problem.getStartState()):
        return []

    # adding the childerns of the starting point
    for i in problem.getSuccessors(problem.getStartState()):
        nodes.push(nodeUCF(i, None, i[WEIGHT]), i[WEIGHT])
        checked.append((i[FIELD], i[WEIGHT]))


    # searching the best path to the goal
    while not nodes.isEmpty():
        current = nodes.pop()

        # skipping the nodes that cost more then the best score found
        if bestScore != -1 and current.weight > bestScore:
            continue

        # check goal reached and update the best score & path
        if problem.isGoalState(current.successor[FIELD]):
             currentPath = getPath(current)
             if bestScore == -1 or problem.getCostOfActions(currentPath) < bestScore:
                bestScore = problem.getCostOfActions(currentPath)
                bestPath = getPath(current)
                continue
        
        # getting the next available steps
        for i in problem.getSuccessors(current.successor[FIELD]):
            tempNode = nodeUCF(i, current, 0 )
            cost = problem.getCostOfActions(getPath(tempNode)) + i[WEIGHT]
            tempNode.weight = cost

            # adding unchecked fields to qeue
            if all(item[0] != i[FIELD] for item in checked) :
                nodes.push(tempNode, cost)
                checked.append((i[FIELD], cost))

            else:
                # checking if a better path fount to a specific field
                for turnback in range(len(checked)):
                    if i[FIELD] == checked[turnback][FIELD] and cost < checked[turnback][1]:
                        nodes.push(tempNode, cost)
                        checked[turnback] = ((tempNode.successor, cost))


    return bestPath


    util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    
    from util import PriorityQueue as priQue
    # from util import Queue as priQue


    class nodeUCF:
        def __init__(self, successor, parent, weight):
            self.successor = successor
            self.parent = parent
            self.weight = weight

    explored = []                       # fields that we visit
    checked = []                        # fields that we found a path to but not nesseseraly visit yet
    gWeight = 0                         # the total weight been till the current node
    nodes = priQue()
    

    explored.append(problem.getStartState())

    # checking if the end point is the starting point
    if problem.isGoalState(problem.getStartState()):
        return []
    
    # adding the childerns of the starting point
    for i in problem.getSuccessors(problem.getStartState()):
        heuriWeight = heuristic(i[FIELD], problem) + i[WEIGHT]
        nodes.push(nodeUCF(i, None, i[WEIGHT]), heuriWeight)


    # searching the best path to the goal
    while not nodes.isEmpty():
        current = nodes.pop()
        gWeight = current.weight

        # Skipping the explored field
        if current.successor[FIELD] in explored:
            continue

        # mark the field as explored
        explored.append(current.successor[FIELD])

        # check goal reached
        if problem.isGoalState(current.successor[FIELD]):
             return getPath(current)
        
        # handeling next available stpes and use heuristic + gweight as a priority
        for i in problem.getSuccessors(current.successor[FIELD]):
            heuriWeight = heuristic(i[FIELD], problem) + i[WEIGHT] + gWeight
            tempNode = nodeUCF(i, current, gWeight + i[WEIGHT] )

            # pushing a node that not checked yet
            if all(item[0] != i[FIELD] for item in checked) :
                nodes.push(tempNode, heuriWeight)
                checked.append((i[FIELD], i[WEIGHT] + gWeight))

            else:
                # cheking if there is a better path to a chiled node
                for turnback in range(len(checked)):
                    if i[FIELD] == checked[turnback][FIELD] and (gWeight + i[WEIGHT]) < checked[turnback][1]:
                        nodes.push(tempNode, heuriWeight)
                        checked[turnback] = ((tempNode.successor, gWeight + i[WEIGHT]))

    util.raiseNotDefined()


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
