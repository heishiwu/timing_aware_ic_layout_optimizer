def place(modules,grid):
    cells=[(x,y) for x in range(grid[0]) for y in range(grid[1])]
    return {m:cells[i] for i,m in enumerate(modules.module_id)}
