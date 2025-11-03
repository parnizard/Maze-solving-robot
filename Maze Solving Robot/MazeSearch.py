import tkinter as tk
import time
import math
from collections import deque
from queue import PriorityQueue

maze_map = {(0, 0): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (0, 1): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (0, 2): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (0, 3): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (0, 4): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (0, 5): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (0, 6): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (0, 7): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (0, 8): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (0, 9): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (0, 10): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (0, 11): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (0, 12): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 1}, 
            (0, 13): {'st':False, 'g':True, 'N': 0, 'E': 0, 'S': 1, 'W': 0},
            
            (1, 0): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (1, 1): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (1, 2): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (1, 3): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 1}, 
            (1, 4): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 1}, 
            (1, 5): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (1, 6): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (1, 7): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (1, 8): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (1, 9): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (1, 10): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (1, 11): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 1}, 
            (1, 12): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (1, 13): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 1},
            
            (2, 0): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (2, 1): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (2, 2): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (2, 3): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (2, 4): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (2, 5): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 1}, 
            (2, 6): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 1}, 
            (2, 7): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (2, 8): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (2, 9): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (2, 10): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 0},  
            (2, 11): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (2, 12): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (2, 13): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            
            
            (3, 0): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (3, 1): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (3, 2): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 1}, 
            (3, 3): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (3, 4): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 0}, 
            (3, 5): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (3, 6): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (3, 7): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (3, 8): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (3, 9): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (3, 10): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1},  
            (3, 11): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (3, 12): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (3, 13): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            
            
            (4, 0): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (4, 1): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (4, 2): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            (4, 3): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 0}, 
            (4, 4): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 1}, 
            (4, 5): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 0}, 
            (4, 6): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 0}, 
            (4, 7): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (4, 8): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 0}, 
            (4, 9): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (4, 10): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0},  
            (4, 11): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 0}, 
            (4, 12): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (4, 13): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 1, 'W': 1}, 
            
            (5, 0): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (5, 1): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (5, 2): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (5, 3): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            (5, 4): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (5, 5): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (5, 6): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 1}, 
            (5, 7): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 1, 'W': 0}, 
            (5, 8): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (5, 9): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 1}, 
            (5, 10): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0},  
            (5, 11): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 1, 'W': 1}, 
            (5, 12): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (5, 13): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 1, 'W': 0}, 
            
            (6, 0): {'st':True, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (6, 1): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (6, 2): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 1}, 
            (6, 3): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (6, 4): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (6, 5): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (6, 6): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (6, 7): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 1}, 
            (6, 8): {'st':False, 'g':False, 'N': 0, 'E': 1, 'S': 0, 'W': 0}, 
            (6, 9): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 1}, 
            (6, 10): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 1},  
            (6, 11): {'st':False, 'g':False, 'N': 1, 'E': 1, 'S': 0, 'W': 0}, 
            (6, 12): {'st':False, 'g':False, 'N': 0, 'E': 0, 'S': 0, 'W': 1}, 
            (6, 13): {'st':False, 'g':False, 'N': 1, 'E': 0, 'S': 0, 'W': 0}} 


# visualize the maze
rows = 7
columns = 14

win = tk.Tk()
win.title('Maze Search')

HEIGHT = 600
WIDTH = 900

win.geometry(f'{WIDTH}x{HEIGHT}+{300}+{150}')

root = tk.Frame(win, height=HEIGHT, width=WIDTH, bg='#383C3A', bd=20)
root.place(relx=0, rely=0, relwidth=1, relheight=1)

bframe = tk.Frame(root, bg='#383C3A', bd=1)
bframe.place(relx=1, rely=1, relwidth=1, relheight=0.516, anchor='se')

mazeedge = tk.Frame(bframe, bg='#F6F7F4', bd=4)
mazeedge.place(relx=0, rely=0, relwidth=0.662, relheight=1)

mazeframe = tk.Frame(mazeedge, bg='#B1B1B0', bd=0)
mazeframe.place(relx=0, rely=0, relwidth=1, relheight=1)

menuedge = tk.Frame(bframe, bg='#F6F7F4', bd=4)
menuedge.place(relx=0.68, rely=0, relwidth=0.32, relheight=1)

menuframe = tk.Frame(menuedge, bg='#F0ECEC', bd=4)
menuframe.place(relx=0, rely=0, relwidth=1, relheight=1)

