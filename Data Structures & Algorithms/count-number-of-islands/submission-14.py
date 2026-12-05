class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()
        neighbors = [[0, 1],[0, -1],[1, 0],[-1, 0]]
        islands = 0
        
        # dfs function
        def dfs(r, c):
            stack = deque()
            stack.append((r, c))
            
            while stack: 
                cr, cc = stack.pop()
                for (ro, co) in neighbors:
                    nr, nc  = cr+ro, cc+co
                    
                    if (
                        0 <= nr < ROWS and
                        0 <= nc < COLS and
                        grid[nr][nc] == "1" and
                        (nr, nc) not in visited
                    ):
                        visited.add((nr, nc))
                        stack.append((nr, nc))


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visited:
                    dfs(r, c)
                    islands += 1
        
        return islands



        