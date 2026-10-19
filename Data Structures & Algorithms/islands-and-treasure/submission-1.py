class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        directions = [(1,0), (0,1,), (-1,0), (0,-1)]
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        #iterate through the grid to find all treasure chests
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    q.append((row, col))
        
        time = 1
        while q:
            for _ in range(len(q)):
                row, col = q.popleft()
                for dr, dc in directions:
                    new_r, new_c = row + dr, col + dc
                    if 0 <= new_r < ROWS and 0 <= new_c < COLS and grid[new_r][new_c] == (2**31) -1:
                        q.append((new_r, new_c))
                        grid[new_r][new_c] = time
            time += 1