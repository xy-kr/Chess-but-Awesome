import threading, fnmatch, random, time, os
import pygame as py

from copy import copy, deepcopy
from pathlib import Path

import _Game as Game
import _Choices as Choices

BOARD_SIZE = 800
PIECE_SIZE = BOARD_SIZE / 8

# Initialise variables and board
G = Game.Game()
board = Game.Board(G)
board.setup()

def clear():
    os.system('cls')
    print('\n'*100)

clear()
seed = input('Enter seed: (Leave blank for random)\n>> ')
random.seed(seed if seed else random.randint(1, 99999999))

close_board = False
def board_thread():
    global screen, win
    
    py.init()
    win = py.Window('Chess but Awesome', size=(BOARD_SIZE, BOARD_SIZE))
    win.always_on_top = True
    win.resizable = False
    win.focus()
    screen = win.get_surface()
    
    base_dir = Path(__file__).resolve().parent
    image_path = base_dir / 'images'
    
    def add_image(file, size, pos):
        image = py.image.load(image_path / file)
        image = py.transform.scale(image, (size, size))
        screen.blit(image, (pos[0]*PIECE_SIZE, pos[1]*PIECE_SIZE))
    
    running = True
    try:
        while running and not close_board:
            for event in py.event.get():
                if event.type == py.QUIT:
                    running = False
            
            add_image('board.png', BOARD_SIZE, [0, 0])
            
            for x in range(8):
                for y in range(8):
                                        
                    if [x, y] in G.wwyw_tiles:
                        add_image('wwyw.png', PIECE_SIZE, [x, y])
                    
                    piece = board.get_tile(x, y)
                    
                    if G.track_pos != None and y in G.track_pos:
                        add_image('railway.png', PIECE_SIZE, [x, y])
                    
                    if piece != None:
                        if piece.id in G.res5_pieces + G.hobbAsc_pieces:
                            add_image('invincibility.png', PIECE_SIZE, [x, y])
                        
                        if piece.id in G.marked_pieces:
                            add_image('marked.png', PIECE_SIZE, [x, y])
                        
                        if piece.id in G.hotPotato_pieces:
                            add_image('hot_potato.png', PIECE_SIZE, [x, y])
                        
                        piece_image = str(image_path / piece.colour.lower()) + '_' + G.PIECES[piece.type].lower() + '.png'
                        
                        if 'where are my glasses?' in [choice.name.lower() for choice in G.active_choices]:
                            if piece.colour in 'WB':
                                piece_image = str(image_path / piece.colour.lower()) + '_square.png'
                                
                        add_image(piece_image, PIECE_SIZE, [x, y])
                        
                        if piece.id in G.targeted_pieces:
                            add_image('target.png', PIECE_SIZE, [x, y])
                        
                        if piece.id in G.lover_pieces:
                            add_image('lover.png', PIECE_SIZE, [x, y])
                        
                        if piece.id in G.armoured_pieces:
                            add_image('armoured.png', PIECE_SIZE, [x, y])
            
            if G.horse_active:
                add_image('horse.png', BOARD_SIZE, [0, 0])
            
            if picking_choice:
                add_image('pick_choice.png', BOARD_SIZE, [0, 0])
            
            win.flip()
    
    except KeyboardInterrupt:
        py.quit()
        return 0
    
    py.quit()
    return 0

picking_choice = False

show_board = threading.Thread(target=board_thread)
show_board.start()

