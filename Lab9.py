# Name: Kyle VanSaun
# KUID: 3152902
# Lab session: Mondays 8:00 am
# Lab #9
# Description:
#
# Collaborators:
# Outside sources:

def depth_first_search(vertex, matrix, visited, vertices):
    visited.append(vertex)
    vertex_index = vertices.index(vertex)

    for i in range(len(matrix[vertex_index])):
        if matrix[vertex_index][i] == 1 and vertices[i] not in visited:
            depth_first_search(vertices[i], matrix, visited, vertices)

def is_connected(vertices, matrix):
    if not vertices:
        return True

    visited = []
    depth_first_search(vertices[0], matrix, visited, vertices)

    return len(visited) == len(vertices)

def main():
    user_input = input().split()
    matrix = []

    for i in range(len(user_input)):
        line = input().split()
        row = []
        
        for i in range(1, len(line)):
            row.append(int(line[i]))
        matrix.append(row)

    if is_connected(user_input, matrix):
        print("connected")
    else:
        print("not connected")
main()
