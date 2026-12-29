#interpreter
numbers = '1234567890'
class NormalVariableToken:
    def __init__(self, type):
        self.type = type
        
class AmbiguousVariableToken:
    def __init__(self, type, value):
        self.type = type
        self.value = value
        
    def locate_value(self):
        i = input("What value do you want all variables of this name to be: ")
        return i

class GraphLexer:
    def __init__(self, uinput):
        self.uinput = uinput
        self.idx = 0
        self.pos = self.uinput[self.idx]
        self.token_array_ls = []
        self.token_array_rs = []
        self.current_array = self.token_array_ls
        self.bracket_count = 0
        
    def move(self):
        self.idx += 1
        if self.idx < len(self.uinput): self.pos = self.uinput[self.idx]
        else: self.pos = None
        
    def raise_error(self, error_msg):
        raise ValueError(error_msg)
            
    def remove_irrelavent_chars(self):
        if self.pos == ' ':
            self.move()
    
    def parse_number(self):
        self.remove_irrelavent_chars()
        has_decimals = False
        token_cur = ''
        while (self.pos and self.pos in numbers) or self.pos == '.':
            if self.pos == '.' and not has_decimals: has_decimals = True
            elif self.pos == '.' and has_decimals: self.raise_error("there can only be one decimal in a number duh")
            
            
            token_cur += self.pos
            self.move()
        if not has_decimals: return int(token_cur)
        else: return float(token_cur)
            
        
    def filter_input(self):
        self.remove_irrelavent_chars()
        curr_num = self.pos

        if self.pos.upper() == 'X':
            #not done
            self.move()
            return NormalVariableToken(curr_num.lower())
        elif self.pos.upper() == 'Y':
            self.move()
            return AmbiguousVariableToken(curr_num.lower(), None)
        
        elif self.pos == '(':
            self.bracket_count += 1
            self.move()
            return curr_num
        elif self.pos == ')':
            self.bracket_count -= 1
            self.move()
            return curr_num
        
        elif self.pos == '=':
            self.current_array = self.token_array_rs
            self.move()
        elif self.pos in numbers: #works with all positive numbers
            return self.parse_number()
        
        elif self.pos == '-' and (self.uinput[self.idx-1] not in numbers or self.idx == 0): #negative
            self.move()
            return -self.parse_number()
        
        elif self.pos == '+' or self.pos == '-' or self.pos == '*' or self.pos == '/' or self.pos == '^':
            self.move()
            return curr_num
        else:
            self.raise_error(f"{self.pos} is not a valid character supported")
            
    
    def analyse(self):
        while self.pos is not None:
            curr_char = self.filter_input()
            if curr_char: self.current_array.append(curr_char)
            
        if self.bracket_count != 0:
            self.raise_error("Brackets not equal on either side")
        return self.token_array_ls, self.token_array_rs
    
class GraphParser:
    def __init__(self, full_input):
        self.side = 0
        self.full_input = full_input
        self.lexed_input = self.full_input[self.side]
        self.numerical_output_left = 0
        self.numerical_output_right = 0
        self.current_numerical_output = self.numerical_output_left
        self.idx = 0
        self.char = self.lexed_input[self.idx]
        
    def move(self):
        self.idx += 1
        if self.idx < len(self.lexed_input):
            self.char = self.lexed_input[self.idx]
            
            
    def switch(self):
        if self.current_numerical_output == self.numerical_output_left: self.current_numerical_output = self.numerical_output_right
        else: self.current_numerical_output = self.numerical_output_left
        
        self.side = (self.side+1)%2
        self.lexed_input = self.full_input[self.side]
        
        self.idx = 0
        self.char = self.lexed_input[self.idx]
        
    def parse_factor(self):
        token = self.char
        if self.char == '(':
            self.move()
            node = self.parse_add_minus()
            if self.char == ')':
                self.move()
                return node
            else: raise Exception("Brackets incorrect")
            
        elif hasattr(self.char, 'type'): #a variable
            self.move()
            return token
            
        self.move()
        return token
    
    def parse_indicies(self):
        left = self.parse_factor()
        while self.char == "^":
            op = self.parse_factor()
            right = self.parse_factor()
            left = [left, op, right]
        return left
    
    
    def parse_mul_div(self):
        left = self.parse_indicies()
        while self.char in ['*', '/']:
            op = self.parse_indicies()
            right = self.parse_indicies()
            
            left = [left, op, right]
            
        return left
    
    def parse_add_minus(self):
        left = self.parse_mul_div()
        while self.char in ['+', '-']:
            op = self.parse_mul_div()
            right = self.parse_mul_div()
            
            left = [left, op, right]

        return left
    
    
    
    def parse_both_sides(self):
        left_side = self.parse_add_minus()
        print(left_side, 'left side')
        self.switch()
        right_side = self.parse_add_minus()
        print(right_side)
        self.switch()
        
        return left_side, right_side
    
class GraphInterpreter:
    def __init__(self, parsed_input):
        self.parsed_input = parsed_input
        print("PARSED INPUT: ", self.parsed_input)
    
    def interpret_text(self, textual_input):
        while isinstance(textual_input[0], list):
            print(textual_input[0], textual_input, 'ti0')
            self.interpret_text(textual_input[0])
        while isinstance(textual_input[2], list):
        #     self.interpret_text(textual_input[1])
            
            pass

        
        
        
            
            
graph1 = GraphLexer(input("Input equation: "))
lexed_input = graph1.analyse()
parser = GraphParser(lexed_input)
parsed_inputted = parser.parse_both_sides()
interpret = GraphInterpreter(parsed_inputted[0])
interpret.interpret_text(interpret.parsed_input)


            
                
                