infoframe = tk.Frame(root, bg='#383C3A', bd=6)
infoframe.place(relx=0, rely=0, relwidth=1, relheight=0.47)


T1 = tk.Text(infoframe, font=40, bd=8, bg='#FAF8F8')
T1.place(relx=0, rely=0, relwidth=1, relheight=0.6)


T2 = tk.Text(infoframe, font=40, bd=8, bg='#FAF8F8')
T2.place(relx=0, rely=0.65, relwidth=1, relheight=0.35)


mbutton = tk.Button(bframe, text ="Click to Draw The Maze", command = lambda: draw_maze()) 
mbutton.place(relx=0, rely=0, relwidth=1, relheight=1)

StartNode = []    
grid = {}

def draw_maze():
    mbutton.destroy()
    #mazeframe.delete(mbutton)
    report = '\t \t \t \t \t Short Report: \n \n'
    report1 = 'Breadth-first Search: Guaranteed to find the best path, takes the longest for the Robot to learn the path \n \n'
    report2 = 'Depth-first Search: There is no guarantee for it to find the best path; however, in some cases of cost function the Robot finds the goal much faster. \n'
    report3 = '--> DFS with cost order of ENSW finds the best path in the shortest time. \n \n'
    report4 = 'A* Search: Finds the best path and mostly faster than Breadth-first. Can only be used if the Robot knows where the goal is in respect to its position. \n \n'
    T1.insert(tk.END, report+report1+report2+report3+report4)

    rows = 7
    columns = 14
    grid = {}

    for r in range (rows):
        for c in range(columns):
            cell_index = (r, c)
            
            cell = tk.Canvas(mazeframe, bg="#424644", height=40, width=40, borderwidth=-3)
            cell.grid(row=r,column=c)
            grid[cell_index] = cell
            
            if maze_map[cell_index]['E'] == 0 and c != columns-1:
                cell.create_line(40, 0, 40, 40, width=8, fill='#F6F7F4')
                
            if maze_map[cell_index]['S'] == 0 and r != rows-1:
                cell.create_line(0, 40, 40, 40, width=8, fill='#F6F7F4')
            
            if maze_map[cell_index]['st']==True:
                st = tk.Label(cell, text='Start', bg="#B1B1B0", fg='#1F201E')
                st.pack()
                st_cell = grid[cell_index]
                
                StartNode.append(cell_index)
                
            if maze_map[cell_index]['g']==True:
                g = tk.Label(cell, text='End', bg="#B1B1B0", fg='#1F201E')
                g.pack()

    return grid


def lookaround(current_cell):
    """ Takes a node and returns its frontiers 
    (by looking at the Maze's model and geting the neighboring nodes of a node) """

    frontier = deque()

    r, c = current_cell

    if maze_map[current_cell]['E']==1:
        next_cell = (r, c+1)
        frontier.append(next_cell)

    if maze_map[current_cell]['N']==1:
        next_cell = (r-1, c)
        frontier.append(next_cell)

    if maze_map[current_cell]['S']==1:
        next_cell = (r+1, c)
        frontier.append(next_cell)

    if maze_map[current_cell]['W']==1:
        next_cell = (r, c-1)
        frontier.append(next_cell)

    return frontier

def lookaround_cost(dir_cost, current_cell):
    frontier = {}

    r, c = current_cell

    if maze_map[current_cell]['E']==1:
        next_cell = (r, c+1)
        frontier[dir_cost['E']] = next_cell

    if maze_map[current_cell]['N']==1:
        next_cell = (r-1, c)
        frontier[dir_cost['N']] = next_cell

    if maze_map[current_cell]['S']==1:
        next_cell = (r+1, c)
        frontier[dir_cost['S']] = next_cell

    if maze_map[current_cell]['W']==1:
        next_cell = (r, c-1)
        frontier[dir_cost['W']] = next_cell

    #print(frontier)
    return frontier


def get_nodes():
    """ Lists all the nodes of the graph(maze) """

    nodes = []
    for node in maze_map:
        nodes.append(node)

    return nodes

def give_weight(directions):
    dir_cost = {}
    cost = 0
    for i in directions[::-1]:
        
        dir_cost[i] = cost
        cost+=1
    return dir_cost

