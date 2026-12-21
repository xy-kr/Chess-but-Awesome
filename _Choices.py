import random


'''

CHOICES TO ADD:

'''


class Choice:
    def __init__(self, name, desc, length, other={}):
        self.name = name
        self.desc = desc
        self.length = length
        self.other = other

NEWLINE = '\n   '
CHOICES = [
    Choice(
        name = 'Nothing',
        desc = 'Does nothing.',
        length = 0
    ),
    Choice(
        name = 'Hot Potato',
        desc = f'A random non-pawn/king piece gets a live bomb.{NEWLINE}' \
               f'When this piece is captured, pass the bomb over and reset this choice\'s length.{NEWLINE}' \
                'When this choice expires, blow up the piece with the bomb.',
        length = 7
    ),
    Choice(
        name = 'Sagittarius A*',
        desc = f'Adds a black hole to a random unoccupied space.{NEWLINE}' \
                'The Black hole cannot be captured. If a piece is adjacent to the black hole, it is captured.',
        length = 0
    ),
    Choice(
        name = 'Sinkhole',
        desc = 'Removes the 4 middle pieces on the board, and any pieces on them.',
        length = 0
    ),
    Choice(
        name = 'Absolute Bliss',
        desc = 'Adds a bomb to a random unoccupied space.',
        length = 0
    ),
    Choice(
        name = 'Minesweeper',
        desc = 'Adds 2-5 bombs to unoccupied spaces.',
        length = 0
    ),
    Choice(
        name = 'Curse of the Tower',
        desc = 'When a piece is captured, add 6 bombs to random unoccupied spaces.',
        length = [5, 10]
    ),
    Choice(
        name = 'Flammable Gas',
        desc = 'Explosions will take place in a 5*5 area instead of a 3*3.',
        length = [9, 16]
    ),
    Choice(
        name = 'Ragnarok',
        desc = f'Converts all pawns into vikings.{NEWLINE}' \
                'A viking can move either 1 or 2 spaces left, right, up or down, or 1 space diagonally.',
        length = 0
    ),
    Choice(
        name = 'Divine Protection',
        desc = f'Each team gains a guardian angel.{NEWLINE}' \
               f'A guardian angel cannot move or be captured. When a piece of its colour is captured, the{NEWLINE}' \
                'angel dies instead and the capturing piece is converted into the angel\'s colour.',
        length = 0
    ),
    Choice(
        name = 'Schrodinger\'s Piece',
        desc = f'Adds a random piece to a random unoccupied space. This piece can be controlled by both teams.',
        length = 0
    ),
    Choice(
        name = 'Bomb Defusal Expert',
        desc = f'Adds a rat and cheese to the board.{NEWLINE}The rat will move towards the cheese every turn, capturing any pieces in its way.',
        length = 0
    ),
    Choice(
        name = 'Original Sin',
        desc = 'Adds a snake to the board. The snake cannot be captured.',
        length = 0
    ),
    Choice(
        name = 'Bone Meal',
        desc = 'A random unoccupied tile grows a forest. No piece can enter/cross this tile.',
        length = 0
    ),
    Choice(
        name = 'The Trolley Problem',
        desc = f'A row of tracks are placed horizontally on the board.{NEWLINE}When this choice expires, kill any pieces on the track.',
        length = [3, 8]
    ),
    Choice(
        name = 'An Offering',
        desc = f'A pentagram is placed on the board. When a piece lands on it, it is sacrificed.{NEWLINE}' \
                'When this choice expires, kill as many enemy non-king pieces as the amount of pieces you sacrificed.',
        length = [7, 10]
    ),
    Choice(
        name = 'Weeping Angel',
        desc = 'A statue is added to the board. It kills those who are alone.',
        length = [5, 7]
    ),
    Choice(
        name = 'The Rift',
        desc = 'Adds a portal to the board. When a piece lands on one, it is teleported to a random tile.',
        length = 0
    ),
    Choice(
        name = 'Love Island',
        desc = '3-5 random non-king pieces become lovers. When one lover is captured, all other lovers die too.',
        length = 0
    ),
    Choice(
        name = 'Fortification',
        desc = 'A random non-king friendly piece becomes armoured. It takes 2 captures to kill it.',
        length = 0
    ),
    Choice(
        name = 'Switcharoo',
        desc = 'Swaps two random pieces.',
        length = 0
    ),
    Choice(
        name = 'Mind Control',
        desc = 'A random enemy piece is converted into your colour.',
        length = 0
    ),
    Choice(
        name = 'Wololo',
        desc = f'The player who picks this choice gets a one-time ability to kill an enemy piece of a chosen type.{NEWLINE}' \
                '(The ability can be activeated by moving a piece onto its own square. Kings and queens are immune)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Level Up',
        desc = f'Capturing a piece converts the capturer upwards in quality.{NEWLINE}(Pawn > Knight > Bishop > Rook > Queen)',
        length = [4, 9]
    ),
    Choice(
        name = 'Identity Fraud',
        desc = f'Moving a piece has a 1/2 chance of upgrading the piece in quality.{NEWLINE}(Pawn > Knight > Bishop > Rook > Queen > Pawn)',
        length = [4, 7]
    ),
    Choice(
        name = 'Wizard of Teleportation and Cruelty',
        desc = 'Every turn, a random piece is teleported to a random unoccupied tile.',
        length = [4, 7]
    ),
    Choice(
        name = 'Airstrike',
        desc = f'The player who picks this choice gets a one-time ability to drop a bomb on the enemy side of the board.{NEWLINE}' \
                '(The ability can be activated by moving a piece onto its own square)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Blink',
        desc = f'The player who picks this choice gets a one-time ability to randomly teleport a chosen piece.{NEWLINE}' \
                '(The ability can be activated by moving a piece onto its own square)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Fragmentation',
        desc = f'The player who picks this choice gets a one-time ability to kill a chosen non-pawn piece and spawn 3 friendly pawns.{NEWLINE}' \
                '(The ability can be activated by moving a piece onto its own square)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Bail Out',
        desc = f'The player who picks this choice gets a one-time ability to move their king to the back row, if possible.{NEWLINE}' \
                '(The ability can be activated by moving the king onto its own square)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Oestrogen',
        desc = 'Kings can move like queens.',
        length = [6, 12]
    ),
    Choice(
        name = 'Testostorone',
        desc = 'The other team\'s queen(s) can only move like kings.',
        length = [4, 10]
    ),
    Choice(
        name = 'Exercise',
        desc = 'Pawns can move 2 spaces forward at any point.',
        length = [4, 8]
    ),
    Choice(
        name = 'Jousting',
        desc = 'Rooks can also move like knights, but cannot jump over other pieces.',
        length = [4, 8]
    ),
    Choice(
        name = 'Ricochet',
        desc = 'Queens and bishops can bounce off of the edges of the board.',
        length = [4, 8]
    ),
    Choice(
        name = 'Resistance V',
        desc = f'Two random pieces on your team become immortal, excluding the king.{NEWLINE}(Immortality shown in green)',
        length = [5, 7]
    ),
    Choice(
        name = 'Standoff',
        desc = f'Two random non-king pieces become marked. From now on, those pieces can only be killed by each other.{NEWLINE}(Marked pieces shown in pink)',
        length = -2
    ),
    Choice(
        name = 'Wanted!',
        desc = f'A random enemy non-king piece gets a bounty. If that piece is killed, gain an extra turn and{NEWLINE}promote the capturing piece to a queen.',
        length = -2
    ),
    Choice(
        name = 'March of the Pawnguins',
        desc = 'All pawns move forwards one space, if possible.',
        length = 0
    ),
    Choice(
        name = 'Gravity',
        desc = 'All pieces move as far down as possible.',
        length = 0
    ),
    Choice(
        name = 'Inverted Gravity',
        desc = 'All pieces move as far up as possible.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Battle',
        desc = 'Only pawns can be moved.',
        length = [2, 4]
    ),
    Choice(
        name = 'Hobbit Slaughter',
        desc = 'Only pawns can be killed.',
        length = [3, 5]
    ),
    Choice(
        name = 'Hobbit Terror',
        desc = 'Pawns can move backwards.',
        length = [5, 9]
    ),
    Choice(
        name = 'Hobbit Dance',
        desc = 'All pawns are moved to random spaces on the board.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Conglomerate',
        desc = '5 of your pawns are killed and replaced by a queen.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Tragedy',
        desc = 'All pawns die.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Revolution',
        desc = 'All non-king pieces are converted into pawns.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Lobotomy',
        desc = 'Pawns move diagonally and capture vertically.',
        length = [4, 7]
    ),
    Choice(
        name = 'Hobbit Undercover',
        desc = 'All pawns are converted into a rook, bishop or knight.',
        length = 0
    ),
    Choice(
        name = 'Hobbit Ascendance',
        desc = 'All pawns become immortal.',
        length = [3, 6]
    ),
    Choice(
        name = 'Medival War',
        desc = 'All non-king pieces are converted into knights.',
        length = 0
    ),
    Choice(
        name = 'The Crusades',
        desc = 'All non-king pieces are converted into bishops.',
        length = 0
    ),
    Choice(
        name = 'Metropolis',
        desc = 'All non-king pieces are converted into rooks.',
        length = 0
    ),
    Choice(
        name = 'The Lottery',
        desc = '1/100 Chance to convert all your non-king pieces into queens.',
        length = 0
    ),
    Choice(
        name = 'Watch Where You Walk',
        desc = f'5 tiles are selected (Shown in blue).{NEWLINE}When this expires, pieces on those tiles die.',
        length = [4, 7]
    ),
    Choice(
        name = 'Treasure Chest',
        desc = f'Adds a chest to the board. When a piece captures it, it is promoted into a queen.{NEWLINE}' \
                '(10% chance for the chest to blow up instead)',
        length = 0
    ),
    Choice(
        name = 'Row Swap',
        desc = 'Two rows are swapped.',
        length = 0
    ),
    Choice(
        name = 'Genocide',
        desc = 'If a move you make does not capture a piece, the piece you moved is killed.',
        length = [4, 5]
    ),
    Choice(
        name = 'THE ROOOOOOOK',
        desc = 'A friendly rook is added to an unoccupied space.',
        length = 0
    ),
    Choice(
        name = 'Sacrifice the Rook',
        desc = 'All rooks are killed.',
        length = 0
    ),
    Choice(
        name = 'Regicide',
        desc = 'All queens are killed.',
        length = 0
    ),
    Choice(
        name = '45-Degree Rotation',
        desc = 'All rooks are converted into bishops, and bishops into rooks.',
        length = 0
    ),
    Choice(
        name = 'Ice Physics',
        desc = 'Bishops, rooks and queens must move their maxiumum distance.',
        length = [5, 9]
    ),
    Choice(
        name = 'Ice Age',
        desc = 'You cannot move or capture any pieces on the outer ring of the board.',
        length = [3, 4]
    ),
    Choice(
        name = 'No Cowards',
        desc = 'No moves that move pieces backwards.',
        length = [5, 8]
    ),
    Choice(
        name = 'Long Arms',
        desc = 'Pawns can capture directly left and right.',
        length = [5, 8]
    ),
    Choice(
        name = 'Long Legs',
        desc = 'Pawns can move directly left and right.',
        length = [5, 8]
    ),
    Choice(
        name = 'Team Killing',
        desc = 'You can capture your own pieces.',
        length = [12, 15]
    ),
    Choice(
        name = 'Glass Skin',
        desc = 'Pieces can jump over pieces of their own colour.',
        length = [5, 9]
    ),
    Choice(
        name = 'Glass Bones',
        desc = 'Queens, Rooks and Bishop can only move up to 2 tiles per turn.',
        length = [5, 9]
    ),
    Choice(
        name = 'Glass Cannon',
        desc = 'Pawns can move like queens, but destroy themselves after moving.',
        length = [5, 9]
    ),
    Choice(
        name = 'They Deserved It',
        desc = 'One random non-king piece is killed.',
        length = 0
    ),
    Choice(
        name = 'Promotion',
        desc = '2-4 Random pawns are converted into knights.',
        length = 0
    ),
    Choice(
        name = 'General Election',
        desc = 'One random non-king piece is converted into a queen.',
        length = 0
    ),
    Choice(
        name = 'Soul Link',
        desc = 'When a piece is captured, all pieces of that type die too, excluding kings.',
        length = [5, 8]
    ),
    Choice(
        name = 'Down With The Ship',
        desc = 'When a piece is captured, the capturing piece dies too.',
        length = [4, 7]
    ),
    Choice(
        name = 'Kamikaze',
        desc = 'Any captured pieces explode.',
        length = [6, 8]
    ),
    Choice(
        name = 'Necromancy',
        desc = 'When you capture a piece, spawn a friendly pawn in an unoccupied space.',
        length = [6, 8]
    ),
    Choice(
        name = 'Vampirism',
        desc = 'When you capture a piece, the capturing piece is converted into the captured piece\'s type.',
        length = [5, 10]
    ),
    Choice(
        name = 'Second Chance',
        desc = 'When a piece is captured, 1/2 chance for it to respawn.',
        length = [5, 10]
    ),
    Choice(
        name = 'Cardiac Arrest',
        desc = 'When a piece moves, 1/5 chance for it to die.',
        length = [3, 6]
    ),
    Choice(
        name = 'Dead God Cult',
        desc = 'When a peice moves, 1/5 chance for it to convert into a bishop.',
        length = [3, 6]
    ),
    Choice(
        name = 'The Royal Family',
        desc = f'Both teams gain a new king in a random empty space.{NEWLINE}All kings must be killed before the game can be won.',
        length = 0
    ),
    Choice(
        name = 'From The Grave',
        desc = 'All enemy queen(s) are killed. When this expires, the enemy team gains a queen.',
        length = [4, 8],
        other = {'colour': None}
    ),
    Choice(
        name = 'Nuke',
        desc = f'Immediately blow up a random piece.{NEWLINE}The explosion will kill any pieces next to the chosen one.',
        length = 0
    ),
    Choice(
        name = 'Gambling',
        desc = f'50% Chance for a free rook in a random empty square.{NEWLINE}Your opponent gets a 25% chance for the same thing.',
        length = 0
    ),
    Choice(
        name = 'Lootboxes',
        desc = f'Both players gain the ability to reroll a piece\'s type by moving onto its own square. {NEWLINE}' \
                '(60% Pawn, 25% Bishop, 10% Rook, 5% Queen)',
        length = [6, 8]
    ),
    Choice(
        name = 'Russian Roulette',
        desc = f'When a piece is moved, 1/6 chance to convert it into a queen, and 1/6 chance for it to die.{NEWLINE}Affects kings.',
        length = [4, 7]
    ),
    Choice(
        name = 'Slippery Floor',
        desc = 'When a piece moves, 1/3 chance for it to move somewhere random.',
        length = [3, 6]
    ),
    Choice(
        name = 'The Plague',
        desc = 'One random non-king piece dies every turn.',
        length = [3, 5]
    ),
    Choice(
        name = 'The Rapture',
        desc = 'Half of all pieces are killed. Kings are immune.',
        length = 0
    ),
    Choice(
        name = 'Impending Doom',
        desc = 'When this choice expires, kill EVERY piece.',
        length = [10, 20]
    ),
    Choice(
        name = '+PARRY',
        desc = 'When capturing a piece, 25% chance for the attacker to be killed instead.',
        length = [4, 8]
    ),
    Choice(
        name = 'Pistol',
        desc = 'Pawns can capture pieces directly infront of them without moving.',
        length = [6, 10]
    ),
    Choice(
        name = 'Living Bomb',
        desc = f'The player who picks this choice gets a one-time ability to blow up one of their pieces (selected piece stays alive).{NEWLINE}' \
                '(The ability can be activated by moving a piece onto its own square)',
        length = -2,
        other = {'colour': None}
    ),
    Choice(
        name = 'Steamroller',
        desc = 'Rooks can capture pawns by moving through them.',
        length = [6, 10]
    ),
    Choice(
        name = 'Earthquake',
        desc = 'Shuffles all rows.',
        length = 0
    ),
    Choice(
        name = 'Mirror Dimension',
        desc = 'Flips the board horizontally.',
        length = 0
    ),
    Choice(
        name = 'Tectonic Shift',
        desc = 'Shifts the board randomly left or right.',
        length = 0
    ),
    Choice(
        name = 'Summoning Ritual',
        desc = f'When this expires, add a friendly queen to a random space on the board.{NEWLINE}Disables if any piece dies before this expires.',
        length = 5
    ),
    Choice(
        name = 'Casino Royale',
        desc = 'Every non-king piece is randomly converted into another piece.',
        length = 0
    ),
    Choice(
        name = 'Extinction',
        desc = 'Every piece of a random non-king type dies.',
        length = 0
    ),
    Choice(
        name = 'Trojan Horse',
        desc = 'Destroy a random one of your knights, and replace it with 3-5 pawns.',
        length = 0
    ),
    Choice(
        name = 'Free Will',
        desc = '+1 Option when selecting a choice.',
        length = [5, 13]
    ),
    Choice(
        name = '1984',
        desc = '-1 Option when selecting a choice.',
        length = [5, 13]
    ),
    Choice(
        name = 'Chaos',
        desc = 'Choices will occur every turn.',
        length = [2, 5]
    ),
    Choice(
        name = 'Cheater',
        desc = 'Gain an extra turn.',
        length = 0
    ),
    Choice(
        name = 'Take A Breather',
        desc = 'All choices are paused for the duration of this choice.',
        length = [4, 8]
    ),
    Choice(
        name = 'Speedrunning',
        desc = 'Pawns promote 2 rows earlier.',
        length = [7, 12]
    ),
    Choice(
        name = 'Horse Race',
        desc = 'Knights can promote like pawns.',
        length = [6, 9]
    ),
    Choice(
        name = 'Killstreak',
        desc = 'If you capture a piece, gain another turn.',
        length = [3, 9]
    ),
    Choice(
        name = 'Evil and Intimidating Horse',
        desc = 'Adds a horse which blocks the board.',
        length = [3, 6]
    ),
    Choice(
        name = 'Where are my glasses?',
        desc = 'Hides the pieces. (Colours are still visible)',
        length = [2, 3]
    ),
    Choice(
        name = 'Thy End Is Now',
        desc = 'Sets all choice lengths to 0.',
        length = 0
    ),
    Choice(
        name = 'Double or Nothing',
        desc = f'The next activated choice triggers twice.{NEWLINE}(Some choices won\'t be affected)',
        length = -2
    ),
    Choice(
        name = 'Dementia',
        desc = f'When this choice expires, revert to the current state of the board.{NEWLINE}' \
                'Choices carry over.',
        length = [5, 9]
    ),
    Choice(
        name = 'Targeted Attack',
        desc = 'Pick an enemy\'s piece and kill it. Kings/queens excluded.',
        length = 0
    ),
    Choice(
        name = 'THE MIMIC!!!!',
        desc = 'Turns into a random other effect.',
        length = 0
    ),
    Choice(
        name = 'Pandora\'s Box',
        desc = 'Activates 2-5 random other choices. Have fun!',
        length = 0
    ),
]

def choices():
    return CHOICES

if __name__ == '__main__':
    print(len(CHOICES))