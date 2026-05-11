#4
def enumerate_parentheses(operands):
    if len(operands) == 1:
        return [operands[0]]
    
    if len(operands) == 2:
        return [[operands[0], operands[1]]]
        
    results = []
    for i in range(1, len(operands)):
        left_side = enumerate_parentheses(operands[:i])
        right_side = enumerate_parentheses(operands[i:])
        
        for left in left_side:
            for right in right_side:
                results.append([left, right])
                
    return results

#7
Self.titles = ["A1: 50x10", "A2: 10x25", "A3: 25x45", "A4: 45x8"] # type: ignore

#8
def add_ops_range(self):
    n = len(self.table)
    for i in range(n):
        for j in range(i + 1, n):
            self.table[i][j] = {"range": (i, j)}

#9

def calculate_one_multiplication_cost(self):
    n = len(self.table)
    for i in range(n - 1):
        j = i + 1
        m1_rows, m1_cols = self.dims[i]
        m2_rows, m2_cols = self.dims[j]
        
        cost = m1_rows * m1_cols * m2_cols
        self.table[i][j]["cost"] = cost
        self.table[i][j]["ops"] = f"A{i+1} x A{j+1}"

#10
def calculate_multiplication_cost(self, num_multiplications):
    n = len(self.table)
    for i in range(n - num_multiplications):
        j = i + num_multiplications
        min_cost = float('inf')
        best_split = ""

        for k in range(i, j):
            left_cost = self.table[i][k].get("cost", 0)
            right_cost = self.table[k + 1][j].get("cost", 0)
            
            m1_rows = self.dims[i][0]
            split_cols = self.dims[k][1]
            m2_cols = self.dims[j][1]
            
            current_cost = left_cost + right_cost + (m1_rows * split_cols * m2_cols)

            if current_cost < min_cost:
                min_cost = current_cost
                left_ops = self.table[i][k].get("optimized", f"A{i+1}")
                right_ops = self.table[k + 1][j].get("optimized", f"A{j+1}")
                best_split = f"({left_ops}x{right_ops})"

        self.table[i][j]["cost"] = min_cost
        self.table[i][j]["optimized"] = best_split

#11

def solve_matrix_chain(self):
    n = len(self.table)
    for num_multiplications in range(1, n):
        self.calculate_multiplication_cost(num_multiplications)