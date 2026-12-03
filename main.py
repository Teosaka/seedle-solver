from core.board import Board
from core.engine import score_board
from optimization.solver import solve
from tiles.registry import create_tile, get_tile_names

def ask_mode() -> str:
  while True:
    mode = input("Game mode (day/night): ").strip().lower()
    if mode in ("day", "night"):
      return mode
    print("Please type day or night")

def ask_blocked_spaces() -> list:
  print("Gravestones: enter as 'row col' pairs (1-3), separated by commas. Leave blank for none.")
  while True:
    text = input("Gravestones: ").strip()
    try:
      blocked = []
      if text != "":
        for pair in text.split(","):
          r, c = pair.split()
          blocked.append((int(r) - 1, int(c) - 1))
      if all(0 <= r < 3 and 0 <= c < 3 for r, c in blocked):
        return blocked
    except ValueError:
      pass
    print("Couldn't read that, example: 1 2, 3 3")

def ask_hand(mode: str) -> list:
  print("Available tiles: " + ", ".join(get_tile_names(mode)))
  print("Enter your hand, separated by commas (repeat a name for duplicates).")
  while True:
    text = input("Hand: ").strip()
    try:
      return [create_tile(name, mode) for name in text.split(",") if name.strip() != ""]
    except ValueError as e:
      print(e)

def main():
  mode = ask_mode()
  board = Board(blocked_spaces=ask_blocked_spaces())
  hand = ask_hand(mode)

  print("Solving...")
  best_score, best_grid = solve(board, hand)
  board.grid = best_grid

  print()
  print(board)
  print()
  for r in range(board.size[0]):
    for c in range(board.size[1]):
      tile = board.grid[r][c]
      if tile is not None and tile.category != "booster":
        print(f"{tile.name} at row {r + 1}, col {c + 1}: {tile.calculate_score(board, r, c)}")
  print(f"\nTotal score: {score_board(board)}")

if __name__ == "__main__":
  main()
