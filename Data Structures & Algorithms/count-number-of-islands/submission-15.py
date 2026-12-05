class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        islands = 0
        neighbors = [[0,1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c):
            q = deque()
            q.append((r, c))

            while q: 
                cr,cc = q.popleft()

                for ro, co in neighbors:
                    nr, nc = cr+ro, cc+co
                    if (
                        0 <= nr < ROWS and
                        0 <= nc < COLS and
                        grid[nr][nc] == "1" and 
                        (nr,nc) not in visited
                    ):
                        visited.add((nr, nc))
                        q.append((nr, nc))

        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r,c)
                    islands +=1

        return islands 


        