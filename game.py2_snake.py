import tkinter as tk
import random


class SnakeGame:
	def __init__(self, master, cell=20, cols=20, rows=15):
		self.master = master
		self.cell = cell
		self.cols = cols
		self.rows = rows
		self.width = cols * cell
		self.height = rows * cell

		self.canvas = tk.Canvas(master, width=self.width, height=self.height, bg='black')
		self.canvas.pack()

		self.reset()
		master.bind('<Key>', self.on_key)
		self.running = True
		self.speed = 120  # milliseconds
		self.loop()

	def reset(self):
		# start snake in center, length 3
		cx = self.cols // 2
		cy = self.rows // 2
		self.snake = [(cx, cy), (cx-1, cy), (cx-2, cy)]
		self.direction = (1, 0)  # moving right
		self.place_food()
		self.score = 0

	def place_food(self):
		positions = set((x, y) for x in range(self.cols) for y in range(self.rows))
		for s in self.snake:
			if s in positions:
				positions.remove(s)
		self.food = random.choice(list(positions))

	def on_key(self, event):
		k = event.keysym
		dx, dy = self.direction
		if k in ('Left', 'a') and dx == 0:
			self.direction = (-1, 0)
		elif k in ('Right', 'd') and dx == 0:
			self.direction = (1, 0)
		elif k in ('Up', 'w') and dy == 0:
			self.direction = (0, -1)
		elif k in ('Down', 's') and dy == 0:
			self.direction = (0, 1)
		elif k == 'space':
			self.running = not self.running

	def loop(self):
		if self.running:
			self.update()
			self.draw()
		self.master.after(self.speed, self.loop)

	def update(self):
		head = self.snake[0]
		dx, dy = self.direction
		new = (head[0] + dx, head[1] + dy)

		# wrap around edges
		new = (new[0] % self.cols, new[1] % self.rows)

		# collision with self
		if new in self.snake:
			self.game_over()
			return

		self.snake.insert(0, new)

		# eat food
		if new == self.food:
			self.score += 1
			# grow by 1 (do not pop tail)
			self.place_food()
			# speed up slightly
			self.speed = max(30, int(self.speed * 0.97))
		else:
			self.snake.pop()

	def draw(self):
		self.canvas.delete('all')
		# draw grid (optional subtle)
		for x in range(self.cols):
			for y in range(self.rows):
				x1 = x * self.cell
				y1 = y * self.cell
				x2 = x1 + self.cell
				y2 = y1 + self.cell
				# subtle cell border
				self.canvas.create_rectangle(x1, y1, x2, y2, outline='#101010')

		# draw food
		fx, fy = self.food
		self._rect(fx, fy, fill='red')

		# draw snake
		for i, (x, y) in enumerate(self.snake):
			color = '#00FF00' if i == 0 else '#00AA00'
			self._rect(x, y, fill=color)

		# score
		self.canvas.create_text(5, 5, anchor='nw', fill='white',
								text=f'Score: {self.score}', font=('TkDefaultFont', 12, 'bold'))

	def _rect(self, x, y, **kwargs):
		pad = 1
		x1 = x * self.cell + pad
		y1 = y * self.cell + pad
		x2 = x1 + self.cell - pad*2
		y2 = y1 + self.cell - pad*2
		self.canvas.create_rectangle(x1, y1, x2, y2, **kwargs)

	def game_over(self):
		self.running = False
		self.canvas.create_text(self.width//2, self.height//2, text='GAME OVER', fill='white', font=('TkDefaultFont', 24, 'bold'))
		self.canvas.create_text(self.width//2, self.height//2+30, text=f'Final Score: {self.score}', fill='white', font=('TkDefaultFont', 14))
		self.canvas.create_text(self.width//2, self.height//2+60, text='Press R to restart', fill='white', font=('TkDefaultFont', 12))
		self.master.bind('r', lambda e: self.restart())

	def restart(self):
		self.reset()
		self.running = True
		self.speed = 120


if __name__ == '__main__':
	root = tk.Tk()
	root.title('Snake - small box')
	game = SnakeGame(root, cell=24, cols=25, rows=18)
	root.mainloop()

