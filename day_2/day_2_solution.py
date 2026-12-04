# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv

# okay so what we've got here: 
"""
we have a program input which is the set of instruction. 
we always start on r. 
the next instruction is basically the one we jump to next. 

I'm thinking we just have a magic function that takes a current place, and the next place and returns the cost

then our program is just for each item in the input. sum the cost

I'm thinking we just make a dictionary that contains a mapping of

r: {o: 1, y: 2, g: 3, b: 4, v: 5, r: 6 }
o: {o: 6, y: 1, g: 2, b: 3, v: 4, r: 5 },
y: {5: 1, y: 6, g: 1, b: 2, v: 3, r: 4 },
g: {o: 4, y: 5, g: 6, b: 1, v: 2, r: 3 },
b: {o: 3, y: 4, g: 5, b: 6, v: 1, r: 2 },
v: {o: 2, y: 3, g: 4, b: 5, v: 6, r: 1 }
"""

from collections import Counter


cost_map = {
    "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6 },
    "o": {"o": 6, "y": 1, "g": 2, "b": 3, "v": 4, "r": 5 },
    "y": {"o": 5, "y": 6, "g": 1, "b": 2, "v": 3, "r": 4 },
    "g": {"o": 4, "y": 5, "g": 6, "b": 1, "v": 2, "r": 3 },
    "b": {"o": 3, "y": 4, "g": 5, "b": 6, "v": 1, "r": 2 },
    "v": {"o": 2, "y": 3, "g": 4, "b": 5, "v": 6, "r": 1 }
}

def next_state(pos):
    match pos:
        case 'r':
            return 'v'
        case 'o':
            return 'r'
        case 'y':
            return 'o'
        case 'g':
            return 'y'
        case 'b':
            return 'g'
        case 'v':
            return 'b'
        case None:
            return None


def parse(file_path: str):
    file = open(file_path, "r")
    content = file.read()
    items = list(content)
    return items

def cost(curr, next):
    
    """
        cost from curr to next
    """
    return cost_map[curr][next]

def compute_total_cost(moves):
    total_cost = 0
    current_pos = 'r'
    for move in moves:
        if move == '\n':
            continue
        total_cost += cost(current_pos, move)
        current_pos = move
    return total_cost

# the bug is, on the edge.
# we use our last r, we now have to start using the next state
# but we are still on r. So the first one is 

def rearrange_cost(moves):
    dist = Counter(moves)
    sorted_result = []
    for key in ['r', 'v', 'b', 'g', 'y', 'o']:
        for _ in range(dist[key]):
            sorted_result.append(key)
    return compute_total_cost(sorted_result)


sample_moves = parse("day_2_sample.txt")
moves = parse("day_2_input.txt")
total_cost = compute_total_cost(moves)

print("======= TOTAL COST =======")
print(total_cost)

print("====== OPTIMAL COST ======")
print(rearrange_cost(moves))


"""

I think this one is not as hard as it looks. 

# the one we are at is the most optimal one 

we always start at

so we are going to use all the r's we have

number of r's * 6

then what's the next biggest number we've got from r:
- go to v

now we're on v:
-

I think the only gotcha would be if our puzzle input doesn't contain one of the types of inputs. 
yes it doesn't have any b's! 

"""