def make_graph(dir_cost):
    """ A dictionary of all the nodes as keys and their neighbors as values """

    nodes = get_nodes()

    if dir_cost == None:
        maze_graph = {}
        for n in nodes:
            neighbors = lookaround(n)

            maze_graph[n] = set(neighbors)
        print('maze graph', maze_graph)
        return maze_graph

    else:
        maze_graph= {}
        for n in maze_map:
            nodes.append(n)
        for n in nodes:
            maze_graph[n] = deque()
            neighbors = lookaround_cost(dir_cost, n)

            for i in reversed(range(4)):
                if i in neighbors:
                    maze_graph[n].append(neighbors[i])

        return maze_graph

nodes = get_nodes()

class MazeRunner(object):
    def __init__(self, maze_map, StartNode, grid, nodes, dir_cost, maze_graph, directions):
        nodes = get_nodes()
        dir_cost = give_weight(directions)
        maze_graph = make_graph(dir_cost)
        grid = draw_maze()
        #directions = give_weight()
        self.maze_map = maze_map
        self.StartNode = StartNode
        self.grid = grid
        self.nodes = nodes
        self.dir_cost = dir_cost
        self.maze_graph = maze_graph
        self.directions = directions
        

    #def update(self):


    def move_forward(self, current_cell_index, next_cell_index):
        r0, c0 = current_cell_index
        r1, c1 = next_cell_index
        
        if r0==r1 and (c0+1)==c1:
            self.move_right(current_cell_index, next_cell_index)

        if (r0-1)==r1 and c0==c1:
            self.move_up(current_cell_index, next_cell_index)

        if (r0+1)==r1 and c0==c1:
            self.move_down(current_cell_index, next_cell_index)

        if r0==r1 and (c0-1)==c1:
            self.move_left(current_cell_index, next_cell_index)

        if r0==r1 and c0==c1:
            pass

    def move_right(self, current_cell_index, next_cell_index):
        grid = self.grid 

        cell = grid[current_cell_index]
        list_of_obj = cell.find_all()
        if len(list_of_obj) > 0:
            l = cell.create_line(20, 20, 40, 20, width=5, fill='#ff9933')
        else:
            l = cell.create_line(20, 20, 40, 20, width=5, fill='#ff8000')

        next_cell = grid[next_cell_index]

        rob = next_cell.create_oval(10, 10, 30, 30, width=0, fill='#FBE52C')

        l2 = next_cell.create_line(0, 20, 20, 20, width=2, fill='#ff9933')
        root.update()
        time.sleep(0.1)

        next_cell.delete(rob)


    def move_up(self, current_cell_index, next_cell_index):
        grid = self.grid 

        cell = grid[current_cell_index]
        list_of_obj = cell.find_all()
        if len(list_of_obj) > 0:
            l = cell.create_line(20, 20, 20, 0, width=5, fill='#ff9933')
        else:
            l = cell.create_line(20, 20, 20, 0, width=5, fill='#ff8000')
        next_cell = grid[next_cell_index]

        rob = next_cell.create_oval(10, 10, 30, 30, width=0, fill='#FBE52C')

        l2 = next_cell.create_line(20, 40, 20, 20, width=2, fill='#ff9933')

        root.update()
        time.sleep(0.1)

        next_cell.delete(rob)

    def move_down(self, current_cell_index, next_cell_index):
        grid = self.grid 

        cell = grid[current_cell_index]
        list_of_obj = cell.find_all()
        if len(list_of_obj) > 0:
            l = cell.create_line(20, 20, 20, 40, width=5, fill='#ff9933')
        else:
            l = cell.create_line(20, 20, 20, 40, width=5, fill='#ff8000')
        next_cell = grid[next_cell_index]
        rob = next_cell.create_oval(10, 10, 30, 30, width=0, fill='#FA210F')

        l2 = next_cell.create_line(20, 0, 20, 20, width=2, fill='#ff9933')

        root.update()
        time.sleep(0.1)

        next_cell.delete(rob)

    def move_left(self, current_cell_index, next_cell_index):
        grid = self.grid 

        cell = grid[current_cell_index]
        list_of_obj = cell.find_all()
        if len(list_of_obj) > 0:
            l = cell.create_line(20, 20, 0, 20, width=5, fill='#ff9933')
        else:
            l = cell.create_line(20, 20, 0, 20, width=5, fill='#ff8000')
        next_cell = grid[next_cell_index]
        rob = next_cell.create_oval(10, 10, 30, 30, width=0, fill='#FA210F')

        l2 = next_cell.create_line(40, 20, 20, 20, width=2, fill='#ff9933')
        root.update()
        time.sleep(0.1)

        next_cell.delete(rob)


    def IsGoal(self, cell):
        maze_map = self.maze_map

        if maze_map[cell]['g']==True:
            return True
        else:
            return False


    def draw_path(self, path):
        """ Visualizes any path given """

        for i in range(len(path)-1):
            cell1 = path[i]
            cell2 = path[i+1]
            self.move_forward(cell1, cell2)


    def arrive(self, current, neighbor):
        self.move_forward(current, neighbor)


    def breadth_first_search(self, maze_graph):
        """
        Navigates the Robot to expand each node in order of node expanding in BFSearch
                
                explanation:
                this is where the robot is learning the best path.
                this part would not be necessary if our Robot had 
                the maze map in the first place, but since it was
                explained that the robot is only learning where the
                obsticles are laid only as it expands a node, then
                it has to physically walk in the maze and expand 
                each each node and its neighbors, walk back to the 
                next node at the same breadth and expand its neighbors.
                
                --> temp_graph:
                a temparary maze graph of all the nodes expanded so far,
                which is updated by each new node expanded. 
                it is a known map to the Robot, so it uses it to find 
                the shortest possibile path from each node expansion to 
                to other.

                --> queue:
                a FIFO queue. 
                used for keeping the order of node expanding.

        """

        current_cell = self.StartNode[0]
        temp_graph = {}
        if self.IsGoal(current_cell) == True:
            return current_cell

        visited = []
        visited.append(current_cell)
        queue = deque([(current_cell, [])]) 
        temp_graph[current_cell] = set()

        while queue:
            visit= []
            current, path = queue.popleft()

            if current not in visited:
                visited.append(current)
                visit.append(current)
                
                
            for neighbor in maze_graph[current]:
                temp_graph[current].add(neighbor)
                    
                if self.IsGoal(neighbor) == True:
                    
                    self.arrive(current, neighbor)
                    best_path = path + [current, neighbor]
                    iv = '\n \n Number of nodes expanded:  '
                    T1.insert(tk.END, iv+str(len(visited))+'\n \n')
        
                    return path + [current, neighbor]
                    ib = 'Best Path: \n \n Takes very long for the robot to learn the best path, since it expands almost every node. Cost function only changes which neighbor to be expanded first and cannot make the search faster at all since the goal node has only one neighbor\n \n'
                    T2.insert(tk.END, ib)
                    T2.insert(tk.END, best_path)
                    T2.insert(tk.END, '\n \n')
                    return best_path

                if neighbor in visited:
                    continue
                
                self.trace_path(visited, temp_graph)
                queue.append((neighbor, path + [current]))
                
                if neighbor not in visited:
                    visited.append(neighbor)

                     


    def trace_path(self, visited, temp_graph):
        """ Taking the temp_graph, it calls another BFSearch to find the Robot's way to the
        next node on the queue to be expanded """

        T1.insert(tk.END, str(visited[-1])+'  ')
        graph = self.maze_graph
        visi = []
        for i in visited:
            visi.append(i)
            temp_graph[i] = set()
            for neighbor in graph[i]:
                if neighbor in visited:
                    temp_graph[i].add(neighbor)

        if len(visi) > 1:
            cell1 = visi[-2]
            cell2 = visi[-1]

            self.walkback_BFS(temp_graph, cell1, cell2)



    def walkback_BFS(self, graph, start, goal):
        """ Navigate the Robot to where it should be next by a BFSearch """
        

        if start == goal:
            return self.draw_path(start)
        visited = {start}
        queue = deque([(start, [])])

        while queue:
            current, path = queue.popleft()

            visited.add(current)
            for neighbor in graph[current]:
                if neighbor == goal:
                    return self.draw_path(path + [current, neighbor])
                if neighbor in visited:
                    continue
                queue.append((neighbor, path + [current]))
                visited.add(neighbor)  
        return None


    def BFS(self): #breads first search (not Best first search)
        """ 
            Initiator of the BFSearch 

                prints the best path from start to goal if one exists.

        """
        T1.delete('1.0', tk.END)
        T2.delete('1.0', tk.END)

        searchi = '\t \t \t \t \t Breadth-first Search \n'
        b = 'Expanded nodes:'
        T1.insert(tk.END, searchi+b+'\n \n')

        maze_graph = self.maze_graph 
        path = self.breadth_first_search(maze_graph)
        if path:
            self.draw_final_path(path[::-1])
        else:
            print('No path found')


    def dfs_paths(self):
        T1.delete('1.0', tk.END)
        T2.delete('1.0', tk.END)
        searchi = '\t \t \t \t \t Depth-first Search \n'
        b = 'Expanded nodes:'
        T1.insert(tk.END, searchi+b+'\n \n')

        graph = self.maze_graph
        start = self.StartNode[0]
        maps = self.maze_map
        grid = self.grid 
        nodes = self.nodes 

        paths = {}
        stack = [(start, [start])]
        paths[start] = [start]
        visited = []
        while stack:
            (vertex, path) = stack.pop()
            
            if vertex not in visited:
                visited.append(vertex)

                T1.insert(tk.END, str(vertex)+'  ')

                for neighbor in graph[vertex]:

                    stack.append((neighbor, path + [neighbor])) 
                    paths[neighbor] = path + [neighbor]

                self.trace_dfs(visited, path, paths)
                if self.IsGoal(vertex) == True:
                    iv = '\n \n Number of nodes expanded:  '
                    T1.insert(tk.END, iv+str(len(visited))+'\n \n')

                    ib = 'Path: \n \n Not the best one; however the robot usually reaches the goal faster than in other uninformed methods; ENSW finds the best path)'
                    T2.insert(tk.END, ib+'\n \n')
                    T2.insert(tk.END, path)
                    T2.insert(tk.END, '\n \n')

                    self.draw_final_path(path[::-1])
                    return path 


    def trace_dfs(self, visited, path, paths):

        graph = self.maze_graph

        if len(visited) > 1:
            current_cell_index = visited[-2]
            next_cell_index = visited[-1]
            
            if next_cell_index in graph[current_cell_index]:


                r0, c0 = current_cell_index
                r1, c1 = next_cell_index

                if r0==r1 and (c0+1)==c1:
                    return self.move_right(current_cell_index, next_cell_index)

                if (r0-1)==r1 and c0==c1:
                    return self.move_up(current_cell_index, next_cell_index)

                if (r0+1)==r1 and c0==c1:
                    return self.move_down(current_cell_index, next_cell_index)

                if r0==r1 and (c0-1)==c1:
                    return self.move_left(current_cell_index, next_cell_index)

            else:

                return self.draw_dfs(current_cell_index, next_cell_index, visited, path, paths)
                #pass
        

    def draw_dfs(self, cell1, cell2, visited, path, paths):

        reverse_path = []
        for node in reversed(paths[cell1]):
            if node not in paths[cell2]:
                reverse_path.append(node)
            if node in paths[cell2]:
                reverse_path.append(node)
                return self.draw_path(reverse_path + [cell2])            
                    

    def heuristic (self, cell1, cell2):
        x1, y1 = cell1
        x2, y2 = cell2
        manhattan_dis = abs(x1-x2) + abs(y1-y2)
        return manhattan_dis
    
    def aStar(self):
        """ Uses Manhattan Distance as heuristic function fo find the best path 
                
                >>this search cannot be a solution if the Robot is not awar of the 
                geometry(size) of the maze and/or where goal is.

                >>definitly finds the best path and does so faster than BFSearch
                by having to expand less nodes 

                >>since the maze is not a very big one, hence no need for much 
                memory, A* would be a sufficient choice. however for a more 
                complicated search recursive best-first search might be a better
                method.
        
        
                --> Queue:
                    is priority queue where priority is with the best choice.
                    here, least cost

                --> temp_graph: (for visualization purposes)
                    same idea as in BFSearch, however the cost is ignored for 
                    navigations from one node BACK to another.
                    according to this graph, the Robot finds its way BACK from 
                    one node to the next in line for expansian through BFSearch,
                    to get there as fast as possible  



                --> g_score:
                    the cost of the path from the start node to the current one

                --> heuristic:
                    the cost of getting from the current node to the goal node
                    according to manhattan distance. this function is always less
                    than the actual cost, making it an admissible heuristic commonly
                    used for similar searches

                --> f_score:
                    f_score = g_score + heuristic

                >> the page bellow was a helpful source for writing this code:
                    https://levelup.gitconnected.com/a-star-a-search-for-solving-a-maze-using-python-with-visualization-b0cae1c3ba92
        """
        T1.delete('1.0', tk.END)
        T2.delete('1.0', tk.END)
        searchi = '\t \t \t \t \t A* Search: \n'

        b = 'Expanded nodes:'

        T1.insert(tk.END, searchi+b+'\n \n')

        start = self.StartNode[0]
        goal = (0, 13)
        dir_cost = self.dir_cost

        g_score = {}
        for cell in self.maze_map:
            g_score[cell] = float('inf')
        g_score[start] = 0

        f_score = {}
        for cell in self.maze_map:
            f_score[cell] = float('inf')

        f_score[start] = self.heuristic(start, goal)

        visited = []
        temp_graph = {}

        pqueue = PriorityQueue()
        pqueue.put((self.heuristic(start, goal), self.heuristic(start, goal), start))

        aPath={}
        aPath_list = []
        while not pqueue.empty():
            current = pqueue.get()[2]

            visited.append(current)
            T1.insert(tk.END, str(current)+'  ')
            temp_graph[current] = set()

            if current == goal:
                self.arrive(visited[-2], current)
                break

            if dir_cost:
                for d in dir_cost:
                    #print(d)
                    if self.maze_map[current][d] == True:
                        if d=='N':
                            neighbor = (current[0]-1,current[1])
                            
                            temp_g_score = g_score[current] + dir_cost['N']

                        if d == 'E':
                            neighbor = (current[0], current[1]+1)
                            temp_g_score = g_score[current] + dir_cost['E']

                        if d == 'S':
                            neighbor = (current[0]+1,current[1])

                            temp_g_score = g_score[current] + dir_cost['S']

                        if d == 'W':
                            neighbor = (current[0],current[1]-1)

                            temp_g_score = g_score[current] + dir_cost['W']

                        temp_graph[current].add(neighbor ) 


                        temp_f_score = temp_g_score + self.heuristic(neighbor, goal)

                        if temp_f_score < f_score[neighbor ]:
                            g_score[neighbor ] = temp_g_score
                            f_score[neighbor ] = temp_f_score

                            pqueue.put((temp_f_score, self.heuristic(neighbor, goal), neighbor))
                            aPath[neighbor] = current

                        
            if dir_cost == None:
                for d in 'NESW':
                    if self.maze_map[current][d] == True:
                        if d == 'N':
                            neighbor = (current[0]-1, current[1])

                        if d == 'E':
                            neighbor = (current[0], current[1]+1)

                        if d == 'S':
                            neighbor = (current[0]+1, current[1])

                        if d == 'W':
                            neighbor = (current[0], current[1]-1)
                        
                        temp_g_score = g_score[current]+1 # this way all costs are equal to 1
                        temp_f_score = temp_g_score + self.heuristic(neighbor,(1,1))

                        if temp_f_score < f_score[neighbor]:
                            g_score[neighbor] = temp_g_score
                            f_score[neighbor] = temp_f_score

                            pqueue.put((temp_f_score, self.heuristic(neighbor,(1,1)), neighbor))
                            aPath[neighbor] = current


            for i in aPath:
                aPath_list.append(aPath[i])
                aPath_list.append(i)

            self.trace_path(visited, temp_graph)

        forwad_path = {}
        cell = goal
        forwad_path_list = []   # these lists are created merely for the visualization
        while cell != start:
            forwad_path[aPath[cell]] = cell
            cell = aPath[cell]

        for i in forwad_path:
            forwad_path_list.append(forwad_path[i])
            forwad_path_list.append(i)
        self.draw_final_path(forwad_path_list)
 
        result_path = [] 
        [result_path.append(x) for x in forwad_path_list if x not in result_path]
        iv = '\n \n Number of nodes expanded:  '
        T1.insert(tk.END, iv+str(len(visited))+'\n \n')
        
        ib = 'Best Path: \n \n Based on whether we use a cost function for directions and which one, the result can be very different, but always faster than Breadth-first search. \n \n'
        T2.insert(tk.END, ib)
        T2.insert(tk.END, result_path[::-1])
        T2.insert(tk.END, '\n \n')
        return forwad_path

    def draw_final_path(self, path):
        """ visualizes the best path after the Robot has learned it """
        grid = self.grid 

        for i in range(len(path)-1):
            cell1 = path[i]
            cell2 = path[i+1]
            
            r0, c0 = cell1
            r1, c1 = cell2
            
            if r0==r1 and (c0+1)==c1:
                cell = grid[cell1]
                l = cell.create_line(20, 20, 40, 20, width=7, fill='yellow')

                next_cell = grid[cell2]
                l2 = next_cell.create_line(0, 20, 20, 20, width=7, fill='yellow')
                root.update()
                time.sleep(0.1)

            if (r0-1)==r1 and c0==c1:
                cell = grid[cell1]
                l = cell.create_line(20, 20, 20, 0, width=7, fill='yellow')

                next_cell = grid[cell2]
                l2 = next_cell.create_line(20, 40, 20, 20, width=7, fill='yellow')
                root.update()
                time.sleep(0.1)

            if (r0+1)==r1 and c0==c1:
                cell = grid[cell1]
                l = cell.create_line(20, 20, 20, 40, width=7, fill='yellow')

                next_cell = grid[cell2]
                l2 = next_cell.create_line(20, 0, 20, 20, width=7, fill='yellow')
                root.update()
                time.sleep(0.1)

            if r0==r1 and (c0-1)==c1:
                cell = grid[cell1]
                l = cell.create_line(20, 20, 0, 20, width=7, fill='yellow')

                next_cell = grid[cell2]
                l2 = next_cell.create_line(40, 20, 20, 20, width=7, fill='yellow')
                root.update()
                time.sleep(0.1)

            if r0==r1 and c0==c1:
                pass


