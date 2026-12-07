""" pacman.py

Contains the Pacman class
"""
"""
Generative AI auto complete used throughout this whole script to help increase the speed of writing code.
"""

from config import Mode, MAX_LIVES
from agent import Agent
from pose import Pose
from collections import deque
from heapq import heappush,heappop
import heapq
from itertools import count

class Pacman(Agent):
    """ Class to represent the Pacman agent """
    
    def __init__(self, world, pose, direction, mode):
        super().__init__(world, pose, direction)
        
        self.mode = mode
        
        self.lives = MAX_LIVES 

    def find_next_heading(self):   
        """ Sets the direction the pacman should head in """
        if self.mode == Mode.RANDOM:   
            self.direction = self.select_random_heading()
        elif self.mode == Mode.Agent:
            if not self.plan:
                self.plan = self.Agent()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()
        elif self.mode == Mode.DEPTH:
            if not self.plan:
                self.plan = self.depth_first_search()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()
        elif self.mode == Mode.A:
            if not self.plan:
                self.plan = self.A_star_search()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()
        elif self.mode == Mode.GREEDY:
            if not self.plan:
                self.plan = self.greedy_search()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()
        elif self.mode == Mode.BREADTH:
            if not self.plan:
                self.plan = self.breadth_first_search()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()
            
        #elif self.mode == ...
        
        #----
        # YOUR CODE
        # Hint: 
        #    (1) if there is no plan, create a plan.
        #    (2) self.direction = the next step in the plan 
        #----    
    #Uniform cost search
    def Agent(self):
        start = (self.pose.x, self.pose.y)
        pellets = self.world.get_pellets
        for pellet in pellets():
            pellet_location = {(pellet.x, pellet.y) for pellet in self.world.get_pellets()}
        frontier = deque([start])
        visited = {start}
        previous = {start: None}
        while frontier:
            current = frontier.popleft()
            if current in  pellet_location:
                return self.direction_plan(
                    start,
                    current,
                    previous
                )
            x, y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                next = self.world.get_successor_state(current_pose, direction)
                
                '''next = self.world.get_successor_state
                (
                    current_pose,
                    direction
                )'''
                next_location = (next.x, next.y)
                if next_location not in visited:
                    visited.add(next_location)
                    previous[next_location] = (current, direction)
                    frontier.append(next_location)
        return[]
    """
    GeeksforGeeks (2024). Uniform cost search (UCS) in AI. [online] GeeksforGeeks. Available at: https://www.geeksforgeeks.org/artificial-intelligence/uniform-cost-search-ucs-in-ai/ [Accessed 4 Dec. 2026].
    The helper function direction_plan was created with assistance from this source
    """
    #Helper function for depth_first_search and uniform_cost_search
    def direction_plan(self, start, goal, previous):
        plan = []
        current = goal
        while current != start:
            parent, direction = previous[current]
            plan.append(direction)
            current = parent
        plan.reverse()
        return plan
    #Because every node is equal to one this has the same result as uniform cost search, breadth first search also would have the same result
    def depth_first_search(self):
         start = (self.pose.x, self.pose.y)
         pellets = self.world.get_pellets
         for pellet in pellets():
            pellet_location = {(pellet.x, pellet.y) for pellet in self.world.get_pellets()}
            stack = [start]
            visited = {start}
            previous = {start: None}
            while stack:
                current = stack.pop()
                if current in pellet_location:
                    return self.direction_plan(start, current,previous)
                x, y = current
                current_pose = Pose(x,y)
                for direction in self.world.get_actions(current_pose):
                    successor = self.world.get_successor_state(
                        current_pose, 
                        direction
                    )
                    next_location = (successor.x, successor.y)
                    if next_location not in visited:
                        visited.add(next_location)
                        previous[next_location] = (current, direction)
                        stack.append(next_location)
         return []
    #An A_star search algorithm which uses manhattan distance to estimate the nearest pellet through calculating the cost of travelling to each pellet
    def A_star_search(self):
        start = (self.pose.x, self.pose.y)
        pellets = self.world.get_pellets
        for pellet in pellets():
            pellet_location = {(pellet.x, pellet.y) for pellet in self.world.get_pellets()}
        if not pellet_location:
            return[]
   
        sequence = count()
        frontier = [(self.heuristic(start, pellet_location), next(sequence), start)]
        cost = {start:0}
        previous = {start:None}
        while frontier:
            _, _, current = heappop(frontier)
            if current in pellet_location:
                return self.direction_plan(start, current, previous)
            x, y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                successor = self.world.get_successor_state(current_pose, direction)
                next_location = (successor.x, successor.y)
                new_cost = cost[current] + 1
                if(next_location not in cost or new_cost < cost[next_location]):
                    cost[next_location] = new_cost
                    previous[next_location]= (current, direction)
                    priority = new_cost + self.heuristic(next_location, pellet_location)
                    heappush(frontier,(priority,next(sequence), next_location))
        return[]
    #Greedy search algorithm, which uses manhattan distance to find the nearest pellet
    """
    GeeksforGeeks (2022). Greedy best first search algorithm. [online] GeeksforGeeks. Available at: https://www.geeksforgeeks.org/dsa/greedy-best-first-search-algorithm/
    This function (greedy_search) was created with assistance from this source
    """
    def greedy_search(self):
        start = (self.pose.x, self.pose.y)
        pellets = self.world.get_pellets
        for pellet in pellets():
            pellet_location = {(pellet.x, pellet.y) for pellet in self.world.get_pellets()}
        if not pellet_location:
            return[]
        sequence = count()
        frontier = [(self.heuristic(start, pellet_location), next(sequence), start)]
        visited = {start}
        previous = {start: None}
        while frontier:
            _, _, current = heapq.heappop(frontier)
            if current in pellet_location:
                return self.direction_plan(start, current, previous)
            x, y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                successor = self.world.get_successor_state(
                    current_pose,
                    direction
                )
                next_location = (successor.x, successor.y)
                if next_location not in visited:
                    visited.add(next_location)
                    previous[next_location] = (current,direction)
                    priority = self.heuristic(next_location, pellet_location)
                    heapq.heappush(frontier,(priority,next(sequence), next_location))

        return[]
    #Helper function to calculate manhattan distance, calculates shortest path from their location to the pellets location.
    """
    GeeksforGeeks (2016). A* search algorithm. [online] GeeksforGeeks. Available at: https://www.geeksforgeeks.org/dsa/a-search-algorithm/ .
    This source was used to assist in the development of the heuristic helper function
    """
    def heuristic(self,location, pellet_location):
                x, y = location
                return min(abs(x-pellet_x) + abs (y - pellet_y)
                for pellet_x , pellet_y in pellet_location
                )
    #Breadth first search which is functionally identical to uniform cost search. This is because every node costs the same to travel to. 
    """
    Codecademy (2025). Breadth-first search (BFS) algorithm explained. [online] Codecademy. Available at: https://www.codecademy.com/article/breadth-first-search-bfs-algorithm.
    This source was used to help create this function
    """
    def breadth_first_search(self):
        start = (self.pose.x, self.pose.y)
        pellet_location = {(pellet.x, pellet.y) for pellet in self.world.get_pellets()}
        frontier = deque([start, 0])
        visited = {start}
        previous = {start: None}
        while frontier:
            current, depth = frontier.popleft()
            if current in pellet_location:
                return self.direction_plan(start, current, previous)
            x,y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                successor = self.world.get_successor_state(current_pose, direction)
                next_location = (successor.x, successor.y)
                if next_location not in visited:
                    visited.add(next_location)
                    previous[next_location] = (current,direction)
                    frontier.append((next_location, depth + 1))
        return []

    def eat(self):
        """ Pacman eats a pellet :) """
        if self.is_alive() and self.world.remove_pellet_at_location(self.pose):
            self.amount_eaten = self.amount_eaten + 1
    
    
    def captured(self):
        """ A ghost ate Pacman :(  """
        self.lives = self.lives - 1
        if self.lives <= 0:
            self.visible = False
    
    
    def is_alive(self):
        """ Returns true if pacman has lives remaining """
        return self.lives > 0
           
    # End of Pacman class
#=========================
