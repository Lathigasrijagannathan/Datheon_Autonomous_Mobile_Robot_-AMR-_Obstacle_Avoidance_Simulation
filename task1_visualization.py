import matplotlib.pyplot as plt
grid = [
    [0,0,0,0,0],
       [0,1,1,0,0],
       [0,0,0,0,0],
       [0,1,1,1,0],
       [0,0,0,0,0]
]
path = [
    (0,0),(0,1),(0,2),(0,3),(0,4),(1,4),(2,4),(3,4),(4,4)
]
plt.imshow(grid, cmap="Greys")
path_x = [position[1] for position in path]
path_y = [position[0] for position in path]
plt.plot(path_x,path_y,marker = "o",color="red")
plt.title("AMR Robot Path Visualization")
plt.xlabel("column")
plt.ylabel("Row")
plt.grid(True)
plt.show()