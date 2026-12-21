import _Choices as Choices
from copy import copy
import random

class Piece:
    '''Class for placing pieces on the board.'''
    
    def __init__(self, colour, type, x, y, id):
        self.colour = colour
        self.type = type
        self.pos = [x, y]
        
        self.id = id

class Board:
    '''Class which handles things directly on the board.'''
    
    def __init__(self, game_ref):
        self.game = game_ref
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.pieces_created = 0
    
    def display_board(self):
        '''Returns a string of the current board.'''
        
        board_string = ''
        if self.game.active_choices:
            for choice in self.game.active_choices:
                board_string += f"\n\n>> {choice.name} ({'Infinite' if choice.length == -2 else choice.length} Turns Left)\n   {choice.desc}"

        return board_string

    def get_tile(self, x, y):
        '''Returns the object currently on coordinate (x, y).'''
        
        if 0 <= x < 8 and 0 <= y < 8:
            return self.board[y][x]
        return None
    
    def random_tile(self, n=0, count=1):
        '''Returns a list of positions of tiles of type n which are occupied/unoccupied.
    n = 0: Both occupied and unoccupied.
    n = 1: Unoccupied only.
    n = 2: Occupied only.'''
        
        tiles = []
        for i in range(count):
            while True:                
                x, y = random.randint(0, 7), random.randint(0, 7)
                tile = self.get_tile(x, y)
                        
                if [x, y] not in tiles:
                    if n == 0:
                        tiles.append([x, y])
                        break
                    
                    elif n == 1 and tile == None:
                        tiles.append([x, y])
                        break
                    
                    elif n == 2 and tile != None:
                        tiles.append([x, y])
                        break
        
        return tiles
    
    def piece_count(self, colour='', type=''):
        '''Returns the number of pieces which fit the given requirements.
If both colour and type are a space, returns the number of empty squares.'''
        
        count = 0
        
        for x in range(8):
            for y in range(8):
                piece = self.get_tile(x, y)
                
                if piece != None:
                    valid = True
                    
                    if (colour) and (piece.colour.upper() not in colour.upper()):
                        valid = False
                    
                    if (type) and (piece.type.upper() not in  type.upper()):
                        valid = False
                    
                    count += 1 if valid else 0
                
                elif colour == ' ' == type:
                    count += 1
        
        return count

    def add_piece(self, _colour, _type, x, y):
        '''Adds a piece onto the board.'''
        
        self.board[y][x] = Piece(_colour, _type, x, y, self.pieces_created)
        self.pieces_created += 1

    def move_piece(self, start_x, start_y, dest_x, dest_y, affect_choices=True):
        '''Moves a piece from (start_x, start_y) to (dest_x, dest_y).'''
        
        piece = self.get_tile(start_x, start_y)
        destination = self.get_tile(dest_x, dest_y)
        
        if piece is None:
            return False
        
        if any((i < 0 or i > 7) for i in [start_x, start_y, dest_x, dest_y]):
            return False
            
        self.board[start_y][start_x] = None
        
        piece.pos = [dest_x, dest_y]
        self.board[dest_y][dest_x] = piece
        
        # Active Abilities
        if [start_x, start_y] == [dest_x, dest_y]:
            for choice in self.game.active_choices:
                match choice.name.lower():
                    case 'wololo':
                        if piece.colour == choice.other['colour'] and piece.type in 'PNBRV':
                            if self.piece_count('B' if piece.colour == 'W' else 'W', piece.type):
                                while True:
                                    pos = self.random_tile(2)[0]
                                    pos = self.get_tile(pos[0], pos[1])
                                    
                                    if pos.colour == ('B' if piece.colour == 'W' else 'W') and pos.type == piece.type:
                                        self.remove_piece(pos.pos[0], pos.pos[1])
                                        break
                                
                                self.game.active_choices.remove(choice)
                                break
                    
                    case 'airstrike':
                        if piece.colour == choice.other['colour']:
                            pos = []
                            
                            for x in range(8):
                                for y in (range(0, 4) if choice.other['colour'] == 'W' else range(5, 8)):
                                    if self.get_tile(x, y) == None:
                                        pos.append([x, y])
                            
                            pos = random.choice(pos)
                            self.add_piece('M', 'M', pos[0], pos[1])

                    case 'blink':
                        if piece.colour == choice.other['colour']:
                            if self.piece_count(' ', ' '):
                                pos = self.random_tile(1)[0]
                                
                                self.move_piece(start_x, start_y, pos[0], pos[1], affect_choices=False)
                                
                                self.game.active_choices.remove(choice)
                                break
                    
                    case 'fragmentation':
                        if piece.colour == choice.other['colour'] and piece.type in 'NBRQV':
                            self.remove_piece(start_x, start_y)
                            
                            pos = self.random_tile(1, min(self.piece_count(' ', ' '), 3))
                            for i in pos:
                                self.add_piece(choice.other['colour'], 'P', i[0], i[1])
                            
                            self.game.active_choices.remove(choice)
                            break
                    
                    case 'bail out':
                        if piece.colour == choice.other['colour'] and piece.type == 'K':
                            pos = []
                            
                            for x in range(8):
                                if self.get_tile(x, 7 if choice.other['colour'] == 'W' else 0) == None:
                                    pos.append(x)
                            
                            self.move_piece(piece.pos[0], piece.pos[1], random.choice(pos), (7 if choice.other['colour'] == 'W' else 0), False)
                            
                            self.game.active_choices.remove(choice)
                            break
                            
                    case 'lootboxes':
                        if random.randint(1, 100) <= 60:
                            piece.type = 'P'
                        
                        elif random.randint(1, 40) <= 25:
                            piece.type = 'B'
                        
                        elif random.randint(1, 15) <= 10:
                            piece.type = 'R'
                        
                        else:
                            piece.type = 'Q'
                        
                        break
                        
                    case 'living bomb':
                        if piece.colour == choice.other['colour']:
                            for i in self.game.BOMBEXPLOSIONRADIUS:
                                        if 0 <= piece.pos[0] + i[0] < 8 and 0 <= piece.pos[1] + i[1] < 8 and not (i[0] == 0 == i[1]):
                                            self.remove_piece(piece.pos[0] + i[0], piece.pos[1] + i[1])
                            
                            self.game.active_choices.remove(choice)
                            break
        
        if destination != None:
            # Check if guardian angel is active
            if self.piece_count(destination.colour, 'GA'):
                for x in range(8):
                    for y in range(8):
                        ga_piece = self.get_tile(x, y)
                        
                        if ga_piece != None and ga_piece.colour == destination.colour and ga_piece.type == 'GA':
                            self.remove_piece(x, y)
                            piece.colour = destination.colour
                            break
            
            # Check if piece is armoured
            if destination.id in self.game.armoured_pieces:
                self.board[dest_x][dest_y] = destination
                self.game.armoured_pieces.remove(destination.id)
            
            if affect_choices:
                # Capture-based effects
                for choice in self.game.active_choices:
                    match choice.name.lower():
                        case 'hot potato':
                            if destination.id in self.game.hotPotato_pieces:
                                choice.length = 7
                                
                                self.game.hotPotato_pieces[self.game.hotPotato_pieces.index(destination.id)] = piece.id
                        
                        case 'level up':
                            if destination.type in 'PNBRQ':
                                piece.type = 'PNBRQQ'['PNBRQQ'.index(piece.type) + 1]
                        
                        case 'soul link':
                            for x in range(8):
                                for y in range(8):
                                    _piece = self.get_tile(x, y)
                                    
                                    if _piece != None and _piece.type == destination.type:
                                        self.remove_piece(x, y)
                        
                        case 'down with the ship':
                            self.remove_piece(dest_x, dest_y)
                        
                        case 'kamikaze':
                            for i in self.game.BOMBEXPLOSIONRADIUS:
                                if 0 <= piece.pos[0] + i[0] < 8 and 0 <= piece.pos[1] + i[1] < 8:
                                    self.remove_piece(piece.pos[0] + i[0], piece.pos[1] + i[1])
                        
                        case 'necromancy':
                            pos = self.random_tile(1)[0]
                            self.add_piece('W' if self.game.turn == 1 else 'B', 'P', pos[0], pos[1])
                        
                        case 'vampirism':
                            piece.type = destination.type
                        
                        case 'second chance':
                            if random.randint(1, 2) == 1:
                                pos = self.random_tile(1)[0]
                                self.board[pos[0]][pos[1]] = destination
                        
                        case '+parry':
                            if random.random() < 0.25:
                                self.board[dest_x][dest_y] = destination
                        
                        case 'pistol':
                            if piece.type == 'P':
                                if abs(start_y - dest_y) == 1:
                                    self.board[start_x][start_y] = piece
                                    self.remove_piece(dest_x, dest_y)
                        
                        case 'summoning ritual':
                            self.game.active_choices.remove(self.game.get_choice('Summoning Ritual'))
                        
                        case 'curse of the tower':
                            for i in self.random_tile(1, 6):
                                self.add_piece('M', 'M', i[0], i[1])
                        
                        case 'killstreak':
                            self.game.total_turns -= 1; self.game.turn -= 1
                            self.game.choice_cooldown += (1 if self.game.choice_cooldown != 0 else 2)
            
            # Spawn a new cheese when one is captured
            if destination.type == 'C':
                pos = self.random_tile(1)[0]
                self.add_piece('C', 'C', pos[0], pos[1])
            
            # Kill any piece that lands on a pentacle
            if destination.type == 'PE':
                self.add_piece('PE', 'PE', piece.pos[0], piece.pos[1])
                
                if piece.colour == 'W':
                    self.game.white_sacrifices += 1
                
                elif piece.colour == 'B':
                    self.game.black_sacrifices += 1
            
            # Teleport any piece that lands on a portal
            if destination.type == 'PO':
                dest2 = self.random_tile(1)[0]
                self.move_piece(piece.pos[0], piece.pos[1], dest2[0], dest2[1], False)
                
                self.add_piece('PO', 'PO', destination.pos[0], destination.pos[1])
            
            # Promote any piece that lands on a chest
            if destination.type == 'TC':
                if random.random() >= 0.1:
                    piece.type = 'Q'
                
                else:
                    for i in self.game.BOMBEXPLOSIONRADIUS:
                        if 0 <= piece.pos[0] + i[0] < 8 and 0 <= piece.pos[1] + i[1] < 8:
                            self.remove_piece(piece.pos[0] + i[0], piece.pos[1] + i[1])
            
            # Claim bounty of any targeted piece
            if destination.id in self.game.targeted_pieces:
                piece.type = 'Q'
                
                self.game.total_turns -= 1; self.game.turn -= 1
                self.game.choice_cooldown += (1 if self.game.choice_cooldown != 0 else 2)
            
            # Kill all lovers if destination is a lover
            if destination.id in self.game.lover_pieces:
                for x in range(8):
                    for y in range(8):
                        piece = self.get_tile(x, y)
                        
                        if piece != None and piece.id in self.game.lover_pieces:
                            self.remove_piece(x, y)
                
                self.game.lover_pieces.clear()
        
        # Non-capture effects
        elif affect_choices:
            for choice in self.game.active_choices:
                match choice.name.lower():
                    case 'genocide':
                        self.remove_piece(dest_x, dest_y)
        
        # General movement effects
        if affect_choices:
            for choice in self.game.active_choices:
                match choice.name.lower():
                    case 'identity fraud':
                        if random.random() < 0.5:
                            pieces_list = list('PNBRQP')
                            
                            if piece.type in pieces_list:
                                piece.type = pieces_list[pieces_list.index(piece.type)+1]
                    
                    case 'glass cannon':
                        if piece.type == 'P':
                            self.remove_piece(dest_x, dest_y)
                    
                    case 'cardiac arrest':
                        if random.random() < 0.2:
                            self.remove_piece(dest_x, dest_y)
                    
                    case 'dead god cult':
                        if random.random() < 0.2:
                            self.add_piece(piece.colour, 'B', dest_x, dest_y)
                        
                    case 'russian roulette':
                        if random.randint(1, 6) == 1:
                            self.add_piece(piece.colour, 'Q', dest_x, dest_y)
                        
                        if random.randint(1, 6) == 1:
                            self.remove_piece(dest_x, dest_y)
                    
                    case 'slippery floor':
                        if random.randint(1, 3) == 1:
                            pos = self.random_tile(1)[0]
                            self.move_piece(piece.pos[0], piece.pos[1], pos[0], pos[1])
                    
                    case 'steamroller':
                            if piece.type == 'R':
                                if start_x != dest_x:
                                    for x in range(min(start_x, dest_x), max(start_x, dest_x) + 1):
                                        car_piece = self.get_tile(x, start_y)
                                        
                                        if car_piece is not None and car_piece.type == 'P':
                                            self.remove_piece(x, start_y)
                                
                                elif start_y != dest_y:
                                    for y in range(min(start_y, dest_y), max(start_y, dest_y) + 1):
                                        car_piece = self.get_tile(start_x, y)
                                        
                                        if car_piece is not None and car_piece.type == 'P':
                                            self.remove_piece(start_x, y)
        
        if destination != None and destination.type == 'M' and piece.type != 'A':
            for i in self.game.BOMBEXPLOSIONRADIUS:
                if 0 <= destination.pos[0] + i[0] < 8 and 0 <= destination.pos[1] + i[1] < 8:
                    self.remove_piece(destination.pos[0] + i[0], destination.pos[1] + i[1], 1)
        
        return True
    
    def remove_piece(self, x, y, detonate_mine=0):
        '''Removes a piece from the board.'''
        
        queue = [(x, y, detonate_mine)]
        checked = []
        
        while queue:
            x2, y2, detonate = queue.pop(0)
            if (x2, y2) in checked or not (0 <= x2 < 8 and 0 <= y2 < 8):
                continue
            
            checked.append((x2, y2))
        
            piece = self.get_tile(x2, y2)
            if piece == None or piece.id in self.game.res5_pieces + self.game.hobbAsc_pieces:
                continue
            
            self.board[y2][x2] = None
            
            if detonate and (piece.type == 'M' or detonate == 2):
                for i in self.game.BOMBEXPLOSIONRADIUS:
                    if 0 <= x2 + i[0] < 8 and 0 <= y2 + i[1] < 8:
                        
                        if self.get_tile(x2 + i[0], y2 + i[1]) != None:
                            queue.append((x2 + i[0], y2 + i[1], True))

    def setup(self):
        '''Automatically sets up the board as a normal chess board.'''
        
        self.board = [[None for _ in range(8)] for _ in range(8)]
        
        for pawn in range(8):
            self.add_piece('B', 'P', pawn, 1) 
            self.add_piece('W', 'P', pawn, 6)

        self.add_piece('B', 'R', 0, 0); self.add_piece('B', 'R', 7, 0)
        self.add_piece('B', 'N', 1, 0); self.add_piece('B', 'N', 6, 0)
        self.add_piece('B', 'B', 2, 0); self.add_piece('B', 'B', 5, 0)
        self.add_piece('B', 'Q', 3, 0); self.add_piece('B', 'K', 4, 0)

        self.add_piece('W', 'R', 0, 7); self.add_piece('W', 'R', 7, 7)
        self.add_piece('W', 'N', 1, 7); self.add_piece('W', 'N', 6, 7)
        self.add_piece('W', 'B', 2, 7); self.add_piece('W', 'B', 5, 7)
        self.add_piece('W', 'Q', 3, 7); self.add_piece('W', 'K', 4, 7)


