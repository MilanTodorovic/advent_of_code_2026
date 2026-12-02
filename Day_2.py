def sample_input() -> str:
	puzzle: str
	with open("./sample_2.txt", "r") as f:
		puzzle = f.readline().strip()
	return puzzle

def puzzle_input() -> str:
	puzzle: str
	with open("./input_2.txt", "r") as f:
		puzzle = f.readline().strip()
	return puzzle

def count_letters(puzzle: str, letter: str):
	count = 0
	for s in puzzle:
		if s == letter:
			count += 1
	return count 

def sample_one() -> None:
	# Goal
	print("---Part One---")
	sample_solution: int = 16
	waypoints: str = "roygbv"  # repeating into infinity
	sample: str = sample_input()
	result = part_one(waypoints, sample)
	if sample_solution == result:
		print("Check passed.")
		p_input: str = puzzle_input()
		solution = part_one(waypoints, p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def sample_two() -> None:
	# Goal
	print("---Part Two---")
	sample_solution: int = 103
	waypoints: str = "roygbv"  # repeating into infinity
	sample: str = "roygbvroygbvroygbv"
	result = part_two(waypoints, sample)
	if sample_solution == result:
		print("Check passed.")
		p_input: str = puzzle_input()
		solution = part_two(waypoints, p_input)
		print("Solution:", solution)
	else:
		print("Expected result:", sample_solution, ", got:", result)

def part_one(waypoints: str, puzzle_input: str) -> int:
	solution: int = 0
	puzzle: str = puzzle_input
	previous: str = waypoints[0]  # starting position is always at 'r'
	for current in puzzle:
		# print("Previous:", previous, "Current:", current)
		distance = waypoints.index(current) - waypoints.index(previous)
		# print("Distance travelled:", distance)
		if distance > 0:
			solution += distance
		else:
			solution += 6 + distance
		# print("Current score:", solution)
		previous = current
	return solution

def part_two(waypoints: str, puzzle_input: str) -> int:
	solution: int = 0
	puzzle: str = puzzle_input
	weighted_waypoints = "rvbgyo"
	previous = waypoints[0]

	sorted_puzzle = "".join(s*count_letters(puzzle, s) for s in weighted_waypoints)
	for current in sorted_puzzle:
		# print("Previous:", previous, "Current:", current)
		distance = waypoints.index(current) - waypoints.index(previous)
		# print("Distance travelled:", distance)
		if distance > 0:
			solution += distance
		else:
			solution += 6 + distance
		# print("Current score:", solution)
		previous = current
	return solution

if __name__ == "__main__":
	# Both sample functions check sample input for the correct result and
	#	then call the corresponding part_one and part_two fucntions
	sample_one()
	sample_two()