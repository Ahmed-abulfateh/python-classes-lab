class Game:
	def __init__(self):
		self.records = {
			'X': {'wins': 0, 'losses': 0},
			'O': {'wins': 0, 'losses': 0},
		}
		self.reset_game()

	def reset_game(self):
		self.turn = 'X'
		self.tie = False
		self.winner = None
		self.board = {
			'a1': None, 'b1': None, 'c1': None,
			'a2': None, 'b2': None, 'c2': None,
			'a3': None, 'b3': None, 'c3': None,
		}

	def play_game(self):
		print("Shall we play a game?")
		while True:
			while not self.winner and not self.tie:
				self.render()
				self.place_piece()
				self.check_for_winner()
				self.check_for_tie()
				if not self.winner and not self.tie:
					self.switch_turn()

			self.render()
			self.update_records()
			self.print_records()

			if not self.ask_play_again():
				print("Thanks for playing!")
				break

			self.reset_game()

	def print_board(self):
		b = self.board
		print(f"""
		  A   B   C
	1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
		----------
	2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
		----------
	3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
		""")

	def print_message(self):
		if self.tie:
			print("Tie game!")
		elif self.winner:
			print(f"{self.winner} wins the game!")
		else:
			print(f"It's player {self.turn}'s turn!")

	def render(self):
		self.print_board()
		self.print_message()

	def place_piece(self):
		while True:
			move = input("Enter a valid move (example: A1): ").lower()
			if move in self.board and self.board[move] is None:
				self.board[move] = self.turn
				break
			print("Invalid move. Try again.")

	def check_for_winner(self):
		winning_combinations = [
			('a1', 'b1', 'c1'),
			('a2', 'b2', 'c2'),
			('a3', 'b3', 'c3'),
			('a1', 'a2', 'a3'),
			('b1', 'b2', 'b3'),
			('c1', 'c2', 'c3'),
			('a1', 'b2', 'c3'),
			('c1', 'b2', 'a3'),
		]

		for combo in winning_combinations:
			if self.board[combo[0]] and (
				self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]]
			):
				self.winner = self.turn
				return

	def check_for_tie(self):
		if all(space is not None for space in self.board.values()) and not self.winner:
			self.tie = True

	def switch_turn(self):
		lookup = {'X': 'O', 'O': 'X'}
		self.turn = lookup[self.turn]

	def make_move(self, move):
		move = move.lower()
		if self.winner or self.tie:
			return False
		if move not in self.board or self.board[move] is not None:
			return False

		self.board[move] = self.turn
		self.check_for_winner()
		self.check_for_tie()
		if not self.winner and not self.tie:
			self.switch_turn()
		return True

	def ask_play_again(self):
		while True:
			choice = input("Would you like to play again? (y/n): ").strip().lower()
			if choice in ('y', 'yes'):
				return True
			if choice in ('n', 'no'):
				return False
			print("Invalid choice. Enter 'y' or 'n'.")

	def update_records(self):
		if self.winner:
			loser = 'O' if self.winner == 'X' else 'X'
			self.records[self.winner]['wins'] += 1
			self.records[loser]['losses'] += 1

	def print_records(self):
		print("\nCurrent records:")
		print(
			f"X -> Wins: {self.records['X']['wins']}, Losses: {self.records['X']['losses']}"
		)
		print(
			f"O -> Wins: {self.records['O']['wins']}, Losses: {self.records['O']['losses']}"
		)
