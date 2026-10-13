class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        freshFruit = 0
        q = []
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    freshFruit += 1
                if grid[row][col] == 2:
                    q.append((row, col))
        
        time = 0
        while q and freshFruit > 0:
            new_rotten_fruit = []
            for _ in range(len(q)):
                r, c = q.pop()
                for i, j in directions:
                    new_r, new_c = r+i, c+j
                    if 0 <= new_r < ROWS and\
                    0 <= new_c < COLS and\
                    grid[new_r][new_c] == 1:
                        freshFruit -= 1
                        grid[new_r][new_c] = 2 #rot the fruit immediately to avoid revisiting
                        new_rotten_fruit.append((new_r, new_c))
            time += 1
            q = new_rotten_fruit
        
        return time if freshFruit == 0 else -1