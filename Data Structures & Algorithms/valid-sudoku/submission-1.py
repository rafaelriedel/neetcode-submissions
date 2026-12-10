class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check the lines
        result = True
        for y in range(len(board)):
            result = result & _check_lines(board[y])

        # check the columns
        flipped_board = list(zip(*board))
        for x in range(len(board)):
            result = result & _check_lines(flipped_board[x])

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                subboard = []
                for linha in board[j:j+3]:
                    subboard += linha[i:i+3]
                result = result & _check_lines(subboard)
        return result

def _check_lines(line):
    hmap = {}
    unique = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
    seen = set()
    for y in range(len(line)):
        e = line[y]
        if e == '.':
            e = unique.pop()
        seen.add(e)
    
    return len(seen) == 9
