""" ghost.py

Contains the Ghost class

"""

import random
from pose import Direction, Pose
from agent import Agent
from collections import deque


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
                while current != start:
                    parent, direction = previous[current]
                    plan.append(direction)
                    current = parent
                plan.reverse()
                return plan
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
