class BinaryNode:
    def init(self, data):
        self.data = data
        self.Lchild = None
        self.Rchild = None

class BST:
    def init(self):
        self.root = None
        self.l = list()
        
    def insert(self, data):
        self.l.append(data)
        if self.root is None:
            self.root = BinaryNode(data)
        else:
            return self.recins(self.root, data)

    def recins(self, root, data):
        if data > root.data:
            if root.Rchild is None:
                root.Rchild  = BinaryNode(data)
            else:
                self.recins(root.Rchild, data)
        else:
            if root.Lchild is None:
                root.Lchild = BinaryNode(data)
            else:
                self.recins(root.Lchild, data)
                
    def show_list(self):
        print(self.l)
        return(self.l)
    
    def search(self, data):
        return self.inorder(self.root, data)
    
    def inorder(self, root, data):
        if root is None:
            return -1
        elif root.data == data:
            return root
        else:
            if data > root.data:
                return self.inorder(root.Rchild)
            return self.inorder(root.Lchild)

    def display(self):
        return self.postorder(self, self.root)
    
    def postorder(self, root):
        if root is None:
            return None
        else:
            self.postorder(root.Lchild)
            self.postorder(root.Rchild)
            print(root.data, end=' ')
                   

# write a function that takes a list from input and returns the bst tree in the output

def quize(l):
    result = BST()
    for i in l:
        result.insert(i)

        class BinaryNode:
    def init(self, data):
        self.data = data
        self.Lchild = None
        self.Rchild = None


