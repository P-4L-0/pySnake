import pygame
import random
import sys

# Constants
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
SPEED = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        self.high_score = 0
        self.last_score = 0
        self._load_scores()
        self.reset()

    def _load_scores(self):
        try:
            with open('scores.txt', 'r') as f:
                lines = f.readlines()
                if len(lines) >= 2:
                    self.high_score = int(lines[0].strip())
                    self.last_score = int(lines[1].strip())
                elif len(lines) == 1:
                    self.high_score = int(lines[0].strip())
                    self.last_score = 0
        except (FileNotFoundError, ValueError, IndexError):
            self.high_score = 0
            self.last_score = 0
            self._save_scores()

    def _save_scores(self):
        with open('scores.txt', 'w') as f:
            f.write(f"{self.high_score}\n")
            f.write(f"{self.last_score}\n")

    def reset(self):
        self.direction = 'RIGHT'
        self.head = [WIDTH // 2, HEIGHT // 2]
        self.snake = [[self.head[0], self.head[1]],
                      [self.head[0] - BLOCK_SIZE, self.head[1]],
                      [self.head[0] - 2 * BLOCK_SIZE, self.head[1]]]
        self.food = self._place_food()
        self.score = 0

    def _place_food(self):
        x = random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        food = [x, y]
        if food in self.snake:
            return self._place_food()
        return food

    def play_step(self):
        # 1. Collect user input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a and self.direction != 'RIGHT':
                    self.direction = 'LEFT'
                elif event.key == pygame.K_d and self.direction != 'LEFT':
                    self.direction = 'RIGHT'
                elif event.key == pygame.K_w and self.direction != 'DOWN':
                    self.direction = 'UP'
                elif event.key == pygame.K_s and self.direction != 'UP':
                    self.direction = 'DOWN'

        # 2. Move
        self._move(self.direction)
        self.snake.insert(0, list(self.head))

        # 3. Check if game over
        game_over = False
        if self._is_collision():
            game_over = True
            self.last_score = self.score
            if self.score > self.high_score:
                self.high_score = self.score
            self._save_scores()
            return game_over, self.score

        # 4. Place new food or just move
        if self.head == self.food:
            self.score += 1
            self.food = self._place_food()
        else:
            self.snake.pop()

        # 5. Update UI and clock
        self._update_ui()
        self.clock.tick(SPEED)
        
        return game_over, self.score

    def _is_collision(self):
        # Hits boundary
        if (self.head[0] > WIDTH - BLOCK_SIZE or self.head[0] < 0 or
            self.head[1] > HEIGHT - BLOCK_SIZE or self.head[1] < 0):
            return True
        # Hits itself
        if self.head in self.snake[1:]:
            return True
        return False

    def _update_ui(self):
        self.display.fill(BLACK)
        for pt in self.snake:
            pygame.draw.rect(self.display, GREEN, pygame.Rect(pt[0], pt[1], BLOCK_SIZE, BLOCK_SIZE))
        
        pygame.draw.rect(self.display, RED, pygame.Rect(self.food[0], self.food[1], BLOCK_SIZE, BLOCK_SIZE))

        font = pygame.font.SysFont('arial', 25)
        text = font.render(f"Score: {self.score}  Best: {self.high_score}", True, WHITE)
        self.display.blit(text, [0, 0])
        pygame.display.flip()

    def show_game_over(self):
        font = pygame.font.SysFont('arial', 50)
        text = font.render(f"Game Over!", True, WHITE)
        rect = text.get_rect(center=(WIDTH/2, HEIGHT/2 - 60))
        self.display.blit(text, rect)
        
        font_scores = pygame.font.SysFont('arial', 25)
        score_text = font_scores.render(f"Score: {self.score}", True, WHITE)
        last_text = font_scores.render(f"Last Score: {self.last_score}", True, WHITE)
        best_text = font_scores.render(f"Best Score: {self.high_score}", True, WHITE)
        
        self.display.blit(score_text, score_text.get_rect(center=(WIDTH/2, HEIGHT/2 - 10)))
        self.display.blit(last_text, last_text.get_rect(center=(WIDTH/2, HEIGHT/2 + 20)))
        self.display.blit(best_text, best_text.get_rect(center=(WIDTH/2, HEIGHT/2 + 50)))
        
        font_small = pygame.font.SysFont('arial', 20)
        text_small = font_small.render("Press R to Restart or Q to Quit", True, WHITE)
        rect_small = text_small.get_rect(center=(WIDTH/2, HEIGHT/2 + 100))
        self.display.blit(text_small, rect_small)
        
        pygame.display.flip()

    def _move(self, direction):
        x = self.head[0]
        y = self.head[1]
        if direction == 'RIGHT':
            x += BLOCK_SIZE
        elif direction == 'LEFT':
            x -= BLOCK_SIZE
        elif direction == 'DOWN':
            y += BLOCK_SIZE
        elif direction == 'UP':
            y -= BLOCK_SIZE
        self.head = [x, y]

def main():
    game = SnakeGame()
    
    while True:
        game_over = False
        while not game_over:
            game_over, score = game.play_step()
            
        game.show_game_over()
        
        waiting_for_input = True
        while waiting_for_input:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
                    if event.key == pygame.K_r:
                        game.reset()
                        waiting_for_input = False
            game.clock.tick(5)

if __name__ == '__main__':
    main()