class Game:
    '''Class which contains any variables / constants.'''
    
    def __init__(self):
        self.COLOURS = {
            'black': '\x1b[30m',
            'grey': '\x1b[90m',
            'dark_grey': '\x1b[90m' + '\x1b[2m',
            'white': '\x1b[37m',
            'red': '\x1b[31m'
        }
        self.BGCOLOURS = {
            'green': '\x1b[42m',
            'blue': '\x1b[44m',
            'pink': '\x1b[45m',
            'reset': '\x1b[49m' + '\x1b[0m'
        }
        self.PIECES = {
            'P': 'Pawn',
            'R': 'Rook',
            'N': 'Knight',
            'B': 'Bishop',
            'Q': 'Queen',
            'K': 'King',
            'V': 'Viking',
            'A': 'Rat',
            'C': 'Cheese',
            'S': 'Snake',
            'F': 'Forest',
            'H': 'Black Hole',
            'M': 'Mine',
            'PE': 'Pentacle',
            'WA': 'Statue',
            'NO': 'Nothing',
            'PO': 'Portal',
            'TC': 'Chest',
            'GA': 'Angel'
        }
        
        self.NUMERICCOORDS = {
            'A': 0,
            'B': 1,
            'C': 2,
            'D': 3,
            'E': 4,
            'F': 5,
            'G': 6,
            'H': 7
        }
        
        self.BOMBEXPLOSIONRADIUS = [[x, y] for x in range(-1, 2) for y in range(-1, 2)]
        self.SNAKEMOVEMENT = [[x, y] for x in range(-1, 2) for y in range(-1, 2)]
        
        # So many variables :skull:
        self.game_finished = False
        self.old_game = None 
        self.old_board = None
        
        self.CHOICES = Choices.choices()
        self.choice_frequency = 3
        self.choice_count = 3
        self.active_choices = []
        self.choice_cooldown = 0
        
        self.res5_pieces = []
        self.hobbAsc_pieces = []
        self.marked_pieces = []
        self.wwyw_tiles = []
        self.hotPotato_pieces = []
        self.horse_active = False
        self.track_pos = []
        self.white_sacrifices = 0
        self.black_sacrifices = 0
        self.targeted_pieces = []
        self.lover_pieces = []
        self.armoured_pieces = []
        
        self.dementia_game = None
        self.dementia_board = None
        
        self.promotion_rows = [0, 7]
        
        self.total_turns = 1
        self.turn = 1
    
    def get_choice(self, name):
        '''Returns choice with given name. Returns -1 if choice is not found.'''
        
        for choice in self.CHOICES:
            if choice.name.lower() == name.lower():
                return copy(choice)
        
        return -1