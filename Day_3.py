def cascade(grid_size: tuple[int,int], starting_position: tuple[int,int], corner: str, matrix: list[str]) -> int:
	total_rectangles: int = 0
	row, column = starting_position[0]+1, starting_position[1]+1  # look at the next row/column
	while row < grid_size[0] and column < grid_size[1]:
		# bottom left corner
		if not (matrix[row][starting_position[1]] == corner):
			column += 1
			row += 1
			continue
		# top right corner
		if not (matrix[starting_position[0]][column] == corner):
			column += 1
			row += 1
			continue
		# bottom right corner
		# We already computed the row and column
		#  now we have just to check if there is a corner at those coordinates
		if matrix[row][column] == corner:
			total_rectangles += 1
			print(f"\t({starting_position[0]},{starting_position[1]}) ({row},{starting_position[1]}) ({starting_position[0]},{column}) ({row},{column})")
		else:
			print("\tNo 4th corner found.")
		column += 1
		row += 1
	return total_rectangles

def sample_input() -> list[str]:
	puzzle: list[str]
	with open("./sample_3.txt", "r") as f:
		puzzle = [line for line in f.readlines()]
	return puzzle

def puzzle_input() -> list[str]:
	puzzle: list[str]
	with open("./input_3.txt", "r") as f:
		puzzle = [line for line in f.readlines()]
	return puzzle

def sample_one() -> None:
	# Find all the squares in a given map, corners are marked with #
	print("---Part One---")
	sample_solution: int = 30
	sample: list[str] = sample_input()
	print("  Debug:")
	result = part_one(sample)
	if sample_solution == result:
		print("Check passed.")
		print("  Debug:")
		p_input: list[str] = puzzle_input()
		solution = part_one(p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def sample_two() -> None:
	# Goal
	print("---Part Two---")
	sample_solution: int = 0
	sample: list[str] = sample_input()
	result = part_two(sample)
	if sample_solution == part_two(sample):
		print("Check passed.")
		p_input: list[str] = puzzle_input()
		solution = part_two(p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def part_one(puzzle_input: list[str]) -> int:
	solution: int = 0
	corner: str = "#"
	puzzle: list[str] = puzzle_input
	row: int = len(puzzle)  # row
	column: int = len(puzzle[0])  # column
	for y in range(row-1):
		for x in range(column-1):
			if puzzle[y][x] == corner:
				solution += cascade((row, column), (y,x), corner, puzzle)
	return solution

def part_two(puzzle_input: list[str]) -> int:
	solution: int = 1
	puzzle: list[str] = puzzle_input
	return solution

if __name__ == "__main__":
	# Both sample functions check sample input for the correct result and
	#	then call the corresponding part_one and part_two fucntions
	sample_one()
	sample_two()