# Snake Game using tkinter

import tkinter as tk
import random

class SnakeGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Snake Game')
        self.canvas = tk.Canvas(self.root, width=400, height=400, bg='black')
        self.canvas.pack()
        self.snake = [(200, 200), (210, 200), (220, 200)]
        self.food = self.create_food()
        self.direction = 'Left'
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.border = self.canvas.create_rectangle(2, 2, 398, 398, outline='red')
        
        self.root.bind("<KeyPress>", self.change_direction)
        self.update_snake()
        self.root.mainloop()

    def create_food(self):
        while True:
            x = random.randint(0, 19) * 20
            y = random.randint(0, 19) * 20
            if (x, y) not in self.snake:
                return x, y

    def change_direction(self, event):
        if event.keysym == 'Up' and self.direction != 'Down':
            self.direction = 'Up'
        elif event.keysym == 'Down' and self.direction != 'Up':
            self.direction = 'Down'
        elif event.keysym == 'Left' and self.direction != 'Right':
            self.direction = 'Left'
        elif event.keysym == 'Right' and self.direction != 'Left':
            self.direction = 'Right'

    def check_collision(self):
        head_x, head_y = self.snake[0]
        if head_x < 0 or head_x >= 400 or head_y < 0 or head_y >= 400 or (head_x, head_y) in self.snake[1:]:
            self.game_over = True

    def move_snake(self):
        head_x, head_y = self.snake[0]
        if self.direction == 'Up':
            new_head = (head_x, head_y - 10)
        elif self.direction == 'Down':
            new_head = (head_x, head_y + 10)
        elif self.direction == 'Left':
            new_head = (head_x - 10, head_y)
        elif self.direction == 'Right':
            new_head = (head_x + 10, head_y)
        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            self.high_score = max(self.high_score, self.score)
            self.food = self.create_food()
        else:
            self.snake.pop()

    def update_snake(self):
        if not self.game_over:
            self.canvas.delete(tk.ALL)
            self.canvas.create_rectangle(398, 398, 398, 398, outline='white')
            for x, y in self.snake:
                self.canvas.create_rectangle(x, y, x + 10, y + 10, fill='white')
            self.canvas.create_rectangle(self.food[0], self.food[1], self.food[0] + 10, self.food[1] + 10, fill='red')
            self.move_snake()
            self.check_collision()
            self.root.after(100, self.update_snake)
        else:
            self.canvas.create_text(200, 200, text='Game Over', fill='white', font=('Arial', 20, 'bold'))
            self.canvas.create_text(200, 220, text=f'Score: {self.score}', fill='white', font=('Arial', 16))
            self.canvas.create_text(200, 240, text=f'High Score: {self.high_score}', fill='white', font=('Arial', 16))

game = SnakeGame()