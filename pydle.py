import unicodedata

# created just so the pydle function won't cause an undefined error
SIZE = 5
grid = [[("", "black") for _ in range(SIZE)] for _ in range(SIZE)]

def pydle(x, y, emoji="", color="white"):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        grid[y][x] = (emoji, color)

# call this function to display the grid in the console when ran locally
# UPDATE THE sq DICTIONARY TO MATCH YOUR COLORS
def show():
    sq = {"black": "⬛",
          "": "⬛",
          " ": "⬛",
          "white": "⬜",
          "gray": "⬛",
          "zinc": "⬛",
          "slate": "🟦", 
          "red": "🟥",
          "maroon": "🟥",
          "green": "🟩",
          "lime": "🟩",
          "orange": "🟧",
          "yellow": "🟨",
          "brown": "🟫",
          "blue": "🟦",
          "pink": "🟥",
          "purple": "🟪",
          "navy": "🟦",
          "teal": "🟦",}
    def fw(s):
    # turn normal characters like 1 ( ) into fullwidth ones: １ （ ）
        return "".join(chr(ord(ch) + 0xFEE0) if "!" <= ch <= "~" else ch for ch in s)
    for row in grid:
        line = []
        for e, c in row:
            cell = fw(e.strip()) or sq.get(c, "?")
            w = sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in cell)
            line.append(cell + " " * (2 - w))
        print(" ".join(line))