def give_weight(directions):

        if directions:
            dir_cost = {}
            cost = 0
            for i in directions:
                dir_cost[i] = cost
                cost+=1
            return dir_cost
        else:
            return None


def StartSearch():

    nodes = get_nodes()
    if len(give_directions()) == 4 :
        directions = give_directions()
        dir_cost = give_weight(directions)
        print(dir_cost)

        #check for errors:
        d_list = []
        for i in dir_cost:
            if i not in d_list:
                d_list.append(i)
        if len(d_list) < 4:
            error = 'Do NOT choose the same direction more than once \n'
            T2.insert(tk.END, error)


    if len(give_directions()) == 0:
        directions = None
        dir_cost = None

    if len(give_directions()) != 0 and len(give_directions()) != 4:
    #else:
        error = 'Please select the direction of all casts \n'
        T2.insert(tk.END, error)

    maze_graph = make_graph(dir_cost)
    grid = draw_maze()
    x = MazeRunner(maze_map, StartNode, nodes, dir_cost, maze_graph, grid, directions)
    return x

def BFSstart():
    m = StartSearch()
    return m.BFS()

def DFSstart():
    m = StartSearch()
    return m.dfs_paths()

def ASTARstart():
    m = StartSearch()
    return m.aStar()


wl = tk.Label(menuframe, text ="Cost function: (optional)")   
wl.place(relx=0.04, rely=0.05)

