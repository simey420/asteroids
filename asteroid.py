import pygame
import random
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen,"white",(self.position),self.radius,2)
    
    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        #random angles for new asteroids
        r_angle = random.uniform(20,50)
        n_angle1 = self.velocity.rotate(r_angle)
        n_angle2 = self.velocity.rotate(-r_angle)

        n_radius = self.radius-ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x,self.position.y,n_radius)
        asteroid1.velocity = n_angle1 * 1.2
        asteroid2 = Asteroid(self.position.x,self.position.y,n_radius)
        asteroid2.velocity = n_angle2 * 1.2