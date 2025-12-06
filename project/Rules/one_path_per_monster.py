from project.tile_classes import *

# This rule uses monsters to fill walls and empties.
# For each monster:
# If all sides have a wall but one, the last side is empty.
# If it's adjacent to empty, the rest are walls.
class OnePathPerMonster(Rule):
    # TODO Extract as a helper function, or bake into Board. Result for many types can be cached.
    monster_cache = None
    def find_monsters(self, board: Board):
        if self.monster_cache:
            return self.monster_cache

        found = []
        for y in range(board.height):
            for x in range(board.width):
                if board.tile_at(y, x).fill == TileFill.MONSTER:
                    found.append((y, x))

        self.monster_cache = found
        return found

    def get_orthogonal_neighbors(self, y, x, board: Board):
        neighbors = []
        max_y = board.height - 1
        max_x = board.width - 1

        if y > 0:
            neighbors.append((y - 1, x))
        if y < max_y:
            neighbors.append((y + 1, x))
        if x > 0:
            neighbors.append((y, x - 1))
        if x < max_x:
            neighbors.append((y, x + 1))

        return neighbors


    def run(self, board: Board) -> bool:
        changed = False

        monster_spaces = self.find_monsters(board)

        for space in monster_spaces:
            neighbors = self.get_orthogonal_neighbors(space[0], space[1], board)
            total_walls = 0
            total_empties = 0
            for neighbor in neighbors:
                if board.tile_at(neighbor[0], neighbor[1]).fill == TileFill.EMPTY:
                    total_empties += 1
                elif board.tile_at(neighbor[0], neighbor[1]).fill == TileFill.WALL:
                    total_walls += 1
            if total_empties > 1:
                raise Exception(f"A monster at {space[0]}, {space[1]} has two adjacent empties.")
            if total_empties == 1:
                for neighbor in neighbors:
                    board.try_set_tile(neighbor[0], neighbor[1], TileFill.WALL)
            elif total_walls == len(neighbors) - 1:
                for neighbor in neighbors:
                    board.try_set_tile(neighbor[0], neighbor[1], TileFill.EMPTY)