def sample_input() -> list[int]:
	puzzle: list[int]
	with open("./sample_1.txt", "r") as f:
		puzzle = [int(num) for num in f.readlines()]
	return puzzle

def puzzle_input() -> list[int]:
	puzzle: list[int]
	with open("./input_1.txt", "r") as f:
		puzzle = [int(num) for num in f.readlines()]
	return puzzle

def sample_one() -> None:
	# Find the three MOST common IDs and multiply them together
	print("---Part One---")
	sample_solution: int = 186276
	sample: list[int] = sample_input()
	result = part_one(sample)
	if sample_solution == result:
		print("Check passed.")
		p_input = puzzle_input()
		solution = part_one(p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def sample_two() -> None:
	# Find the three LEAST common IDs and multiply them together
	print("---Part Two---")
	sample_solution: int = 193050
	sample: list[int] = sample_input()
	result = part_two(sample)
	if sample_solution == part_two(sample):
		print("Check passed.")
		p_input: list[int] = puzzle_input()
		solution = part_two(p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def part_one(puzzle_input: list[int]) -> int:
	# Find the three MOST common IDs and multiply them together
	solution: int = 1
	puzzle: list[int] = puzzle_input
	lst = [0]*max(puzzle)
	for i in puzzle:
		lst[i-1] += 1
	for i in range(3):
		idx = lst.index(max(lst))
		lst[idx] = 0
		solution *= (idx+1)
	return solution

def part_two(puzzle_input: list[int]) -> int:
	# Find the three LEAST common IDs and multiply them together
	solution: int = 1
	puzzle: list[int] = puzzle_input
	lst = [0]*max(puzzle)
	for i in puzzle:
		lst[i-1] += 1
	for idx, i in zip(range(len(lst)),lst):
		if i == 0:
			lst[idx] = 9999
	for i in range(3):
		idx = lst.index(min(lst))
		lst[idx] = 9999
		solution *= (idx+1)
	return solution

if __name__ == "__main__":
	# Both sample functions check sample input for the correct result and
	#	then call the corresponding part_one and part_two fucntions
	sample_one()
	sample_two()