wl1 = tk.Label(menuframe, text ="Direction with Cost of 1:")   
wl1.place(relx=0.04, rely=0.16)

wl2 = tk.Label(menuframe, text ="Direction with Cost of 2:")   
wl2.place(relx=0.04, rely=0.26)

wl3 = tk.Label(menuframe, text ="Direction with Cost of 3:")   
wl3.place(relx=0.04, rely=0.36)

wl4 = tk.Label(menuframe, text ="Direction with Cost of 4:")   
wl4.place(relx=0.04, rely=0.46) 


button = tk.Button(menuframe, text ="Breadth-first Search", command = lambda: BFSstart())   
button.place(relx=0.03, rely=0.60) 

button = tk.Button(menuframe, text ="Depth-first Search", command = lambda: DFSstart())   
button.place(relx=0.03, rely=0.72) 

button = tk.Button(menuframe, text ="A*  Search", command = lambda: ASTARstart())   
button.place(relx=0.03, rely=0.84) 


weigh_frame = tk.Frame(menuframe, bg='#F0ECEC')
weigh_frame.place(relx=0.73, rely=0.16, relwidth=0.32, relheight=1)


options_list = ['', 'N', 'E', 'S', 'W'] 
values = []

for i in range (0, 4, 1):
    value_inside = tk.StringVar(weigh_frame)
    question_menu = tk.OptionMenu(weigh_frame, value_inside, *options_list)
    question_menu.place(relx=0, rely=0.1*(i))
    values.append(value_inside)

    
def give_directions():
    dirs=''
    for val in values:
        dirs += str(val.get())
    return dirs

           
win.mainloop(  )

