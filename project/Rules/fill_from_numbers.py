from project.tile_classes import *

# This rule uses the numbers on the side of the board to fill in walls and empties.
# If a row or column has reached its allowed number of walls, the remainder are empty.
# If a row or column has exactly enough spaces for its walls, fill them with walls.
class FillFromNumbers(Rule):
    def run(self, board: Board) -> bool:
        changed = False
        for row in range(board.height):
            if board.all_walls_placed(True, row):
                for x in range(board.width):
                    changed = board.try_set_tile(row, x, TileFill.EMPTY) or changed
            if board.count_in(True, row, [TileFill.UNKNOWN]) + board.count_in(True, row, [TileFill.WALL]) == board.side_walls[row]:
                for x in range(board.width):
                    changed = board.try_set_tile(row, x, TileFill.WALL) or changed
        for col in range(board.width):
            if board.all_walls_placed(False, col):
                for y in range(board.height):
                    changed = board.try_set_tile(y, col, TileFill.EMPTY) or changed
            if board.count_in(False, col, [TileFill.UNKNOWN]) + board.count_in(False, col, [TileFill.WALL]) == board.top_walls[col]:
                for y in range(board.height):
                    changed = board.try_set_tile(y, col, TileFill.WALL) or changed
        return changed