"""
🚀 ROCKET LANDING GAME - Pygame Version
SpaceX-style rocket landing simulator with game mechanics
Maintains all requirements: metrics, physics, control algorithms
"""

import pygame
import numpy as np
import math
import sys
from dataclasses import dataclass
from typing import Tuple, List
import time

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 900
FPS = 60

# Colors
BLACK = (5, 10, 20)
WHITE = (255, 255, 255)
GRAY = (150, 150, 150)
BLUE = (0, 212, 255)
GREEN = (0, 255, 136)
RED = (255, 100, 100)
ORANGE = (255, 170, 0)
YELLOW = (255, 220, 50)

@dataclass
class GameState:
    """Game state management"""
    t: float = 0.0
    z: float = 1000.0  # altitude
    v: float = -30.0   # velocity (negative = falling)
    T: float = 0.0     # thrust
    fuel_used: float = 0.0
    integral: float = 0.0
    score: int = 0
    lives: int = 3
    level: int = 1
    
class RocketSprite:
    """SpaceX Falcon 9 style rocket sprite"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 80
        self.legs_deployed = False
        self.tilt = 0
        
    def deploy_legs(self):
        """Deploy landing legs"""
        self.legs_deployed = True
        
    def draw(self, screen, thrust_ratio):
        """Draw realistic rocket with SpaceX features"""
        # Rocket body
        body_rect = pygame.Rect(self.x - 15, self.y, 30, 60)
        pygame.draw.rect(screen, (200, 200, 200), body_rect)
        pygame.draw.rect(screen, (100, 100, 100), body_rect, 2)
        
        # Panel lines
        for i in range(1, 4):
            y_line = self.y + i * 15
            pygame.draw.line(screen, (120, 120, 120), 
                           (self.x - 15, y_line), (self.x + 15, y_line), 1)
        
        # Nose cone
        nose_points = [
            (self.x - 15, self.y),
            (self.x, self.y - 20),
            (self.x + 15, self.y)
        ]
        pygame.draw.polygon(screen, (220, 100, 100), nose_points)
        pygame.draw.polygon(screen, (150, 50, 50), nose_points, 2)
        
        # Window
        pygame.draw.circle(screen, (100, 150, 200), (int(self.x), int(self.y + 20)), 6)
        pygame.draw.circle(screen, (150, 200, 255), (int(self.x - 2), int(self.y + 18)), 3)
        
        # Grid fins (SpaceX style)
        for offset in [-18, 18]:
            fin_rect = pygame.Rect(self.x + offset, self.y + 10, 8, 3)
            pygame.draw.rect(screen, (100, 100, 100), fin_rect)
            pygame.draw.rect(screen, (60, 60, 60), fin_rect, 1)
        
        # Landing legs
        if self.legs_deployed:
            # Left leg
            pygame.draw.line(screen, (180, 180, 180),
                           (self.x - 12, self.y + 58),
                           (self.x - 35, self.y + 75), 4)
            pygame.draw.rect(screen, ORANGE, (self.x - 40, self.y + 74, 10, 3))
            
            # Right leg
            pygame.draw.line(screen, (180, 180, 180),
                           (self.x + 12, self.y + 58),
                           (self.x + 35, self.y + 75), 4)
            pygame.draw.rect(screen, ORANGE, (self.x + 30, self.y + 74, 10, 3))
            
            # Leg struts
            pygame.draw.line(screen, (140, 140, 140),
                           (self.x - 12, self.y + 58),
                           (self.x - 20, self.y + 66), 2)
            pygame.draw.line(screen, (140, 140, 140),
                           (self.x + 12, self.y + 58),
                           (self.x + 20, self.y + 66), 2)
        
        # Engine nozzle
        nozzle_rect = pygame.Rect(self.x - 10, self.y + 60, 20, 5)
        pygame.draw.rect(screen, (40, 40, 40), nozzle_rect)
        pygame.draw.rect(screen, (80, 80, 80), nozzle_rect, 1)
        
        # Engine glow
        if thrust_ratio > 0:
            glow_rect = pygame.Rect(self.x - 8, self.y + 62, 16, 3)
            pygame.draw.rect(screen, (255, 200, 100), glow_rect)

class ParticleSystem:
    """Exhaust particles for realistic fire effects"""
    def __init__(self):
        self.particles = []
        
    def emit(self, x, y, thrust_ratio):
        """Emit exhaust particles"""
        if thrust_ratio > 0:
            for _ in range(int(thrust_ratio * 10)):
                particle = {
                    'x': x + np.random.uniform(-5, 5),
                    'y': y + 65,
                    'vx': np.random.uniform(-2, 2),
                    'vy': np.random.uniform(2, 5),
                    'life': 1.0,
                    'size': np.random.uniform(2, 6),
                    'color': (255, int(150 + 100 * thrust_ratio), 0)
                }
                self.particles.append(particle)
    
    def update(self, dt):
        """Update particle physics"""
        for p in self.particles[:]:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['life'] -= dt * 2
            if p['life'] <= 0:
                self.particles.remove(p)
    
    def draw(self, screen):
        """Render particles"""
        for p in self.particles:
            alpha = int(p['life'] * 255)
            color = (*p['color'], alpha)
            size = int(p['size'] * p['life'])
            if size > 0:
                surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(surf, color, (size, size), size)
                screen.blit(surf, (int(p['x'] - size), int(p['y'] - size)), 
                          special_flags=pygame.BLEND_ALPHA_SDL2)

class SoundManager:
    """Manage game sounds"""
    def __init__(self):
        self.engine_channel = None
        self.engine_sound = None
        self.create_engine_sound()
        
    def create_engine_sound(self):
        """Generate rocket engine sound"""
        try:
            # Create synthetic engine sound
            sample_rate = 22050
            duration = 1
            frequency = 80
            
            # Generate sound wave
            samples = np.arange(sample_rate * duration)
            wave = np.sin(2 * np.pi * frequency * samples / sample_rate)
            wave += 0.5 * np.sin(2 * np.pi * frequency * 2 * samples / sample_rate)
            wave += 0.3 * np.random.uniform(-1, 1, len(samples))  # Noise
            
            # Normalize
            wave = (wave * 16384).astype(np.int16)
            
            # Convert to stereo
            stereo_wave = np.column_stack((wave, wave))
            
            self.engine_sound = pygame.sndarray.make_sound(stereo_wave)
            self.engine_channel = pygame.mixer.Channel(0)
        except Exception as e:
            print(f"Sound generation failed: {e}")
            self.engine_sound = None
    
    def play_engine(self, thrust_ratio):
        """Play engine sound with dynamic volume"""
        if self.engine_sound and self.engine_channel:
            if not self.engine_channel.get_busy():
                self.engine_channel.play(self.engine_sound, loops=-1)
            self.engine_channel.set_volume(thrust_ratio)
    
    def stop_engine(self):
        """Stop engine sound"""
        if self.engine_channel:
            self.engine_channel.fadeout(300)

class RocketLandingGame:
    """Main game class"""
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🚀 Rocket Landing Game - SpaceX Style")
        self.clock = pygame.time.Clock()
        
        # Game parameters
        self.params = {
            'm': 1000,      # mass (kg)
            'g': 9.81,      # gravity (m/s²)
            'T_max': 15000, # max thrust (N)
            'z0': 1000,     # initial altitude (m)
            'v0': -30,      # initial velocity (m/s)
            'target_v': -2.0,  # target landing velocity
            'Kp': 800,
            'Ki': 100,
            'Kd': 2000
        }
        
        # Game state
        self.state = GameState()
        self.reset_game()
        
        # Visuals
        self.rocket = RocketSprite(SCREEN_WIDTH // 2, 100)
        self.particles = ParticleSystem()
        self.sounds = SoundManager()
        
        # History for plots
        self.history = {
            'time': [],
            'altitude': [],
            'velocity': [],
            'thrust': []
        }
        
        # UI
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        
        # Controller
        self.controller = 'pid'  # 'pid', 'bangbang', 'ml', 'manual'
        self.manual_thrust = 0
        
        self.running = True
        self.paused = False
        self.game_over = False
        
    def reset_game(self):
        """Reset game to initial state"""
        self.state.t = 0
        self.state.z = self.params['z0']
        self.state.v = self.params['v0']
        self.state.T = 0
        self.state.fuel_used = 0
        self.state.integral = 0
        self.game_over = False
        
        self.history = {
            'time': [],
            'altitude': [],
            'velocity': [],
            'thrust': []
        }
        
        self.rocket.legs_deployed = False
    
    def compute_pid_thrust(self):
        """PID controller"""
        height_ratio = self.state.z / self.params['z0']
        dynamic_target = (self.params['target_v'] - height_ratio * 30 
                         if height_ratio > 0.3 else self.params['target_v'])
        
        velocity_error = self.state.v - dynamic_target
        altitude_error = self.state.z * 0.1 if self.state.z < 100 else 0
        derivative = -self.params['g'] + self.state.T / self.params['m']
        
        self.state.integral += velocity_error * 0.01
        self.state.integral = np.clip(self.state.integral, -1000, 1000)
        
        T = (self.params['Kp'] * velocity_error +
             self.params['Ki'] * self.state.integral +
             self.params['Kd'] * derivative +
             altitude_error * 50)
        
        return np.clip(T, 0, self.params['T_max'])
    
    def compute_bangbang_thrust(self):
        """Bang-bang controller"""
        base_threshold = -8
        altitude_factor = -4 if self.state.z < 100 else 0
        threshold = base_threshold + altitude_factor
        
        if self.state.v < threshold:
            return self.params['T_max']
        elif self.state.z < 20 and self.state.v < -2.5:
            return self.params['T_max'] * 0.5
        return 0
    
    def rk4_step(self, dt):
        """4th-order Runge-Kutta integration"""
        def derivatives(z, v):
            dz = v
            dv = -self.params['g'] + self.state.T / self.params['m']
            return dz, dv
        
        z, v = self.state.z, self.state.v
        
        k1z, k1v = derivatives(z, v)
        k2z, k2v = derivatives(z + k1z*dt/2, v + k1v*dt/2)
        k3z, k3v = derivatives(z + k2z*dt/2, v + k2v*dt/2)
        k4z, k4v = derivatives(z + k3z*dt, v + k3v*dt)
        
        self.state.z += (k1z + 2*k2z + 2*k3z + k4z) * dt / 6
        self.state.v += (k1v + 2*k2v + 2*k3v + k4v) * dt / 6
    
    def update(self, dt):
        """Update game physics"""
        if self.paused or self.game_over:
            return
        
        # Compute thrust based on controller
        if self.controller == 'pid':
            self.state.T = self.compute_pid_thrust()
        elif self.controller == 'bangbang':
            self.state.T = self.compute_bangbang_thrust()
        elif self.controller == 'manual':
            self.state.T = self.manual_thrust * self.params['T_max']
        
        self.state.fuel_used += self.state.T * dt
        
        # Physics integration
        self.rk4_step(dt)
        self.state.t += dt
        
        # Deploy landing legs near ground
        if self.state.z < 200:
            self.rocket.deploy_legs()
        
        # Record history
        if len(self.history['time']) == 0 or \
           self.state.t - self.history['time'][-1] >= 0.1:
            self.history['time'].append(self.state.t)
            self.history['altitude'].append(self.state.z)
            self.history['velocity'].append(self.state.v)
            self.history['thrust'].append(self.state.T / 1000)
        
        # Update particles
        thrust_ratio = self.state.T / self.params['T_max']
        self.particles.emit(self.rocket.x, self.rocket.y, thrust_ratio)
        self.particles.update(dt)
        
        # Sound
        self.sounds.play_engine(thrust_ratio)
        
        # Update rocket screen position
        altitude_ratio = self.state.z / self.params['z0']
        self.rocket.y = 100 + (1 - altitude_ratio) * 600
        
        # Check landing
        if self.state.z <= 0:
            self.check_landing()
    
    def check_landing(self):
        """Check landing success"""
        self.game_over = True
        self.sounds.stop_engine()
        
        velocity_error = abs(self.state.v - self.params['target_v'])
        success = velocity_error <= 2.0
        
        if success:
            self.state.score += 1000
            if velocity_error < 0.5:
                self.state.score += 500  # Perfect landing bonus
        else:
            self.state.lives -= 1
    
    def draw_background(self):
        """Draw space background"""
        self.screen.fill(BLACK)
        
        # Stars
        for _ in range(100):
            x = np.random.randint(0, SCREEN_WIDTH)
            y = np.random.randint(0, SCREEN_HEIGHT - 100)
            brightness = np.random.randint(100, 255)
            pygame.draw.circle(self.screen, (brightness, brightness, brightness),
                             (x, y), 1)
    
    def draw_ground(self):
        """Draw landing pad and ground"""
        ground_y = SCREEN_HEIGHT - 100
        
        # Ground
        pygame.draw.rect(self.screen, (30, 50, 70), 
                        (0, ground_y, SCREEN_WIDTH, 100))
        
        # Landing pad
        pad_width = 150
        pad_x = SCREEN_WIDTH // 2 - pad_width // 2
        pad_rect = pygame.Rect(pad_x, ground_y - 6, pad_width, 6)
        pygame.draw.rect(self.screen, BLUE, pad_rect)
        pygame.draw.rect(self.screen, GREEN, pad_rect, 2)
        
        # Pad markings
        for i in range(3):
            x = pad_x + 30 + i * 40
            points = [(x, ground_y - 15), (x + 10, ground_y - 6), (x, ground_y + 3)]
            pygame.draw.lines(self.screen, ORANGE, False, points, 3)
    
    def draw_hud(self):
        """Draw heads-up display"""
        margin = 20
        y_offset = margin
        
        # Title
        title = self.font_large.render("🚀 ROCKET LANDING GAME", True, WHITE)
        self.screen.blit(title, (margin, y_offset))
        y_offset += 60
        
        # Telemetry
        telemetry = [
            f"ALTITUDE: {self.state.z:.1f} m",
            f"VELOCITY: {self.state.v:.1f} m/s",
            f"THRUST: {self.state.T/1000:.1f} kN",
            f"FUEL: {self.state.fuel_used/1000:.1f} kN·s",
            f"TIME: {self.state.t:.1f} s"
        ]
        
        for text in telemetry:
            surf = self.font_small.render(text, True, GREEN)
            self.screen.blit(surf, (margin, y_offset))
            y_offset += 30
        
        # Score and lives (top right)
        score_text = self.font_medium.render(f"SCORE: {self.state.score}", True, YELLOW)
        self.screen.blit(score_text, (SCREEN_WIDTH - 250, margin))
        
        lives_text = self.font_medium.render(f"LIVES: {'❤️' * self.state.lives}", True, RED)
        self.screen.blit(lives_text, (SCREEN_WIDTH - 250, margin + 40))
        
        # Controller mode
        mode_text = self.font_small.render(f"MODE: {self.controller.upper()}", True, BLUE)
        self.screen.blit(mode_text, (SCREEN_WIDTH - 250, margin + 80))
        
        # Instructions (bottom)
        instructions = [
            "SPACE: Switch Controller | R: Reset | P: Pause",
            "↑↓: Manual Thrust | ESC: Quit"
        ]
        for i, text in enumerate(instructions):
            surf = self.font_small.render(text, True, GRAY)
            self.screen.blit(surf, (margin, SCREEN_HEIGHT - 60 + i * 25))
    
    def draw_game_over(self):
        """Draw game over screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        velocity_error = abs(self.state.v - self.params['target_v'])
        success = velocity_error <= 2.0
        
        if success:
            if velocity_error < 0.5:
                text = "PERFECT LANDING! 🎯"
                color = YELLOW
            else:
                text = "SUCCESSFUL LANDING! ✅"
                color = GREEN
        else:
            text = "CRASH! 💥"
            color = RED
        
        title = self.font_large.render(text, True, color)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 100))
        self.screen.blit(title, title_rect)
        
        # Stats
        stats = [
            f"Landing Velocity: {self.state.v:.2f} m/s (Target: -2.0 m/s)",
            f"Fuel Used: {self.state.fuel_used/1000:.1f} kN·s",
            f"Flight Time: {self.state.t:.1f} seconds",
            f"Score: {self.state.score}",
            "",
            "Press R to try again"
        ]
        
        y = SCREEN_HEIGHT // 2
        for line in stats:
            surf = self.font_medium.render(line, True, WHITE)
            rect = surf.get_rect(center=(SCREEN_WIDTH//2, y))
            self.screen.blit(surf, rect)
            y += 40
    
    def handle_events(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self.reset_game()
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif event.key == pygame.K_SPACE:
                    modes = ['pid', 'bangbang', 'manual']
                    idx = (modes.index(self.controller) + 1) % len(modes)
                    self.controller = modes[idx]
        
        # Manual thrust control
        if self.controller == 'manual':
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                self.manual_thrust = min(1.0, self.manual_thrust + 0.02)
            elif keys[pygame.K_DOWN]:
                self.manual_thrust = max(0.0, self.manual_thrust - 0.02)
            else:
                self.manual_thrust *= 0.95  # Decay
    
    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time in seconds
            
            self.handle_events()
            self.update(dt)
            
            # Draw
            self.draw_background()
            self.draw_ground()
            self.particles.draw(self.screen)
            self.rocket.draw(self.screen, self.state.T / self.params['T_max'])
            self.draw_hud()
            
            if self.game_over:
                self.draw_game_over()
            
            if self.paused:
                pause_text = self.font_large.render("PAUSED", True, YELLOW)
                rect = pause_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
                self.screen.blit(pause_text, rect)
            
            pygame.display.flip()
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    print("🚀 Starting Rocket Landing Game...")
    print("Controls:")
    print("  SPACE - Switch controller mode (PID/Bang-Bang/Manual)")
    print("  ↑↓    - Manual thrust control")
    print("  R     - Reset")
    print("  P     - Pause")
    print("  ESC   - Quit")
    
    game = RocketLandingGame()
    game.run()