while not G.game_finished:
    try:
        # Check if a white and black king exists
        white_king_exists = False
        black_king_exists = False
        
        if board.piece_count(colour='W', type='K') >= 1:
            white_king_exists = True
        
        if board.piece_count(colour='B', type='K') >= 1:
            black_king_exists = True
        
        # If one player does not have a king, the game ends
        if not all([white_king_exists, black_king_exists]):
            G.game_finished = True
            continue
        
        # Get coords of piece to move
        moved = False
        while not moved:
            clear()
            
            print(board.display_board())
            print(f'\nIt is {"WHITE" if G.turn == 1 else "BLACK"}\'s turn.')
            
            choice = input('Enter the coordinate of the piece you would like to move:\n>> ').upper()
            user_input = list(choice)
            
            if choice == 'UNDO':
                if G.old_board != None and G.active_choices != None:
                    board.board = deepcopy(G.old_board)
                    G = deepcopy(G.old_game)
                    board.game = G
            
            if len(user_input) == 2 and user_input[0] in 'ABCDEFGH' and user_input[1] in '12345678':
                user_input[0] = G.NUMERICCOORDS[user_input[0]]
                user_input[1] = 8 - int(user_input[1])
                
                if board.get_tile(user_input[0], user_input[1]) != None:
                    if board.get_tile(user_input[0], user_input[1]).colour in [('W' if G.turn == 1 else 'B'), 'WB']:
                        
                        start_coords = user_input
                        selected_piece = board.get_tile(start_coords[0], start_coords[1])
                        
                        # Get coords of destination
                        while not moved:
                            clear()
                            
                            print(board.display_board())
                            print(f'\nIt is {"WHITE" if G.turn == 1 else "BLACK"}\'s turn.')
                            
                            user_input = list(input(f'\nSelected the {G.PIECES[selected_piece.type].upper()} at {choice}.\nEnter the coordinate of the piece you would like to move:\n>> ').upper())
                            if user_input == []:
                                break
                            
                            if len(user_input) == 2 and user_input[0] in 'ABCDEFGH' and user_input[1] in '12345678':
                                user_input[0] = G.NUMERICCOORDS[user_input[0]]
                                user_input[1] = 8 - int(user_input[1])
                                
                                dest_coords = user_input
                                
                                G.old_game = deepcopy(G)
                                G.old_board = deepcopy(board.board)
                                
                                board.move_piece(start_coords[0], start_coords[1], dest_coords[0], dest_coords[1])
                                moved = True
        
        choices = copy(G.active_choices)
        for choice in choices:
            choice.length -= 1 if choice.length != -2 else 0
            
            if choice.length == -1:
                # Expiry-based effects
                match choice.name.lower():
                    case 'hot potato':
                        for i in G.hotPotato_pieces:
                            for x in range(8):
                                for y in range(8):
                                    piece = board.get_tile(x, y)
                                    
                                    if piece != None and piece.id == i:
                                        for i in G.BOMBEXPLOSIONRADIUS:
                                            if 0 <= piece.pos[0] + i[0] < 8 and 0 <= piece.pos[1] + i[1] < 8:
                                                board.remove_piece(piece.pos[0] + i[0], piece.pos[1] + i[1], True)
                        
                        G.hotPotato_pieces.clear()
                    
                    case 'flammable gas':
                        [[x, y] for x in range(-1, 2) for y in range(-1, 2)]
                    
                    case 'the trolley problem':
                        for i in G.track_pos:
                            for x in range(8):
                                board.remove_piece(x, i)
                        
                        G.track_pos = []
                    
                    case 'an offering':
                        for i in range(2):
                            if board.piece_count('B' if i else 'W', 'PNBRQV') >= 1:
                                for _ in range(min(board.piece_count('B' if i else 'W', 'PNBRQV'), G.white_sacrifices if i else G.black_sacrifices)):
                                    while True:
                                        pos = board.random_tile(2)[0]
                                        piece = board.get_tile(pos[0], pos[1])
                                        
                                        if piece != None and piece.colour == ('B' if i else 'W') and piece.type != 'K':
                                            board.remove_piece(pos[0], pos[1])
                                            break
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                if piece != None and piece.colour == 'PE' == piece.type:
                                    board.remove_piece(x, y)
                    
                    case 'weeping angel':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'WA':
                                    board.remove_piece(x, y)
                    
                    case 'resistance v':
                        G.res5_pieces = []
                    
                    case 'hobbit ascendance':
                        G.hobbAsc_pieces = []
                    
                    case 'watch where you walk':
                        for i in G.wwyw_tiles:
                            board.remove_piece(i[0], i[1])
                        
                        G.wwyw_tiles.clear()
                        
                    case 'from the grave':
                        piece = board.random_tile(1)[0]
                        board.add_piece(choice.other['colour'], 'Q', piece[0], piece[1])
                    
                    case 'impending doom':
                        for x in range(8):
                            for y in range(8):
                                board.remove_piece(x, y)
                    
                    case 'summoning ritual':
                        piece = board.random_tile(1)[0]
                        board.add_piece('B' if G.turn % 2 == 1 else 'W', 'Q', piece[0], piece[1])
                    
                    case 'free will':
                        G.choice_count -= 1
                    
                    case '1984':
                        G.choice_count += 1
                    
                    case 'chaos':
                        G.choice_frequency = 3
                    
                    case 'speedrunning':
                        G.promotion_rows = [0, 7]
                    
                    case 'evil and intimidating horse':
                        G.horse_active = False
                    
                    case 'dementia':
                        choices = deepcopy(G.active_choices)
                        
                        board.board = deepcopy(G.dementia_board)
                        G = deepcopy(G.dementia_game)
                        
                        G.active_choices = choices
                        board.game = G
                        
                        G.dementia_board = None
                        G.dementia_game = None
                
                G.active_choices.remove(choice)
        
        # Choice time!!
        if G.total_turns % G.choice_frequency == 0 and G.choice_cooldown == 0:
            picking_choice = True
            
            choices = []
            
            for i in range(G.choice_count):
                while True:
                    selected_choice = copy(random.choice(G.CHOICES))
                    
                    if isinstance(selected_choice.length, list):
                        selected_choice.length = random.randint(selected_choice.length[0], selected_choice.length[1])
                    
                    if selected_choice.name not in [i.name for i in choices + G.active_choices]:
                        choices.append(selected_choice)
                        break
            
            picked_choice = False
            while not picked_choice:
                clear()
                
                print(f'''{'BLACK' if G.turn % 2 == 0 else 'WHITE'}, pick one of the following:\n''')
                for i, choice in enumerate(choices, start=1):
                    print(f'''{i}. {choice.name} ({(str(choice.length) + ' turns') if max(1, choice.length) == choice.length else 'Instant' if choice.length == 0 else 'Permanent'})\n   {choice.desc}\n''')
                    
                choice = input('>> ') + '_.'
                if choice[0] in [str(i) for i in range(1, G.choice_count+1)]:
                    choice = int(choice[0]) - 1
                    picked_choice = True
                
                elif choice.split('_')[0] == 'd':
                    if G.get_choice(choice.split('_')[1]) != -1:
                        picked_choice = True
            
            if isinstance(choice, str) and choice.split('_')[0] == 'd':
                selected_choice = copy(G.get_choice(choice.split('_')[1]))
                
                if isinstance(selected_choice.length, list):
                    selected_choice.length = random.randint(selected_choice.length[0], selected_choice.length[1])
            else:
                selected_choice = choices[choice]
            
            if not isinstance(selected_choice, list):
                selected_choice = [selected_choice]
            
            for current_choice in copy(G.active_choices):
                if current_choice.name.lower() == 'double or nothing':
                    
                    # This was googled (the original broke)
                    selected_choice.extend([copy(i) for i in selected_choice])
                    
                    G.active_choices.remove(current_choice)
            
            for current_choice in copy(selected_choice):
                if current_choice.name == 'THE MIMIC!!!!':
                    while True:
                        new_choice = copy(random.choice(G.CHOICES))
                        
                        if isinstance(new_choice.length, list):
                            new_choice.length = random.randint(new_choice.length[0], new_choice.length[1])
                        
                        if new_choice.name not in [i.name for i in G.active_choices]:
                            selected_choice.append(new_choice)
                            selected_choice.remove(current_choice)
                            break
                    
                    continue
            
                if current_choice.name == 'Pandora\'s Box':
                    for _ in range(random.randint(2, 5)):
                        while True:
                            new_choice = copy(random.choice(G.CHOICES))
                            
                            if isinstance(new_choice.length, list):
                                new_choice.length = random.randint(new_choice.length[0], new_choice.length[1])
                            
                            if new_choice.name not in [i.name for i in G.active_choices]:
                                selected_choice.append(new_choice)
                                break
                    
                    selected_choice.remove(current_choice)
            
            for current_choice in selected_choice:
                G.active_choices.append(current_choice)
                
                match current_choice.name.lower():
                    case 'hot potato':
                        if board.piece_count(type='NBRQ'):
                            while True:
                                piece = board.random_tile(2)[0]
                                piece = board.get_tile(piece[0], piece[1])
                                
                                if piece.type in 'NBRQ' and piece.colour in 'WB':
                                    G.hotPotato_pieces.append(piece.id)
                                    break
                    
                    case 'sagittarius a*':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(n=1, count=1)[0]
                            board.add_piece('H', 'H', pos[0], pos[1])
                    
                    case 'sinkhole':
                        for x in [3, 4]:
                            for y in [3, 4]:
                                board.add_piece('NO', 'NO', x, y)
                    
                    case 'absolute bliss':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(n=1, count=1)[0]
                            board.add_piece('M', 'M', pos[0], pos[1])
                    
                    case 'minesweeper':
                        mine_count = random.randint(2, 5)
                        for i in board.random_tile(n=1, count=min(board.piece_count(' ', ' '), random.randint(2, 5))):
                            board.add_piece('M', 'M', i[0], i[1])
                    
                    case 'flammable gas':
                        G.BOMBEXPLOSIONRADIUS = [[x, y] for x in range(-2, 3) for y in range(-2, 3)]
                    
                    case 'ragnarok':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    board.add_piece(piece.colour, 'V', piece.pos[0], piece.pos[1])
                    
                    case 'divine protection':
                        if board.piece_count(' ', ' ') >= 2:
                            pos = board.random_tile(1, 2)
                            board.add_piece('W', 'GA', pos[0][0], pos[0][1])
                            board.add_piece('B', 'GA', pos[1][0], pos[1][1])
                    
                    case 'schrodinger\'s piece':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1, 1)[0]
                            board.add_piece('WB', random.choice('PNBRQ'), pos[0], pos[1])
                    
                    case 'bomb defusal expert':
                        if board.piece_count(' ', ' ') >= 2:
                            positions = board.random_tile(n=1, count=2)

                            pos1, pos2 = positions[0], positions[1]

                            board.add_piece('A', 'A', pos1[0], pos1[1])
                            board.add_piece('C', 'C', pos2[0], pos2[1])
                    
                    case 'original sin':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('S', 'S', pos[0], pos[1])
                    
                    case 'bone meal':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('F', 'F', pos[0], pos[1])
                    
                    case 'the trolley problem':
                        if len(G.track_pos) < 4:
                            while True:
                                pos = random.randint(2, 5)
                                
                                if pos not in G.track_pos:
                                    G.track_pos.append(pos)
                                    break
                    
                    case 'an offering':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('PE', 'PE', pos[0], pos[1])
                    
                    case 'weeping angel':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('WA', 'WA', pos[0], pos[1])
                    
                    case 'the rift':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('PO', 'PO', pos[0], pos[1])
                    
                    case 'love island':
                        if board.piece_count('WB', 'PNBRQV') >= 3:
                            for _ in range(min(board.piece_count('WB', 'PNBRQV'), random.randint(3, 5))):
                                while True:
                                    piece = board.random_tile(2)[0]
                                    piece = board.get_tile(piece[0], piece[1])
                                    
                                    if piece.colour in 'WB' and piece.type in 'PNBRQV' and piece.id not in G.lover_pieces:
                                        G.lover_pieces.append(piece.id)
                                        break
                    
                    case 'fortification':
                        if board.piece_count('W' if G.turn % 2 == 1 else 'B', 'PNBRQV'):
                            while True:
                                piece = board.random_tile(2)[0]
                                piece = board.get_tile(piece[0], piece[1])
                                
                                if piece.colour in 'W' if G.turn % 2 == 1 else 'B' and piece.type in 'PNBRQV' and piece.id not in G.armoured_pieces:
                                    G.armoured_pieces.append(piece.id)
                                    break
                    
                    case 'switcharoo':
                        if board.piece_count() >= 2:
                            pieces = board.random_tile(n=2, count=2)
                            piece1 = board.get_tile(pieces[0][0], pieces[0][1])
                            piece2 = board.get_tile(pieces[1][0], pieces[1][1])
                            
                            piece1.pos, piece2.pos = piece2.pos, piece1.pos
                            
                            for piece in [piece1, piece2]:
                                board.add_piece(piece.colour, piece.type, piece.pos[0], piece.pos[1])
                    
                    case 'mind control':
                        if board.piece_count('B' if G.turn % 2 == 1 else 'W', ''):
                            while True:
                                pos = board.random_tile(2)[0]
                                piece = board.get_tile(pos[0], pos[1])
                                
                                if piece.colour == ('B' if G.turn % 2 == 1 else 'W') and piece.type != 'K':
                                    piece.colour = 'W' if G.turn % 2 == 1 else 'B'
                                    break
                    
                    case 'wololo':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'airstrike':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'blink':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'fragmentation':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'bail out':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'resistance v':
                        if board.piece_count('W' if G.turn % 2 == 1 else 'B', 'PNBRQV') >= 2:
                            while True:
                                pieces = board.random_tile(n=2, count=2)
                                pieces = [board.get_tile(i[0], i[1]) for i in pieces]
                            
                                if all([(piece.colour == 'W' if G.turn % 2 == 1 else 'B') for piece in pieces]):
                                    if all([(piece.type != 'K') for piece in pieces]):
                                        
                                        for piece in pieces:
                                            G.res5_pieces.append(piece.id)
                                        
                                        break
                    
                    case 'standoff':
                        if board.piece_count('', 'PNBRQV') >= 2:
                            while True:
                                pieces = board.random_tile(n=2, count=2)
                                pieces = [board.get_tile(i[0], i[1]) for i in pieces]
                                
                                if all([(piece.type != 'K' and piece.colour in 'WB') for piece in pieces]):
                                    if pieces[0].colour != pieces[1].colour:
                                    
                                        for piece in pieces:
                                            G.marked_pieces.append(piece.id)
                                        
                                        break
                    
                    case 'wanted!':
                        if board.piece_count('B' if G.turn % 2 == 1 else 'W', 'PNBRQV'):
                            while True:
                                piece = board.random_tile(n=2, count=1)[0]
                                piece = board.get_tile(piece[0], piece[1])
                                
                                if piece.type != 'K' and piece.colour == 'B' if G.turn % 2 == 1 else 'W':
                                    G.targeted_pieces.append(piece.id)
                                    break
                    
                    case 'march of the pawnguins':
                        moved_pieces = []
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    if piece.id not in moved_pieces:

                                        if piece.colour == 'W':
                                            if board.get_tile(x, y-1) == None:
                                                board.move_piece(x, y, x, y-1)
                                                
                                                moved_pieces.append(piece.id)
                                        else:
                                            if board.get_tile(x, y+1) == None:
                                                board.move_piece(x, y, x, y+1, False)
                                            
                                                moved_pieces.append(piece.id)
                    
                    case 'gravity' | 'inverted gravity':
                        for _ in range(8):
                            moved_pieces = []
                            offset = 1 if current_choice.name.lower() == 'gravity' else -1
                            
                            for x in range(8):
                                for y in range(8 - offset):
                                    piece = board.get_tile(x, y)
                                    
                                    if piece != None and piece not in moved_pieces and board.get_tile(x, y+offset) == None:
                                        board.move_piece(x, y, x, y+offset, False)
                                        moved_pieces.append(piece)
                    
                    case 'hobbit dance':
                        pawns = []
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P' and piece.id not in pawns:
                                    pawns.append(piece.id)
                                    
                                    pos = board.random_tile(1)[0]
                                    board.move_piece(x, y, pos[0], pos[1], False)
                    
                    case 'hobbit conglomerate':
                        pawns = []
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                    
                                if piece != None and piece.type == 'P' and piece.colour == 'W' if G.turn % 2 == 1 else 'B':
                                    pawns.append([x, y])
                        
                        for i in random.sample(pawns, 4):
                            board.remove_piece(i[0], i[1])
                        
                        for i in random.sample(pawns, 1):
                            board.add_piece('W' if G.turn % 2 == 1 else 'B', 'Q', i[0], i[1])
                    
                    case 'hobbit tragedy':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    board.remove_piece(x, y)
                    
                    case 'hobbit revolution':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type not in 'PK' and piece.colour in ['W', 'B']:
                                    board.add_piece(piece.colour, 'P', piece.pos[0], piece.pos[1])
                    
                    case 'hobbit undercover':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    board.add_piece(piece.colour, random.choice(['R', 'B', 'N']), piece.pos[0], piece.pos[1])
                    
                    case 'hobbit ascendance':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    G.hobbAsc_pieces.append(piece.id)
                    
                    case 'medival war':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type not in 'NK' and piece.colour in ['W', 'B']:
                                    board.add_piece(piece.colour, 'N', piece.pos[0], piece.pos[1])
                    
                    case 'the crusades':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type not in 'BK' and piece.colour in ['W', 'B']:
                                    board.add_piece(piece.colour, 'B', piece.pos[0], piece.pos[1])
                    
                    case 'metropolis':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type not in 'RK' and piece.colour in ['W', 'B']:
                                    board.add_piece(piece.colour, 'R', piece.pos[0], piece.pos[1])
                    
                    case 'the lottery':
                        if random.randint(1, 100) == 1:
                            for x in range(8):
                                for y in range(8):
                                    piece = board.get_tile(x, y)
                                    
                                    if piece != None and piece.type not in 'QK' and piece.colour == 'W' if G.turn % 2 == 1 else 'B':
                                        board.add_piece(piece.colour, 'Q', piece.pos[0], piece.pos[1])
                    
                    case 'watch where you walk':
                        G.wwyw_tiles = board.random_tile(0, 5)
                    
                    case 'treasure chest':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1)[0]
                            board.add_piece('TC', 'TC', pos[0], pos[1])
                    
                    case 'row swap':
                        columns = [random.randint(0, 7), random.randint(0, 7)]
                        board.board[columns[0]], board.board[columns[1]] = board.board[columns[1]], board.board[columns[0]]
                    
                    case 'the roooooook':
                        if board.piece_count(' ', ' '):
                            pos = board.random_tile(1, 1)[0]
                            board.add_piece('W' if G.turn % 2 == 1 else 'B', 'R', pos[0], pos[1])
                    
                    case 'sacrifice the rook':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'R':
                                    board.remove_piece(x, y)
                    
                    case 'regicide':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'Q':
                                    board.remove_piece(x, y)
                    
                    case '45-degree rotation':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type in 'RB':
                                    board.add_piece(piece.colour, ('R' if piece.type == 'B' else 'B'), x, y)
                    
                    case 'they deserved it':
                        if board.piece_count(' ', ' '):
                            while True:
                                pos = board.random_tile(2, 1)[0]
                                
                                if board.get_tile(pos[0], pos[1]).type != 'K':
                                    break
                            
                            board.remove_piece(pos[0], pos[1])
                    
                    case 'promotion':
                        pawns = []
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type == 'P':
                                    pawns.append(piece)
                        
                        if len(pawns) >= 2:
                            for pawn in random.sample(pawns, min(len(pawns), random.randint(2, 4))):
                                board.add_piece(pawn.colour, 'N', pawn.pos[0], pawn.pos[1])
                    
                    case 'general election':
                        if board.piece_count('', 'PNBRQV'):
                            while True:
                                pos = board.random_tile(2, 1)[0]
                                
                                if board.get_tile(pos[0], pos[1]).type not in 'KQ':
                                    break
                            
                            piece = board.get_tile(pos[0], pos[1])
                            board.add_piece(piece.colour, 'Q', pos[0], pos[1])
                    
                    case 'the royal family':
                        if board.piece_count(' ', ' ') >= 2:
                            tiles = board.random_tile(1, 2)
                            
                            for i in tiles:
                                board.add_piece('W' if tiles.index(i) else 'B', 'K', i[0], i[1])
                    
                    case 'from the grave':
                        current_choice.other['colour'] = 'B' if G.turn % 2 == 1 else 'W'
                        
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.colour == ('B' if G.turn % 2 == 1 else 'W') and piece.type == 'Q':
                                    board.remove_piece(x, y)
                    
                    case 'nuke':
                        piece = board.random_tile(n=2, count=1)[0]
                        
                        for i in G.BOMBEXPLOSIONRADIUS:
                            if 0 <= piece[0] + i[0] < 8 and 0 <= piece[1] + i[1] < 8:
                                board.remove_piece(piece[0] + i[0], piece[1] + i[1], True)
                    
                    case 'gambling':
                        if random.random() < 0.5 and board.piece_count(' ', ' '):
                            piece = board.random_tile(1)[0]
                            board.add_piece('W' if G.turn % 2 == 1 else 'B', 'R', piece[0], piece[1])
                        
                        if random.random() < 0.25 and board.piece_count(' ', ' '):
                            piece = board.random_tile(1)[0]
                            board.add_piece('B' if G.turn % 2 == 1 else 'W', 'R', piece[0], piece[1])
                    
                    case 'the rapture':
                        if board.piece_count('WBMHFS', 'PNBRQV') >= 2:
                            pieces = []
                            
                            for x in range(8):
                                for y in range(8):
                                    piece = board.get_tile(x, y)
                                    
                                    if piece != None and piece.colour in 'WBMHFS' and piece.type != 'K':
                                        pieces.append([x, y])
                            
                            for piece in random.sample(pieces, len(pieces) // 2):
                                board.remove_piece(piece[0], piece[1])
                    
                    case 'living bomb':
                        current_choice.other['colour'] = 'W' if G.turn % 2 == 1 else 'B'
                    
                    case 'earthquake':
                        for i in board.board:
                            random.shuffle(i)
                    
                    case 'mirror dimension':
                        for i in board.board:
                            i.reverse()
                    
                    case 'tectonic shift':
                        for _ in range(random.randint(1, 8)):
                            for y in range(8):
                                board.board[y] = [board.board[y][-1]] + board.board[y][:-1]
                                
                                for x in range(8):
                                    piece = board.get_tile(x, y)
                                    if piece is not None:
                                        piece.pos = [x, y]
                    
                    case 'casino royale':
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None and piece.type in 'PRNBQ':
                                    board.add_piece(piece.colour, random.choice('PRNBQ'), x, y)
                    
                    case 'extinction':
                        for i in [random.choice('PRNBQ')]:
                            for x in range(8):
                                for y in range(8):
                                    piece = board.get_tile(x, y)
                                    
                                    if piece != None and piece.type == i:
                                        board.remove_piece(x, y)
                    
                    case 'trojan horse':
                        knights = []
                        for x in range(8):
                            for y in range(8):
                                piece = board.get_tile(x, y)
                                
                                if piece != None:
                                    if piece.colour == ('W' if G.turn % 2 == 1 else 'B') and piece.type == 'N':
                                        knights.append(piece)
                        
                        if knights:
                            piece = random.sample(knights, 1)[0]
                            
                            board.remove_piece(piece.pos[0], piece.pos[1])
                            pos = board.random_tile(1, random.randint(3, 5))
                            
                            for i in pos:
                                board.add_piece('W' if G.turn % 2 == 1 else 'B', 'P', i[0], i[1])
                    
                    case 'free will':
                        G.choice_count += 1
                    
                    case '1984':
                        G.choice_count -= 1
                    
                    case 'chaos':
                        G.choice_frequency = 1
                    
                    case 'cheater':
                        G.total_turns -= 1; G.turn -= 1
                        G.choice_cooldown = 2
                    
                    case 'take a breather':
                        G.choice_cooldown = current_choice.length + 1
                    
                    case 'speedrunning':
                        G.promotion_rows = [2, 5]
                    
                    case 'evil and intimidating horse':
                        G.horse_active = True
                    
                    case 'amnesia':
                        board.board = deepcopy(G.old_board)
                        G = deepcopy(G.old_game)
                        board.game = G
                        
                        G.total_turns += 1
                        G.turn = (G.total_turns % 2)
                    
                    case 'thy end is now':
                        for choice in G.active_choices:
                            choice.length = 0
                            
                            if choice.name.lower() == 'standoff':
                                G.marked_pieces.clear()
                    
                    case 'dementia':
                        G.dementia_game = deepcopy(G)
                        G.dementia_board = deepcopy(board.board)
                    
                    case 'targeted attack':
                        if board.piece_count('B' if G.turn % 2 == 1 else 'W', 'PNBRQV'):
                            while True:
                                clear()
                                choice = input(f'{"WHITE" if G.turn == 1 else "BLACK"}, Enter the coordinate of the piece you would like to kill:\n>> ').upper()
                                user_input = list(choice)
                                
                                if len(user_input) == 2 and user_input[0] in 'ABCDEFGH' and user_input[1] in '12345678':
                                    user_input[0] = G.NUMERICCOORDS[user_input[0]]
                                    user_input[1] = 8 - int(user_input[1])
                                    
                                    piece = board.get_tile(user_input[0], user_input[1])
                                    
                                    if piece != None:
                                        if piece.colour in [('B' if G.turn == 1 else 'W'), 'WB'] and piece.type in 'PNBR':
                                            board.remove_piece(user_input[0], user_input[1])
                                            break
            
            picking_choice = False
        
        # Special piece code
        moved_rats = []
        moved_snakes = []
        moved_angels = []
        for x in range(8):
            for y in range(8):
                piece = board.get_tile(x, y)
                
                if piece != None and piece.type == 'H':
                    for i in G.BOMBEXPLOSIONRADIUS:
                        if 0 <= piece.pos[0] + i[0] < 8 and 0 <= piece.pos[1] + i[1] < 8:
                            
                            # Black hole doesn't blow up itself
                            if i[0] != 0 or i[1] != 0:
                                board.remove_piece(piece.pos[0] + i[0], piece.pos[1] + i[1])
                
                
                if piece != None and piece.type == 'A' and piece.id not in moved_rats:
                    cheese_positions = []
                    cheese_distances = []
                    
                    for i in range(8):
                        for j in range(8):
                            cheese = board.get_tile(i, j)
                            
                            if cheese != None and cheese.type == 'C':
                                cheese_positions.append([i, j])
                    
                    if cheese_positions:
                        # The formula used here was googled
                        target = min(cheese_positions, key=lambda c: abs(c[0] - x) + abs(c[1] - y))
                        offset = [target[0] - x, target[1] - y]
                        
                        # This was also googled
                        offset[0] = (offset[0] > 0) - (offset[0] < 0)
                        offset[1] = (offset[1] > 0) - (offset[1] < 0)
                        
                        board.move_piece(x, y, x + offset[0], y + offset[1])
                        moved_rats.append(piece.id)
                
                if piece != None and piece.type == 'S' and piece.id not in moved_snakes:
                    while True:
                        pos = random.choice(G.SNAKEMOVEMENT)
                        
                        if (0 <= x + pos[0] <= 7) and (0 <= y + pos[1] <= 7):
                            break
                    
                    board.move_piece(x, y, x + pos[0], y + pos[1])
                    moved_snakes.append(piece.id)
                
                if piece != None and piece.type == 'WA' and piece.id not in moved_angels:
                    moved_angels.append(piece.id)
                    alone_pieces = []
                    
                    for i in range(8):
                        for j in range(8):
                            piece2 = board.get_tile(i, j)
                            alone = True
                            
                            if piece2 != None and piece2.colour in 'WB':
                                for k in G.SNAKEMOVEMENT:
                                    if not (k[0] == 0 == k[1]):
                                        if board.get_tile(i+k[0], j+k[1]) != None and board.get_tile(i+k[0], j+k[1]).colour == piece2.colour:
                                            alone = False
                                            break
                                
                                if alone:
                                    alone_pieces.append(piece2)
                    
                    if alone_pieces:
                        piece2 = random.choice(alone_pieces)
                        board.move_piece(x, y, piece2.pos[0], piece2.pos[1], False)
        
        for choice in [choice.name.lower() for choice in G.active_choices]:
            match choice:
                case 'wizard of teleportation and cruelty':
                    if board.piece_count(' ', ' '):
                        pos = board.random_tile(2)[0]
                        pos2 = board.random_tile(1)[0]
                        
                        print(pos)
                        board.move_piece(pos[0], pos[1], pos2[0], pos2[1])
                
                case 'standoff':
                    marked_count = 0
                    for x in range(8):
                        for y in range(8):
                            piece = board.get_tile(x, y)
                            
                            if piece != None and piece.id in G.marked_pieces:
                                marked_count += 1
                    
                    if marked_count < 2:
                        G.marked_pieces.clear()
                        
                        for choice in G.active_choices:
                            if choice.name.lower() == 'standoff':
                                G.active_choices.remove(choice)
                                break
                
                case 'wanted!':
                    bounty_active = False
                    for x in range(8):
                        for y in range(8):
                            piece = board.get_tile(x, y)
                            
                            if piece != None and piece.id in G.targeted_pieces:
                                bounty_active = True
                                break
                    
                    if not bounty_active:
                        G.targeted_pieces.clear()
                        
                        for choice in G.active_choices:
                            if choice.name.lower() == 'wanted!':
                                G.active_choices.remove(choice)
                                break
                
                case 'the plague':
                    if board.piece_count('', 'PNBRQV'):
                        while True:
                            piece = board.random_tile(2)[0]
                            
                            if board.get_tile(piece[0], piece[1]).type != 'K':
                                break
                        
                        board.remove_piece(piece[0], piece[1])
            
        if G.choice_cooldown > 0:
            G.choice_cooldown -= 1
        
        # Promotion stuff
        for x in range(8):
            for y in range(8):
                piece = board.get_tile(x, y)
                
                if piece != None and piece.type in ('PN' if 'horse race' in [choice.name.lower() for choice in G.active_choices] else 'P'):
                    if (piece.colour == 'W' and y <= G.promotion_rows[0]) or (piece.colour == 'B' and y >= G.promotion_rows[1]):
                        piece.type = 'Q'
        
        G.total_turns += 1
        G.turn = (G.total_turns % 2)
        
    except KeyboardInterrupt:
        G.game_finished = True

clear()
if white_king_exists and not black_king_exists:
    print(f'{board.display_board()}\n\nWHITE WINS!')

elif black_king_exists and not white_king_exists:
    print(f'{board.display_board()}\n\nBLACK WINS!')

else:
    print(f'{board.display_board()}\n\nDRAW!')

print('Press ENTER to exit. Thanks for playing!')
input()

close_board = True