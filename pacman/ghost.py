""" ghost.py

Contains the Ghost class

"""
"""
Generative AI auto complete used throughout this whole script to help increase the speed of writing code.
"""
import random
from pose import Direction, Pose
from agent import Agent
from collections import deque
from heapq import heappush,heappop
import heapq
from itertools import count


class Ghost(Agent):
    """ Class to represent the Ghost agents """
    
    def __init__(self, world, pose, direction=Direction.RIGHT):
        super().__init__(world, pose, direction)        
        self.start_pose = pose              
        
        
    def find_next_heading(self):
        """Sets the direction to ghost should head in """
        if self.visible or (self.pose == self.start_pose):                 
            self.visible = True # when ghost reaches the start pose, it needs to be made visible again  
            
            # The ghost trys to head towards a pacman that is within line-of-sight           
            self.direction = self.pacman_direction()
            
            # If the Ghost has not spotted pacman, it picks a random direction
            if -1 == self.direction:                  
                self.direction = self.select_random_heading()                           
        else: 
            # Ghost returning to start location after having eaten a pacman.
            #  currently, the Ghost walks through walls to return to the start.
            if not self.plan:
                self.plan = self.ghost_uniform_cost_search()
            if self.plan:
                self.direction = self.plan.pop(0)
            else:
                self.direction = self.select_random_heading()      
                        
            
    def pacman_direction(self):
        """ Return the direction of a pacman if a pacman is within the ghost's line-of-sight.
            Otherwise returns None.
        """
        for pacman in self.world.get_pacmen():
            # If the pacman is horizontally or vertically aligned to the ghost,        
            #    check if a wall is blocking the ghost's line-of-sight.
            if pacman.get_pose().x == self.pose.x or pacman.get_pose().y == self.pose.y:
                x = self.pose.x
                y = self.pose.y
                spotted = True
                while x != pacman.get_pose().x or y != pacman.get_pose().y:
                    if not self.world.is_xy_traversable(x, y):
                        # There is a wall in the way, so the ghost cannot see pacman
                        spotted = False
                        break # break out while loop
                        
                    # move the location being checked along by 1.
                    if x < pacman.get_pose().x:
                        x = x + 1
                    elif x > pacman.get_pose().x:
                        x = x - 1
                    elif y < pacman.get_pose().y:
                        y = y + 1
                    elif y > pacman.get_pose().y:
                        y = y - 1
                        
                if spotted: # spotted pacman, so head towards pacman
                    return self.location_heading(pacman.get_pose())
        # no pacmen can be seen
        return -1


    def location_heading(self, location):
        """ returns the direction this agent has to travel in to reach the provided location """
        next_direction = None
        if location.x > self.pose.x:
            next_direction = Direction.RIGHT
        elif location.x < self.pose.x:
            next_direction = Direction.LEFT
        elif location.y > self.pose.y:
            next_direction = Direction.DOWN
        elif location.y < self.pose.y:
            next_direction = Direction.UP
        
        return next_direction    
   #The code for the pacman uniform cost search with some variables changed to work for the ghosts
    def ghost_uniform_cost_search(self):
        start = (self.pose.x, self.pose.y)
        goal = (self.start_pose.x, self.start_pose.y)
        frontier = deque([start])
        visited = {start}
        previous = {start: None}
        while frontier:
            current = frontier.popleft()
            if current == goal:
                plan = []
                return self.ghost_direction_plan(start, current, previous)
            x, y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                next = self.world.get_successor_state(current_pose, direction)
                next_location = (next.x, next.y)
                if next_location not in visited:
                    visited.add(next_location)
                    previous[next_location] = (current, direction)
                    frontier.append(next_location)
        return[]
    #The depth first search method from pacman.py reworked for the ghosts
    def ghost_depth_first_search(self):
        start = (self.pose.x, self.pose.y)
        goal = (self.start_pose.x, self.start_pose.y)
        if start == goal:
            return []
        stack = [start]
        visited = {start}
        previous = {start: None}
        while stack:
            current = stack.pop()
            if current == goal:
                return self.ghost_direction_plan(start, current, previous)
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
    #The direction plan function for the ghosts, reworked from direction_plan in pacman.py
    """
            GeeksforGeeks (2024). Uniform cost search (UCS) in AI. [online] GeeksforGeeks. Available at: https://www.geeksforgeeks.org/artificial-intelligence/uniform-cost-search-ucs-in-ai/ [Accessed 4 Dec. 2026].
            The helper function ghost_direction_plan was created with assistance from this source
    """
    def ghost_direction_plan(self, start, goal, previous):
            plan = []
            current = goal
            while current != start:
                parent, direction = previous[current]
                plan.append(direction)
                current = parent
            plan.reverse()
            return plan
    #The A-star search method from pacman.py with some variables changed to work for the ghosts.
    def ghost_A_star_search(self):
            start = (self.pose.x, self.pose.y)
            goal = (self.start_pose.x, self.start_pose.y)
            if start == goal:
                return []
            sequence = count()
            frontier = [(self.ghost_heuristic(start, goal), next(sequence), start)]
            cost = {start:0}
            previous = {start:None}
            while frontier:
                _, _, current = heappop(frontier)
                if current == goal:
                    return self.ghost_direction_plan(start, current, previous)
                x, y = current
                current_pose = Pose(x,y)
                for direction in self.world.get_actions(current_pose):
                    successor = self.world.get_successor_state(current_pose, direction)
                    next_location = (successor.x, successor.y)
                    new_cost = cost[current] + 1
                    if(next_location not in cost or new_cost < cost[next_location]):
                        cost[next_location] = new_cost
                        previous[next_location]= (current, direction)
                        priority = new_cost + self.ghost_heuristic(next_location, goal)
                        heappush(frontier,(priority,next(sequence), next_location))
            return[]
    def ghost_greedy_search(self):
            start = (self.pose.x, self.pose.y)
            goal = (self.start_pose.x, self.start_pose.y)
            if start == goal:
                return[]
            sequence = count()
            frontier = [(self.ghost_heuristic(start, goal), next(sequence), start)]
            visited = {start}
            previous = {start: None}
            while frontier:
                _, _, current = heapq.heappop(frontier)
                if current == goal:
                    return self.ghost_direction_plan(start, current, previous)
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
                        priority = self.ghost_heuristic(next_location, goal)
                        heapq.heappush(frontier,(priority,next(sequence), next_location))
    
            return[]
    #Breadth first search for the ghosts, again functionally identical to the uniform cost search as all nodes have the same cost.
    def ghost_breadth_first_search(self):
        start = (self.pose.x, self.pose.y)
        goal = (self.start_pose.x, self.start_pose.y)
        frontier = deque([start, 0])
        visited = {start}
        previous = {start: None}
        while frontier:
            current, depth = frontier.popleft()
            if current == goal:
                return self.ghost_direction_plan(start, current, previous)
            x,y = current
            current_pose = Pose(x,y)
            for direction in self.world.get_actions(current_pose):
                successor = self.world.get_successor_state(current_pose, direction)
                next_location = (successor.x, successor.y)
                if next_location not in visited:
                    visited.add(next_location)
                    previous[next_location] = (current, direction)
                    frontier.append((next_location, depth + 1))
        return []
    #The heuristic function from pacman.py reworked for the ghosts to calculate manhattan distance. Helper function used for A* and greedy search.
    """
        GeeksforGeeks (2016). A* search algorithm. [online] GeeksforGeeks. Available at: https://www.geeksforgeeks.org/dsa/a-search-algorithm/ .
        This source was used to assist in the development of the heuristic helper function
        """
    def ghost_heuristic(self,location, goal):
                    x, y = location
                    goal_x, goal_y = goal
                    return abs(x - goal_x) + abs(y - goal_y)

    def eat(self):
        """ if the ghost is visible and there are pacmen at the same location, 
            the ghost feeds on the pacmen.
        """
        if self.visible:
            pacmen = self.world.get_pacmen_at_loc(self.pose)
            for pacman in pacmen:
                if (pacman.is_visible()):
                    pacman.captured()
                    self.visible = False
                    self.amount_eaten = self.amount_eaten + 1
       
    # End of Ghost class
#=====================================
