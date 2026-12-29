class Board:
    def __init__(self):
        self.turn = 0
        self.pieces = {
            Rook(1,1,self): "R", Knight(2,1,self): "N", Bishop(3,1,self): "B", Queen(4,1,self): "Q",
            King(5,1,self): "K", Bishop(6,1,self): "B", Knight(7,1,self): "N", Rook(8,1,self): "R",

            Pawn(1,2,self): "P", Pawn(2,2,self): "P", Pawn(3,2,self): "P", Pawn(4,2,self): "P",
            Pawn(5,2,self): "P", Pawn(6,2,self): "P", Pawn(7,2,self): "P", Pawn(8,2,self): "P",

            Pawn(1,7,self): "p", Pawn(2,7,self): "p", Pawn(3,7,self): "p", Pawn(4,7,self): "p",
            Pawn(5,7,self): "p", Pawn(6,7,self): "p", Pawn(7,7,self): "p", Pawn(8,7,self): "p",

            Rook(1,8,self): "r", Knight(2,8,self): "n", Bishop(3,8,self): "b", Queen(4,8,self): "q",
            King(5,8,self): "k", Bishop(6,8,self): "b", Knight(7,8,self): "n", Rook(8,8,self): "r"
        }
        self.piece = None

    
    def raise_error(self, error_msg):
        raise Exception(error_msg)
    
    def findkey_fromvalue(self, tobe_found):
        for finder_k, finder_v in self.pieces.items():
            if finder_v == tobe_found:
                return finder_k
    
    def find_piece(self):
        original_x, original_y = int(input("State original x")), int(input("State original y"))
        
        piece = self.pieces[(original_x, original_y)]
        if piece.islower() and not self.turn or piece.isupper() and self.turn:
            self.raise_error("You are trying to move an invalid piece")
        self.piece = piece
    
    
    def increment_turn(self):
        self.turn = (self.turn+1)%2
        
class Piece:
    def __init__(self, x, y, board: Board):
        self.x = x
        self.y = y
        self.board = board
        
    def check_destination(self, to_x, to_y):
        if (to_x, to_y) in self.board.pieces:
            # checking if it is a capture or an error
            if (self.board.turn == 0 and self.board.pieces.get((to_x, to_y)).islower() or self.board.turn == 1 and self.board.pieces.get((to_x, to_y)).isupper()):
                self.board.raise_error("Requested square occupied by your own piece: invalid move")


class Bishop(Piece):
    def __init__(self, x: int, y: int, board: Board):
        super().__init__(x, y, board)
        
    def accept_position(self, to_x: int, to_y: int):
        self.check_destination(to_x, to_y)
        
        v1 = [self.x-to_x, self.y-to_y]
        if abs(v1[0]/v1[1])%1:
            self.board.raise_error("You are trying to move your bishop to an invalid square!")
            
class Knight(Piece):
    def __init__(self, x: int, y: int, board: Board):
        super().__init__(x, y, board)
        
    def accept_position(self, to_x: int, to_y: int):
        if not (abs(self.x-to_x) == 1 and abs(self.y-to_y) == 2) or (abs(self.x-to_x) == 2 and abs(self.y-to_y) == 1):
            self.board.raise_error("You are trying to move your knight to an invalid square!")
        self.check_destination(to_x, to_y)
            
class Rook(Piece):
    def __init__(self, x: int, y: int, board: Board):
        super().__init__(x, y, board)
        
    def accept_position(self, to_x: int, to_y: int):
        if self.x != to_x and self.y != to_y:
            self.board.raise_error("Invalid move")

        self.check_destination(to_x, to_y)
            
            # later on check if move is not in the same square as where the piece was
            
class Queen(Piece):
    def __init__(self, x: int, y: int, board: Board):
        super().__init__(x, y, board)
        
    def accept_position(self, to_x: int, to_y: int):
        v1 = [self.x-to_x, self.y-to_y]
        if abs(v1[0]/v1[1])%1 or self.x != to_x and self.y != to_y:
            self.board.raise_error("Invalid move")
            
        self.check_destination(to_x, to_y)
        
class Pawn(Piece):
    def __init__(self, x, y, board):
        super().__init__(x, y, board)
        
    
        
class King(Piece):
    def __init__(self, x, y, board):
        super().__init__(x, y, board)
        
board1 = Board()