class BinaryTree:
    def init(self):
        self.root = None

    def insert_left(self, data):
        a = BinaryNode(data)
        
        if self.root is None:
            self.root = a
        else:
            temp = self.root
            while temp.Lchild != None:
                temp = temp.Lchild
            temp.Lchild = a
    
    def insert_right(self, data):
        a = BinaryNode(data)
        
        if self.root is None:
            self.root = a
        else:
            temp = self.root
            while temp.Rchild != None:
                temp = temp.Rchild
            temp.Rchild = a

    def preorder(self):
        self.ppreorder(self.root)  
    def ppreorder(self, node):
        if node:
            print(node.data, end=" ")
            self.ppreorder(node.Lchild)
            self.ppreorder(node.Rchild)
    
    def inorder(self):
        self.pinorder(self.root)
    def pinorder(self, node):
        if node:
            self.pinorder(node.Lchild)
            print(node.data, end=" ")
            self.pinorder(node.Rchild)
    
    def postorder(self):
        self.ppostorder(self.root)
    def ppostorder(self, node):
        if node:
            self.ppostorder(node.Lchild)
            self.ppostorder(node.Rchild)
            print(node.data, end=" ")
    
    def level_order(self):
        if self.root is None:
            return
        l = list()
        l.append(self.root)
        while l:
            t = l.pop(0)
            print(t.data, end=" ")
            if t.Lchild:
                l.append(t.Lchild)
            if t.Rchild:
                l.append(t.Rchild)
    
    def insert_after_l(self, x, data):
        self.pinsert_after_l(self.root, x, data)
    def pinsert_after_l(self, node, x, data):
        if node:
            if node.data == x:
                temp = node.Lchild
                node.Lchild = BinaryNode(data)
                node.Lchild.Lchild = temp
            self.pinsert_after_l(node.Lchild, x, data)
            self.pinsert_after_l(node.Rchild, x, data)

    def insert_after_r(self, x, data):
        self.pinsert_after_r(self.root, x, data)

    def pinsert_after_r(self, node, x, data):
        if node:
            if node.data == x:
                temp = node.Rchild
                node.Rchild = BinaryNode(data)
                node.Rchild.Rchild = temp
            self.pinsert_after_r(node.Lchild, x, data)    
            self.pinsert_after_r(node.Rchild, x, data)
        
    def delete_left(self):
        if self.root is None:
            print('empty')
            return None
        else:
            temp = self.root
            while temp.Lchild.Lchild != None:
                temp = temp.Lchild
            del(temp.Lchild)
            temp.Lchild = None


    def delete_right(self):
        if self.root is None:
            print("empty")
            return None
        else:
            temp = self.root
            while temp.Rchild.Rchild != None:
                temp = temp.Rchild
            del(temp.Rchild)
            temp.Rchild = None
            
    def delete_x(self, x):
        if self.root is None:
            print('empty')
            return None
        else:
            self.pdelete(self.root, x)    
    def pdelete(self, node, x):
        if node != None:
            if node.Lchild:
                if node.Lchild.data == x:
                    del(node.Lchild)
                    node.Lchild = None
                    return None
                self.pdelete(node.Lchild, x)
                self.pdelete(node.Rchild, x)
            
            if node.Rchild:
                if node.Rchild.data == x:
                    del(node.Rchild)
                    node.Rchild = None
                    return None
                self.pdelete(node.Lchild, x)
                self.pdelete(node.Rchild, x)
            
            if node.data == x:
                node = None
                return
        
    def dele


    te_left_x(self, x):
        if self.root is None:
            print('empty')
            return
        else:
            self.pdelete_left_x(self.root, x)
    def pdelete_left_x(self, node, x):
        if node != None:
            if node.Lchild:
                if node.Lchild.data == x:
                    if node.Lchild.Lchild != None:
                        del(node.Lchild.Lchild)
                        node.Lchild.Lchild = None
                        return
                self.pdelete_left_x(node.Lchild, x)
                self.pdelete_left_x(node.Rchild, x)
            
            if node.Rchild:
                if node.Rchild.data == x:
                    if node.Rchild.Lchild != None:
                        del(node.Rchild.Lchild)
                        node.Rchild.Lchild = None
                        return
                self.pdelete_left_x(node.Lchild, x)
                self.pdelete_left_x(node.Rchild, x)
            
            if node.data == x:
                if node.Lchild != None:
                    node.Lchild = None
                    return 
    def delete_right_x(self, x):
        if self.root is None:
            print("empty")
        else:
            return self.pdelete_right_x(self.root, x)
    def pdelete_right_x(self, node, x):
        if node != None:
            if node.Lchild:
                if node.Lchild.data == x:
                    if node.Lchild.Rchild != None:
                        del(node.Lchild.Rchild)
                        node.Lchild.Rchild = None
                        return
                self.pdelete_right_x(node.Lchild, x)
                self.pdelete_right_x(node.Rchild, x)
            if node.Rchild:
                if node.Rchild.data == x:
                    if node.Rchild.Rchild != None:
                        del(node.Rchild.Rchild)
                        node.Rchild.Rchild = None
                        return
                self.pdelete_right_x(node.Lchild, x)
                self.pdelete_right_x(node.Rchild, x)
            if node.data == x:
                if node.Rchild != None:
                    node.Rchild = None
                    return
                

 class Cqueue:
    def init(self, limit=10) -> None:
        self.Q = [None] * limit
        self.limit = limit
        self.rear = -1
        self.front = -1

    def insert_queue(self, data):
        if (self.rear+1) % self.limit == self.front:
            print('full')
            return -1

        elif self.front == -1:
            self.front += 1
            self.rear += 1
            self.Q[0] = data

        else:
            self.rear  = (self.rear+1) % self.limit
            self.Q[self.rear] = data

    def delete_queue(self):
        if self.front == -1:
            # print("empty")
            return None

        elif self.front == self.rear:
            a = self.front
            self.front= -1
            self.rear = -1
            return self.Q[a]

        else:
            b = self.front
            self.front = (self.front+1) % self.limit
            return self.Q[b]

    def display(self):
        if self.rear == -1 and self.front == -1:
            print("empty")
            return -1
        elif self.front <= self.rear:
            for i in range(self.front, self.rear+1):
                print(self.Q[i])
        else:
            for i in range(self.front, self.limit):
                print(self.Q[i])

            for i in range(0, self.rear + 1):
                print(self.Q[i])



    def replace(self, data, new_data):
        flag = False
        if self.rear == -1 and self.front == -1:
            print("empty")
        else:
            if self.front< self.rear:
                for i in range(self.front, self.rear + 1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
            elif self.front == self.rear:
                if self.Q[self.front] == data:
                    self.Q[self.front] = new_data
                    flag = True
            elif self.front > self.rear:
                for i in range(self.front, self.limit):
                    if self.Q[i] == data:
                        self.Q[i] = new_data
                        flag = True
                for i in range(0, self.rear+1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
        if not(flag):
            print("Your data not found")


            class Node:
    def init(self, data):
        self.data = data
        self.next = None

class CLinkedList:
    def init(self):
        self.head = None

    def insert_first(self, data):
        a = Node(data)
        if self.head is None:
            self.head = a
            a.next = self.head 
            return
        
        a.next = self.head
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = a
        self.head = a

    def insert_last(self, data):
        a = Node(data)
        
        if self.head is None:
            self.head = a
            a.next = self.head
            return
        
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = a
        a.next = self.head

    def insert_after(self, x, data):
        if self.head is None:
            print("empty")
            return
        
        temp = self.head
        while temp.data != x:
            if temp.next == self.head:
                print("your data not found")
                return
            temp = temp.next
            
        a = Node(data)
        a.next = temp.next
        temp.next = a

    def delete_first(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next == self.head:
            del (self.head)
            self.head = None
            return
        
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
            
        temp.next = temp.next.next
        del(self.head)
        self.head = temp.next

    def delete_last(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next == self.head:
            del(self.head)
            self.head = None
            return None

        temp = self.head
        while temp.next.next != self.head:
            temp = temp.next
        del(temp.next)
        temp.next = self.head

    def delete_after(self, x):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next == self.head:
                print("your data not found")
                return
            temp = temp.next
        t = temp.next
        temp.next = t.next
        del(t)

    def delete(self, x):
        if self.head is None:
            print("empty")
            return None

        elif self.head.next == self.head:
            if self.head.data == x:
                del(self.head)
                self.head = None
                return
            else:
                print("your data not found")
                return
            
        temp = self.head
        while temp.next.data != x:
            if temp.next == self.head:
                print("your data not found")
                return None
            temp = temp.next
            
        t = temp.next
        temp.next = t.next
        del(t)

# Homework: write replace method
    def replace(self, old_data, new_data):
        if self.head is None:
            print("empty")
            return None
        temp = self.head
        while temp.data != old_data:
            if temp.next == self.head:
                print("your data not found")
                return None
            temp = temp.next
        temp.data = new_data

   class Cqueue:
    def init(self, limit=10) -> None:
        self.Q = [None] * limit
        self.limit = limit
        self.rear = -1
        self.front = -1

    def insert_queue(self, data):
        if (self.rear+1) % self.limit == self.front:
            print('full')
            return -1

        elif self.front == -1:
            self.front += 1
            self.rear += 1
            self.Q[0] = data

        else:
            self.rear  = (self.rear+1) % self.limit
            self.Q[self.rear] = data

    def delete_queue(self):
        if self.front == -1:
            # print("empty")
            return None

        elif self.front == self.rear:
            a = self.front
            self.front= -1
            self.rear = -1
            return self.Q[a]

        else:
            b = self.front
            self.front = (self.front+1) % self.limit
            return self.Q[b]

    def display(self):
        if self.rear == -1 and self.front == -1:
            print("empty")
            return -1
        elif self.front <= self.rear:
            for i in range(self.front, self.rear+1):
                print(self.Q[i])
        else:
            for i in range(self.front, self.limit):
                print(self.Q[i])

            for i in range(0, self.rear + 1):
                print(self.Q[i])
                
    def replace(self, data, new_data):
        flag = False
        if self.rear == -1 and self.front == -1:
            print("empty")
        else:
            if self.front< self.rear:
                for i in range(self.front, self.rear + 1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
            elif self.front == self.rear:
                if self.Q[self.front] == data:
                    self.Q[self.front] = new_data
                    flag = True
            elif self.front > self.rear:
                for i in range(self.front, self.limit):
                    if self.Q[i] == data:
                        self.Q[i] = new_data
                        flag = True
                for i in range(0, self.rear+1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
        if not(flag):
            print("Your data not found")
                
class Stack:
    def init(self, limit=100):
        self.stack = []
        self.limit = limit

    def peek(self):
        if len(self.stack) != 0:
            return -1
        else:
            return self.stack[-1]

    def push(self, data):
        if len(self.stack) > self.limit:
            return -1
        else:
            self.stack.append(data)

    def pop(self):

        if len(self.stack) >= 0:
            return self.stack.pop()
        else:
            return -1

    def find(self, data):
        if len(self.stack) <= 0:
            return -1
        for i in range(1, len(self.stack)):
            if self.stack[i] == data:
                return i
        return -1
    def replace(self, data, new_data):
        if len(self.stack) <= 0:
            return -1
        else:
            if data in self.stack:
                self.stack[self.stack.index(data)] = new_data
            else:
                return -1

    def show(self):
        for i in self.stack:
            print(i)

    def is_empty(self):
        return len(self.stack) == 0
    
    def len(self):
        return len(self.stack)

class Graph:
    def init(self, vertices):
        self.vertices = vertices
        self.adj_matrix = [[0] * vertices for _ in range(vertices)]

    def add_edge(self, u, v):
        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.adj_matrix[u][v] = 1
            self.adj_matrix[v][u] = 1
        else:
            print("Vertex index out of bounds")
            return None

    def bfs(self, start):
        if (0 <= start < self.vertices):

            visited = [False] * self.vertices
            queue = Cqueue()
            queue.insert_queue(start)
            bfs_


            order = []

            visited[start] = True

            while queue.front!=-1:
                current = queue.delete_queue()
                bfs_order.append(current)

                for neighbor in range(self.vertices):
                    if self.adj_matrix[current][neighbor] == 1 and not visited[neighbor]:
                        visited[neighbor] = True
                        queue.insert_queue(neighbor)
            print(f"BFS starting from vertex {start}: ", end='')
            return bfs_order

    def dfs(self, start):
        if (0 <= start < self.vertices):
            visited = [False] * self.vertices
            stack = Stack()
            stack.push(start)
            dfs_order = []

            while not (stack.is_empty()):
                current = stack.pop()

                if not visited[current]:
                    visited[current] = True
                    dfs_order.append(current)

                    # Push neighbors to the stack in reverse order to maintain order
                    for neighbor in range(self.vertices - 1, -1, -1):
                        if self.adj_matrix[current][neighbor] == 1 and not visited[neighbor]:
                            stack.push(neighbor)
            print(f"DFS starting from vertex {start}: ", end='')
            return dfs_order

    def display(self):
        print("Adjacency matrix: ")
        for row in self.adj_matrix:
            print(" ".join(map(str, row)))

g = Graph(6)
g.add_edge(0, 1)
g.add_edge(0, 4)
g.add_edge(1, 0)
g.add_edge(1, 3)
g.add_edge(2, 4)
g.add_edge(3, 1)
g.add_edge(3, 4)
g.add_edge(4, 0)
g.add_edge(4, 3)
g.add_edge(4, 2)
g.add_edge(4, 5)
g.add_edge(5, 4)
g.display()


print(g.bfs(1))
print(g.dfs(1))


   class Node:
    def init(self, data):
        self.data = data
        self.next = None

class Linkedlist:
    def init(self):
        self.head = None

    def insert_first(self, x):
        a = Node(x)
        a.next = self.head
        self.head = a

    def insert_last(self, x):
        a = Node(x)
        if self.head == None:
            self.head = a
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = a

    def insert_after(self, x, data):  # insert after x
        if self.head is None:
            return
        elif self.head.next is None:
            if self.head.data == x:
                a = Node(data)
                self.head.next = a
            else:
                return None
        temp = self.head
        a = Node(data)
        while temp.data != x:
            if temp.next is None:
                print("not found")
                return
            temp = temp.next
        a.next = temp.next
        temp.next = a

    def delete_first(self):
        if self.head is None:
            print("empty")
            return
        self.head = self.head.next

    def delete_last(self):
        if self.head is None:
            print("empty")
            return
        elif self.head.next is None:
            self.head = None
            return

        temp = self.head
        while temp.next.next != None:
            temp = temp.next
        temp.next = None

    def delete_after(self, x):
        if self.head is None:  # check if empty
            print("empty")
            return
        elif not (self.head.next):  # check if only one object
            return
        temp = self.head
        while temp.data != x:
            if temp.next is None:  # check if x is not available
                return
            temp = temp.next
        if temp.next:  # check if x is the last object
            temp.next = temp.next.next

    def delete(self, x):
        if self.head is None:  # check if empty
            print("empty")
            return
        
        elif self.head.data == x:
            self.head = self.head.next
            print("done")
            return None

        elif self.head.next is None:
            return

        temp = self.head
        while temp.next.data != x:
            if temp.next.next is None:
                return
            temp = temp.next
        temp.next = temp.next.next

# Homework: add replace method to class
    def replace(self, old_data, new_data):
        if self.head is None:
            print("empty")
            return
    
        elif self.head.data == old_data:
            self.head.data = new_data
        
        temp = self.head
        while temp.data != old_data:
            if temp.next is None:
                print("your data not found!")
                return
            temp = temp.next
        temp.data = new_data


        class Queue:
    def init(self, limit=100):
        self.Q = [None] * limit
        self.limit = limit
        self.front = -1
        self.rear = -1

    def enqueue(self, data):
        if self.rear >= self.limit-1:
            return -1
        elif self.front == -1:
            self.front= 0
            self.rear = 0
            self.Q[0] = data
        else:
            self.rear += 1
            self.Q[self.rear] = data
    
    def dequeue(self):
        if self.front == -1:
            return -1
        elif self.rear < self.front:
            return -1
        else:
            self.front += 1

    def show(self):
        for i in range(self.front, self.rear+1):
            print(self.Q[i])
            
    def replace(self, data, plcae):
        if self.place > self.front and self.place < self.rear:
            self.Q[plcae] = data

   def calc_fac(n):
    pass
    if n == 1:
        return 1
    else:
        return n * calc_fac(n-1)


def fibo(n):
    if n < 2:
        return n

    else:
        return fibo(n-1) + fibo(n-2)


def sum_num(a, b):
    if b == 0:
        return a
    else:
        return sum_num(a, b-1) + 1


def multi_num(a, b):
    if b == 0:
        return 0
    else:
        return multi_num(a, b-1) + a


def divi(a, b):
    if a < b:
        return 0
    else:
        return divi(a-b, b) + 1


# Hannoi Tower
def Hannoi(n, A, B, C):
    if n == (1):
        print(A, 'to', C)
    else:
        Hannoi(n-1, A, C, B)
        print(A, 'to', C)
        Hannoi(n-1, B, A, C)


        class dNode:
    def init(self, data):
        self.back = None
        self.data = data
        self.next = None
        
class dLinkedList:
    def init(self):
        self.head = None

    def insert_first(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
        
        a.next = self.head
        a.next.back = a
        self.head = a

    def insert_last(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
    
        temp = self.head
        while temp.next != None:
            temp = temp.next
        temp.next = a
        a.back = temp

    def insert_after(self, x, data):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        a = dNode(data)
        if temp.next:
            a.next = temp.next
            temp.next = a
            a.back = temp
            a.next.back = a
        else:
            temp.next = a
            a.back = temp

    def delete_first(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            del(self.head)
            self.head = None
            return None
        
        temp = self.head
        self.head = self.head.next
        self.head.back = None
        del(temp)

    def delete_last(self):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.next != None:
            temp = temp.next
            
        temp.back.next = None
        del(temp)

    def delete_after(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            return
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        temp.next = temp.next.next
        a = temp.next.back
        temp.next.back = temp
        del(a)

    def delete(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.data == x:
            a = self.head
            self.head = a.next
            self.head.back = None
            del(a)
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        if temp.next is None:
            temp.back.next = None
            del(temp)
        else:
            temp.back.next = temp.next
            temp.next.back = temp.back
            del(temp)
    def show(self):
        if self.head is None:
            print("empty")
            return None
        elif self.head.next == self.head:
            print(self.head.data)
            return
        else:
            temp = self.head
            while temp.next != self.head:
                print(temp.data)
                temp = temp.next

   class dNode:
    def init(self, data):
        self.back = None
        self.data = data
        self.next = None
        
class dLinkedList:
    def init(self):
        self.head = None

    def insert_first(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
        
        a.next = self.head
        a.next.back = a
        self.head = a

    def insert_last(self, data):
        a = dNode(data)
        if self.head is None:
            self.head = a
            return
    
        temp = self.head
        while temp.next != None:
            temp = temp.next
        temp.next = a
        a.back = temp

    def insert_after(self, x, data):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        a = dNode(data)
        if temp.next:
            a.next = temp.next
            temp.next = a
            a.back = temp
            a.next.back = a
        else:
            temp.next = a
            a.back = temp

    def delete_first(self):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            del(self.head)
            self.head = None
            return None
        
        temp = self.head
        self.head = self.head.next
        self.head.back = None
        del(temp)

    def delete_last(self):
        if self.head is None:
            print("empty")
            return None
        
        temp = self.head
        while temp.next != None:
            temp = temp.next
            
        temp.back.next = None
        del(temp)

    def delete_after(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.next is None:
            return
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        temp.next = temp.next.next
        a = temp.next.back
        temp.next.back = temp
        del(a)

    def delete(self, x):
        if self.head is None:
            print("empty")
            return None
        
        elif self.head.data == x:
            a = self.head
            self.head = a.next
            self.head.back = None
            del(a)
            return None
        
        temp = self.head
        while temp.data != x:
            if temp.next is None:
                print("your data not found")
                return None
            temp = temp.next
            
        if temp.next is None:
            temp.back.next = None
            del(temp)
        else:
            temp.back.next = temp.next
            temp.next.back = temp.back
            del(temp)
    def show(self):
        if self.head is None:
            print("empty")
            return None
        elif self.head.next == self.head:
            print(self.head.data)
            return
        else:
            temp = self.head
            while temp.next != self.head:
                print(temp.data)
                temp = temp.next


                class WDGraph:
    def init(self, vertices):
        self.vertices = vertices
        self.adjacency_matrix = [[0] * vertices for _ in range(vertices)]

    def add_edge(self, s, t, weight):
        if 0 <= s < self.vertices and 0 <= t < self.vertices:
            self.adjacency_matrix[s][t] = weight
        else:
            print("Vertex index out of bounds.")
            return None

    def remove_edge(self, s, t):
        if 0 <= s < self.vertices and 0 <= t < self.vertices:
            self.adjacency_matrix[s][t] = 0
        else:
            print("Vertex index out of bounds.")
            return None

    def get_weight(self, s, t):
        if 0 <= s < self.vertices and 0 <= t < self.vertices:
            return self.adjacency_matrix[s][t]
        else:
            print("Vertex index out of bounds.")
            return None

    def display_graph(self):
        print("Adjacency matrix: ")
        for row in self.adjacency_matrix:
            for column in row:
                print(f"{column:^3}", end=' ')
            print()

graph = WDGraph(4)

graph.add_edge(0, 1, 5)
graph.add_edge(1, 2, 3)
graph.add_edge(2, 3, 2)
graph.add_edge(3, 0, 40)

graph.display_graph()

  class DGraph:
    def init(self, vertices):

        self.vertices = vertices
        self.adj_matrix = [[0] * vertices for _ in range(vertices)]

    def add_edge(self, u, v):

        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.adj_matrix[u][v] = 1
        else:
            raise ValueError("Vertex index out of bounds")

    def remove_edge(self, u, v):

        if 0 <= u < self.vertices and 0 <= v < self.vertices:
            self.adj_matrix[u][v] = 0
        else:
            raise ValueError("Vertex index out of bounds")

    def bfs(self, start):

        if not (0 <= start < self.vertices):
            raise ValueError("Start vertex index out of bounds")

        visited = [False] * self.vertices
        queue = [start]
        bfs_order = []

        visited[start] = True

        while queue:
            current = queue.pop(0)
            bfs_order.append(current)

            for neighbor in range(self.vertices):
                if self.adj_matrix[current][neighbor] != 0 and not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        return bfs_order

    def dfs(self, start):

        if not (0 <= start < self.vertices):
            raise ValueError("Start vertex index out of bounds")

        visited = [False] * self.vertices
        stack = [start]
        dfs_order = []

        while stack:
            current = stack.pop()

            if not visited[current]:
                visited[current] = True
                dfs_order.append(current)

                # Push neighbors to the stack in reverse order to maintain order
                for neighbor in range(self.vertices - 1, -1, -1):
                    if self.adj_matrix[current][neighbor] != 0 and not visited[neighbor]:
                        stack.append(neighbor)

        return dfs_order

    def display(self):
        for row in self.adj_matrix:
            print(" ".join(map(str, row)))

# Example Usage
g = Graph(5)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(3, 4)
g.add_edge(4, 0)
g.display()

print("BFS starting from vertex 0:", g.bfs(0))
print("DFS starting from vertex 0:", g.dfs(0))


    class dynamci_queue:
    def init(self, limit=10):
        self.limit = limit
        self.queue = []
    
    def enqueue(self, data):
        if len(self.queue) > self.limit:
            print('full')
            return
        self.queue.append(data)
        self.limit+=1
    
    def dequeue(self):
        if not self.is_empty():
            self.queue.pop(0)
            self.limit -= 1
        else:
            print('empty')

    def display(self):
        for i in range(len(self.queue)-1,0,-1):
            print(self.queue[i])
    
    def replace(self, old_data, new_data):
        if self.is_empty():
            print('empty')        
        for i in range(len(self.queue)):
            if self.queue[i] == old_data:
                self.queue[i] = new_data
                return
        else:
            print("your data not found")
        
    def is_empty(self):
        return len(self.queue) == 0



   class MaxHeap:
    def init(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left(self, i):
        return 2 * i + 1

    def right(self, i):
        return 2 * i + 2

    def heapify_down_up(self, index):
        parent = self.parent(index)
        while index > 0 and self.heap[index] > self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = self.parent(index)

    def heapify_up_down(self, index):
        n = len(self.heap)
        largest = index
        left = self.left(index)
        right = self.right(index)

        if left < n and self.heap[left] > self.heap[largest]:
            largest = left

        if right < n and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self.heapify_up_down(largest)

    def insert(self, key):
        self.heap.append(key)  
        self.heapify_down_up(len(self.heap) - 1)  

    def delete_root(self):
        if len(self.heap) != 0:
                

            root = self.heap[0]

            self.heap[0] = self.heap[-1]
            self.heap.pop()  

            if self.heap:
                self.heapify_up_down(0)

            return root
    
    def delete(self, x):
        if x in self.heap:
            index = self.heap.index(x)
            removed_element = self.heap[index]
            self.heap[index] = self.heap[-1]
            self.heap.pop()  

            if index < len(self.heap):
                self.heapify_up_down(index)
                self.heapify_down_up(index)

            return removed_element

    def display(self):
        print(self.heap)
        
    def count_leafs(self):
        result = list()
        for i in range(len(self.heap)):
            if self.left(i) > len(self.heap)-1:
                result.append(i)
        return len(result)
        

def heap_sort(elements):
    heap = MaxHeap()

    for element in elements:
        heap.insert(element)

    sorted_list = []
    while heap.heap:
        sorted_list.append(heap.delete_root())

    return sorted_list[::-1]



a = MaxHeap()

a.insert(1)
a.insert(2)
a.insert(3)
a.insert(4)
a.insert(5)
a.insert(6)
a.insert(7)
a.count_leafs()
a.display()



class MinHeap:
    def init(self):
        self.heap = []

    def insert(self, key):
        self.heap.append(key)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index] < self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2
            
def maxheap_to_minheap(max_heap):
    min_heap = MinHeap()
    for element in max_heap.heap:
        min_heap.insert(element)

    return min_heap.heap


def make_max_heap(list):
    result = MaxHeap()
    for i in list:
        result.insert(i)
    return result.heap


print(make_max_heap([5,50,30,32,25,10,20]))



    class Stack:
    def init(self, limit=10):
        self.stack = []
        self.limit = limit

    def peek(self):
        if len(self.stack) != 0:
            return -1
        else:
            return self.stack[-1]

    def push(self, data):
        if len(self.stack) > self.limit:
            return -1
        else:
            self.stack.append(data)

    def pop(self):

        if len(self.stack) >= 0:
            return self.stack.pop()
        else:
            return -1

    def find(self, data):
        if len(self.stack) <= 0:
            return -1
        for i in range(1, len(self.stack)):
            if self.stack[i] == data:
                return i
        return -1
    def replace(self, data, new_data):
        if len(self.stack) <= 0:
            return -1
        else:
            if data in self.stack:
                self.stack[self.stack.index(data)] = new_data
            else:
                return -1

    def show(self):
        for i in self.stack:
            print(i)

    def is_empty(self):
        return len(self.stack) == 0
    
    def len(self):
        return len(self.stack)
    
class Cqueue:
    def init(self, limit=10) -> None:
        self.Q = [None] * limit
        self.limit = limit
        self.rear = -1
        self.front = -1

    def insert_queue(self, data):
        if (self.rear+1) % self.limit == self.front:
            print('full')
            return -1

        elif self.front == -1:
            self.front += 1
            self.rear += 1
            self.Q[0] = data

        else:
            self.rear  = (self.rear+1) % self.limit
            self.Q[self.rear] = data

    def delete_queue(self):
        if self.front == -1:
            # print("empty")
            return None

        elif self.front == self.rear:
            a = self.front
            self.front= -1
            self.rear = -1
            return self.Q[a]

        else:
            b = self.front
            self.front = (self.front+1) % self.limit
            return self.Q[b]

    def display(self):
        if self.rear == -1 and self.front == -1:
            print("empty")
            return -1
        elif self.front <= self.rear:
            for i in range(self.front, self.rear+1):
                print(self.Q[i])
        else:
            for i in range(self.front, self.limit):
                print(self.Q[i])

            for i in range(0, self.rear + 1):
                print(self.Q[i])



    def replace(self, data, new_data):
        flag = False
        if self.rear == -1 and self.front == -1:
            print("empty")
        else:
            if self.front< self.rear:
                for i in range(self.front, self.rear + 1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
            elif self.front == self.rear:
                if self.Q[self.front] == data:
                    self.Q[self.front] = new_data
                    flag = True
            elif self.front > self.rear:
                for i in range(self.front, self.limit):
                    if self.Q[i] == data:
                        self.Q[i] = new_data
                        flag = True
                for i in range(0, self.rear+1):
                    if self.Q[i] == data:
                        self.Q[i] =  new_data
                        flag = True
        if not(flag):
            print("Your data not found")
                




def reverse_data(Q:Cqueue):
    new_Q = Cqueue()     
    stack = Stack()

    while Q.front != -1:
        stack.push(Q.delete_queue())
    
    while not(stack.is_empty()):
        new_Q.insert_queue(stack.pop())
    new_Q.display()
        
a = Cqueue()
a.insert_queue(1)
a.insert_queue(2)
a.insert_queue(3)
a.insert_queue(4)

a.display()
print('--------')
reverse_data(a)

 
     import time
import numpy as np
import matplotlib.pyplot as plt

# Define the functions
def constant_time(n):
    return 'hello world'

def linear_time(n):
    for i in range(n):
        pass

def quadratic_time(n):
    for i in range(n):
        for j in range(n):
            pass

def logarithmic_time(n):
    i = 1
    while i < n:
        i *= 2

def linearithmic_time(n):
    for i in range(n):
        j = 1
        while j < n:
            j *= 2

# Timing the functions
def time_function(func, n):
    start_time = time.time()
    func(n)
    return time.time() - start_time

# Set the range for n
n_values = np.arange(1, 101, 5)  # Values of n from 1 to 100, step 5

# Collect execution times for each function
constant_times = [time_function(constant_time, n) for n in n_values]
linear_times = [time_function(linear_time, n) for n in n_values]
quadratic_times = [time_function(quadratic_time, n) for n in n_values]
logarithmic_times = [time_function(logarithmic_time, n) for n in n_values]
linearithmic_times = [time_function(linearithmic_time, n) for n in n_values]

# Plotting the results
plt.figure(figsize=(10, 6))
plt.plot(n_values, constant_times, label="O(1) Constant Time", color='blue', marker='o')
plt.plot(n_values, linear_times, label="O(n) Linear Time", color='green', marker='o')
plt.plot(n_values, quadratic_times, label="O(n^2) Quadratic Time", color='red', marker='o')
plt.plot(n_values, logarithmic_times, label="O(log n) Logarithmic Time", color='purple', marker='o')
plt.plot(n_values, linearithmic_times, label="O(n log n) Linearithmic Time", color='orange', marker='o')

# Adding labels and title
plt.xlabel("n (Input Size)")
plt.ylabel("Time (Seconds)")
plt.title("Time Complexity of Different Functions")
plt.legend()
plt.grid(True)

# Show the plot
plt.show()


    f"Vertex {vertex.vertex}:", end=" ")
            if vertex.adj_list:
                current = vertex.adj_list
                while True:
                    print(f"({current.vertex}, {current.weight})", end=" -> ")
                    current = current.next
                    if current == vertex.adj_list:
                        break
                print("Back to start")
            else:
                print("No edges.")

graph = WeightedDirectedGraph(4)

graph.add_edge(0, 1, 5)
graph.add_edge(1, 2, 3)
graph.add_edge(2, 3, 2)
graph.add_edge(3, 0, 4)
graph.display_graph()


     

     
   



