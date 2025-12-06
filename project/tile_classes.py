from enum import Enum
from typing import List, Tuple

class TileFill(Enum):
    UNKNOWN = " "
    EMPTY = "."
    WALL = "#"
    MONSTER = "M"
    CHEST = "C"

CHAR_TO_FILL = {
    TileFill.UNKNOWN
}

class TileData:
    def __init__(self, fill = TileFill.UNKNOWN):
        self.fill = fill
        self.isPartOfTreasureRoom = None

    def __str__(self) -> str:
        return self.fill.value

class Board:
    def __init__(self, height = 8, width = 8, top_walls = [], side_walls = []):
        self.width, self.height = width, height
        self.top_walls, self.side_walls = top_walls, side_walls
        self.tiles: list[list[TileData]] = [[TileData() for _ in range(width)] for _ in range(height)]
    
    def load_tile_file(self, filename: str) -> Tuple[List[int], List[int], List[List[TileFill]]]:
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f]

        if not lines:
            raise ValueError("File is empty.")

        width = max(len(line) for line in lines)
        lines = [line.ljust(width) for line in lines]

        col_numbers = []
        for ch in lines[0][1:]:
            if ch.strip() == "":
                col_numbers.append(None) 
            else:
                col_numbers.append(int(ch))

        row_numbers = []
        for line in lines[1:]:
            ch = line[0]
            if ch.strip() == "":
                row_numbers.append(None)
            else:
                row_numbers.append(int(ch))

        values = []
        for y, line in enumerate(lines[1:], start=0):
            row = []
            for x, ch in enumerate(line[1:], start=0):
                tile = next((t for t in TileFill if t.value == ch), TileFill.UNKNOWN)
                row.append(TileData(tile))
            values.append(row)

        self.top_walls = col_numbers
        self.side_walls = row_numbers
        self.tiles = values
        self.width = len(self.top_walls)
        self.height = len(self.side_walls)

    def tile_at(self, y, x) -> TileData:
        return self.tiles[y][x]
    
    def try_set_tile(self, y, x, fill: TileFill):
        if self.tile_at(y, x).fill == TileFill.UNKNOWN:
            self.tile_at(y, x).fill = fill
            return True
        return False

    def set_tile(self, y, x, fill: TileFill):
        if self.tile_at(y, x).fill != TileFill.UNKNOWN:
            raise Exception(f"Tried to set a tile at {x}, {y}, but it is already {self.tile_at(y, x).fill}")
        self.tile_at(y, x).fill = fill

    def has_unknowns(self):
        for y in range(self.width):
            for x in range(self.height):
                if self.tile_at(y, x).fill == TileFill.UNKNOWN:
                    return True
                
        return False
    
    def __str__(self):
        result = " " + "".join([str(n) for n in self.top_walls]) + "\n"
        for y in range(self.height):
            result += str(self.side_walls[y])
            for x in range(self.width):
                result += str(self.tile_at(y, x))
            if y != self.height - 1:
                result += "\n"
        return result
    
    def count_in(self, trueIfRowTest: bool, index: int, valid_types: list[TileFill]):
        total = 0
        size = self.height if trueIfRowTest else self.width
        for i in range(size):
            x = i if trueIfRowTest else index
            y = index if trueIfRowTest else i
            if self.tile_at(y, x).fill in valid_types:
                total += 1
        return total

    def all_walls_placed(self, trueIfRowTest: bool, index: int):
        wall_count = self.count_in(trueIfRowTest, index, [TileFill.WALL])
        target_value = self.side_walls[index] if trueIfRowTest else self.top_walls[index]
        if wall_count > target_value:
            raise Exception(f"Wall count in {'row' if trueIfRowTest else 'col'} {index} is {wall_count}, but there is a limit of {target_value} walls.")
        
        return wall_count == target_value

class Rule:
    def __init__(self):
        pass

    def run(self, board: Board):
        return False

