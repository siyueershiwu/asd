import pygame
import sys
import random
import os
from enum import Enum
from font_manager import FontManager

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class GameState(Enum):
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2
    PAUSED = 3

class SnakeGame:
    def __init__(self):
        pygame.init()
        
        self.WINDOW_WIDTH = 800
        self.WINDOW_HEIGHT = 600
        self.GRID_SIZE = 20
        self.GRID_WIDTH = (self.WINDOW_WIDTH - 100) // self.GRID_SIZE
        self.GRID_HEIGHT = (self.WINDOW_HEIGHT - 100) // self.GRID_SIZE
        
        self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        pygame.display.set_caption("贪吃蛇游戏")
        
        self.font_manager = FontManager()
        self.title_font = None
        self.menu_font = None
        self.score_font = None
        self._init_fonts()
        
        self.colors = {
            'background': (30, 30, 30),
            'grid': (40, 40, 40),
            'snake_head': (0, 200, 100),
            'snake_body': (0, 150, 80),
            'food': (255, 80, 80),
            'wall': (100, 100, 100),
            'text': (255, 255, 255),
            'text_highlight': (100, 255, 100),
            'text_warning': (255, 100, 100),
            'menu_bg': (20, 20, 20),
        }
        
        self.difficulty_speeds = {
            1: 200,
            2: 150,
            3: 100,
            4: 70,
            5: 50,
        }
        
        self.difficulty_names = {
            1: "非常简单",
            2: "简单",
            3: "中等",
            4: "困难",
            5: "非常困难"
        }
        
        self.current_difficulty = 3
        self.game_speed = self.difficulty_speeds[self.current_difficulty]
        self.last_update_time = 0
        
        self.reset_game()
        
    def _init_fonts(self):
        font_path = self.font_manager.get_font(48)
        try:
            if isinstance(font_path, str) and os.path.exists(font_path):
                self.title_font = pygame.font.Font(font_path, 48)
                self.menu_font = pygame.font.Font(font_path, 28)
                self.score_font = pygame.font.Font(font_path, 24)
            else:
                self.title_font = pygame.font.Font(None, 48)
                self.menu_font = pygame.font.Font(None, 28)
                self.score_font = pygame.font.Font(None, 24)
        except Exception as e:
            print(f"字体加载失败，使用默认字体: {e}")
            self.title_font = pygame.font.Font(None, 48)
            self.menu_font = pygame.font.Font(None, 28)
            self.score_font = pygame.font.Font(None, 24)

    def reset_game(self):
        self.snake = [(self.GRID_WIDTH // 2, self.GRID_HEIGHT // 2)]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.food = self._generate_food()
        self.score = 0
        self.game_state = GameState.MENU
        self.menu_index = 0
        self.paused = False

    def _generate_food(self):
        while True:
            food = (random.randint(0, self.GRID_WIDTH - 1),
                   random.randint(0, self.GRID_HEIGHT - 1))
            if food not in self.snake:
                return food

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if self.game_state == GameState.MENU:
                    self._handle_menu_input(event.key)
                elif self.game_state == GameState.PLAYING:
                    self._handle_playing_input(event.key)
                elif self.game_state == GameState.GAME_OVER:
                    self._handle_game_over_input(event.key)
                elif self.game_state == GameState.PAUSED:
                    self._handle_paused_input(event.key)

    def _handle_menu_input(self, key):
        menu_items = ["开始游戏", f"难度: {self.difficulty_names[self.current_difficulty]}", "操作说明", "退出游戏"]
        
        if key == pygame.K_UP:
            self.menu_index = (self.menu_index - 1) % len(menu_items)
        elif key == pygame.K_DOWN:
            self.menu_index = (self.menu_index + 1) % len(menu_items)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            if self.menu_index == 0:
                self.reset_game()
                self.game_state = GameState.PLAYING
            elif self.menu_index == 1:
                self.current_difficulty = self.current_difficulty % 5 + 1
                self.game_speed = self.difficulty_speeds[self.current_difficulty]
            elif self.menu_index == 2:
                self.show_instructions = True
            elif self.menu_index == 3:
                pygame.quit()
                sys.exit()

    def _handle_playing_input(self, key):
        if key == pygame.K_UP and self.direction != Direction.DOWN:
            self.next_direction = Direction.UP
        elif key == pygame.K_DOWN and self.direction != Direction.UP:
            self.next_direction = Direction.DOWN
        elif key == pygame.K_LEFT and self.direction != Direction.RIGHT:
            self.next_direction = Direction.LEFT
        elif key == pygame.K_RIGHT and self.direction != Direction.LEFT:
            self.next_direction = Direction.RIGHT
        elif key == pygame.K_ESCAPE or key == pygame.K_p:
            self.game_state = GameState.PAUSED

    def _handle_paused_input(self, key):
        if key == pygame.K_ESCAPE or key == pygame.K_p:
            self.game_state = GameState.PLAYING
        elif key == pygame.K_q:
            self.game_state = GameState.MENU

    def _handle_game_over_input(self, key):
        if key == pygame.K_RETURN or key == pygame.K_SPACE:
            self.game_state = GameState.MENU
        elif key == pygame.K_r:
            self.reset_game()
            self.game_state = GameState.PLAYING

    def update(self):
        if self.game_state != GameState.PLAYING:
            return
        
        current_time = pygame.time.get_ticks()
        if current_time - self.last_update_time < self.game_speed:
            return
        
        self.last_update_time = current_time
        self.direction = self.next_direction
        
        head_x, head_y = self.snake[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, head_y + dy)
        
        if (new_head[0] < 0 or new_head[0] >= self.GRID_WIDTH or
            new_head[1] < 0 or new_head[1] >= self.GRID_HEIGHT):
            self.game_state = GameState.GAME_OVER
            return
        
        if new_head in self.snake:
            self.game_state = GameState.GAME_OVER
            return
        
        self.snake.insert(0, new_head)
        
        if new_head == self.food:
            self.score += 10 * self.current_difficulty
            self.food = self._generate_food()
        else:
            self.snake.pop()

    def draw(self):
        self.screen.fill(self.colors['background'])
        
        if self.game_state == GameState.MENU:
            self._draw_menu()
        elif self.game_state == GameState.PLAYING:
            self._draw_game()
        elif self.game_state == GameState.GAME_OVER:
            self._draw_game()
            self._draw_game_over()
        elif self.game_state == GameState.PAUSED:
            self._draw_game()
            self._draw_paused()
        
        pygame.display.flip()

    def _draw_menu(self):
        title_text = self.title_font.render("贪吃蛇游戏", True, self.colors['text_highlight'])
        title_rect = title_text.get_rect(center=(self.WINDOW_WIDTH // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        menu_items = [
            ("开始游戏", GameState.PLAYING),
            (f"难度: {self.difficulty_names[self.current_difficulty]}", None),
            ("操作说明", None),
            ("退出游戏", None)
        ]
        
        start_y = 200
        for i, (text, _) in enumerate(menu_items):
            color = self.colors['text_highlight'] if i == self.menu_index else self.colors['text']
            text_surface = self.menu_font.render(text, True, color)
            text_rect = text_surface.get_rect(center=(self.WINDOW_WIDTH // 2, start_y + i * 60))
            self.screen.blit(text_surface, text_rect)
        
        if hasattr(self, 'show_instructions') and self.show_instructions:
            self._draw_instructions_box()
        
        footer_text = self.score_font.render("↑↓ 选择  Enter 确认  Esc 退出", True, (150, 150, 150))
        footer_rect = footer_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT - 50))
        self.screen.blit(footer_text, footer_rect)

    def _draw_instructions_box(self):
        box_rect = pygame.Rect(100, 150, self.WINDOW_WIDTH - 200, self.WINDOW_HEIGHT - 300)
        pygame.draw.rect(self.screen, self.colors['menu_bg'], box_rect)
        pygame.draw.rect(self.screen, self.colors['text_highlight'], box_rect, 2)
        
        instructions = [
            "操作说明",
            "",
            "方向键 ↑↓←→ 控制蛇的移动",
            "",
            "游戏目标：",
            "  - 吃掉红色的食物获得分数",
            "  - 吃到食物后蛇身会变长",
            "  - 撞墙或咬到自己游戏结束",
            "",
            "其他按键：",
            "  - P 或 Esc 暂停游戏",
            "  - Q 暂停时返回主菜单",
            "",
            "按 Enter 返回"
        ]
        
        for i, line in enumerate(instructions):
            if i == 0:
                color = self.colors['text_highlight']
                font = self.menu_font
            else:
                color = self.colors['text']
                font = self.score_font
            
            text = font.render(line, True, color)
            text_rect = text.get_rect(center=(self.WINDOW_WIDTH // 2, 180 + i * 28))
            self.screen.blit(text, text_rect)

    def _draw_game(self):
        offset_x = 50
        offset_y = 50
        
        game_area = pygame.Rect(offset_x, offset_y, 
                                self.GRID_WIDTH * self.GRID_SIZE, 
                                self.GRID_HEIGHT * self.GRID_SIZE)
        pygame.draw.rect(self.screen, (25, 25, 25), game_area)
        pygame.draw.rect(self.screen, self.colors['wall'], game_area, 2)
        
        for x in range(self.GRID_WIDTH):
            pygame.draw.line(self.screen, self.colors['grid'],
                           (offset_x + x * self.GRID_SIZE, offset_y),
                           (offset_x + x * self.GRID_SIZE, offset_y + self.GRID_HEIGHT * self.GRID_SIZE))
        
        for y in range(self.GRID_HEIGHT):
            pygame.draw.line(self.screen, self.colors['grid'],
                           (offset_x, offset_y + y * self.GRID_SIZE),
                           (offset_x + self.GRID_WIDTH * self.GRID_SIZE, offset_y + y * self.GRID_SIZE))
        
        food_x, food_y = self.food
        food_rect = pygame.Rect(
            offset_x + food_x * self.GRID_SIZE + 2,
            offset_y + food_y * self.GRID_SIZE + 2,
            self.GRID_SIZE - 4,
            self.GRID_SIZE - 4
        )
        pygame.draw.rect(self.screen, self.colors['food'], food_rect)
        
        for i, (x, y) in enumerate(self.snake):
            color = self.colors['snake_head'] if i == 0 else self.colors['snake_body']
            segment_rect = pygame.Rect(
                offset_x + x * self.GRID_SIZE + 1,
                offset_y + y * self.GRID_SIZE + 1,
                self.GRID_SIZE - 2,
                self.GRID_SIZE - 2
            )
            pygame.draw.rect(self.screen, color, segment_rect)
        
        score_text = self.score_font.render(f"得分: {self.score}", True, self.colors['text'])
        self.screen.blit(score_text, (60, 20))
        
        difficulty_text = self.score_font.render(f"难度: {self.difficulty_names[self.current_difficulty]}", True, self.colors['text'])
        difficulty_rect = difficulty_text.get_rect(topright=(self.WINDOW_WIDTH - 60, 20))
        self.screen.blit(difficulty_text, difficulty_rect)
        
        length_text = self.score_font.render(f"长度: {len(self.snake)}", True, self.colors['text'])
        self.screen.blit(length_text, (self.WINDOW_WIDTH // 2 - 50, 20))

    def _draw_game_over(self):
        overlay = pygame.Surface((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.title_font.render("游戏结束", True, self.colors['text_warning'])
        title_rect = title_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 - 80))
        self.screen.blit(title_text, title_rect)
        
        score_text = self.menu_font.render(f"最终得分: {self.score}", True, self.colors['text'])
        score_rect = score_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(score_text, score_rect)
        
        length_text = self.score_font.render(f"蛇的长度: {len(self.snake)}", True, self.colors['text'])
        length_rect = length_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(length_text, length_rect)
        
        restart_text = self.menu_font.render("按 Enter 返回主菜单  或  R 重新开始", True, self.colors['text_highlight'])
        restart_rect = restart_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 + 80))
        self.screen.blit(restart_text, restart_rect)

    def _draw_paused(self):
        overlay = pygame.Surface((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        title_text = self.title_font.render("游戏暂停", True, self.colors['text_highlight'])
        title_rect = title_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 - 40))
        self.screen.blit(title_text, title_rect)
        
        hint_text = self.menu_font.render("按 P 或 Esc 继续  |  按 Q 返回主菜单", True, self.colors['text'])
        hint_rect = hint_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(hint_text, hint_rect)

    def run(self):
        clock = pygame.time.Clock()
        
        while True:
            self.handle_input()
            self.update()
            self.draw()
            clock.tick(60)

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
