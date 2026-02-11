#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════╗
║         2-PLAYER CROSSWORD PUZZLE GAME               ║
║  Player A (Horizontal) vs Player B (Vertical)        ║
╚══════════════════════════════════════════════════════╝

A turn-based crossword game where:
  • Player A solves ACROSS (horizontal) clues
  • Player B solves DOWN (vertical) clues
  • Each player gets 3 hints per game
  • Difficulty controls puzzle size (easy/medium/hard)
"""

import tkinter as tk
from tkinter import ttk, messagebox, font as tkfont
import random
import copy
import string

# ─────────────────────────────────────────────────────
# WORD BANK — categorized with clues
# ─────────────────────────────────────────────────────
WORD_BANK = [
    # 🐾 Animals
    ("CAT", "A fluffy pet that says meow"),
    ("DOG", "A pet that wags its tail and barks"),
    ("FISH", "It swims in water and has fins"),
    ("BIRD", "It has wings and can fly in the sky"),
    ("FROG", "Green hopping animal that says ribbit"),
    ("BEAR", "Big furry animal that loves honey"),
    ("LION", "The king of the jungle with a big mane"),
    ("DUCK", "A bird that swims and says quack"),
    ("GOAT", "Farm animal with horns that says baa"),
    ("DEER", "Forest animal with big antlers"),
    ("PONY", "A small horse that kids can ride"),
    ("CRAB", "Sea creature that walks sideways"),
    ("WOLF", "Wild animal that howls at the moon"),
    ("LAMB", "A baby sheep that is very fluffy"),
    ("MICE", "Tiny animals that love cheese"),
    ("SEAL", "Ocean animal that claps its flippers"),
    ("CROW", "A smart black bird that says caw"),
    ("SNAIL", "Slow little animal with a shell on its back"),
    ("TIGER", "Big orange cat with black stripes"),
    ("PANDA", "Black and white bear that eats bamboo"),
    ("BUNNY", "Cute animal with long ears that hops"),
    ("PUPPY", "A baby dog that loves to play"),
    ("WHALE", "The biggest animal in the ocean"),
    ("SHARK", "A big fish with lots of sharp teeth"),
    ("HORSE", "You can ride this animal and it says neigh"),
    ("ZEBRA", "A horse with black and white stripes"),
    ("CAMEL", "Desert animal with a hump on its back"),
    ("KOALA", "Cute Australian animal that hugs trees"),

    # 🍎 Food & Drinks
    ("PIE", "A yummy baked treat with filling inside"),
    ("CAKE", "You blow out candles on this at a birthday"),
    ("MILK", "White drink that comes from cows"),
    ("RICE", "Tiny white grains you eat with a spoon"),
    ("CORN", "Yellow vegetable that grows on a cob"),
    ("SOUP", "A warm liquid food you eat with a spoon"),
    ("TACO", "A folded tortilla with yummy fillings"),
    ("PIZZA", "Flat round food with cheese and toppings"),
    ("APPLE", "A crunchy red or green fruit"),
    ("CANDY", "Sweet treat that comes in a wrapper"),
    ("GRAPE", "Small round fruit that grows in bunches"),
    ("MANGO", "Sweet tropical fruit that is orange inside"),
    ("PEACH", "Soft fuzzy fruit that is pink and orange"),
    ("LEMON", "A sour yellow fruit"),
    ("BREAD", "You use this to make a sandwich"),
    ("HONEY", "Sweet golden syrup made by bees"),
    ("JUICE", "A fruity drink you sip through a straw"),
    ("PASTA", "Long noodles you eat with tomato sauce"),
    ("BERRY", "Small colorful fruit like strawberry"),

    # 🌍 Nature & Weather
    ("SUN", "The bright yellow star in the sky"),
    ("MOON", "It glows in the sky at night"),
    ("RAIN", "Water drops that fall from the clouds"),
    ("SNOW", "White fluffy ice that falls in winter"),
    ("TREE", "A tall plant with leaves and branches"),
    ("STAR", "Tiny twinkling light in the night sky"),
    ("LAKE", "A big pool of water in nature"),
    ("SAND", "Tiny grains you play with at the beach"),
    ("LEAF", "The green flat part of a plant"),
    ("ROCK", "A hard object you find on the ground"),
    ("SEED", "You plant this to grow a flower"),
    ("WIND", "Moving air that blows your hair"),
    ("HILL", "A small mountain you can climb easily"),
    ("WAVE", "Water that rises and falls in the ocean"),
    ("POND", "A small lake where ducks swim"),
    ("CLOUD", "White fluffy shape floating in the sky"),
    ("RIVER", "A long flow of water through the land"),
    ("OCEAN", "The huge blue water covering the Earth"),
    ("STORM", "Loud thunder and lightning in the sky"),
    ("FLAME", "The bright hot part of a fire"),
    ("FROST", "Icy sparkles you see on cold mornings"),
    ("BLOOM", "When a flower opens up its petals"),
    ("FIELD", "A big flat area of grass"),

    # 🏠 Everyday Things
    ("BED", "You sleep on this every night"),
    ("HAT", "You wear this on your head"),
    ("CUP", "You drink water or juice from this"),
    ("TOY", "Something fun you play with"),
    ("PEN", "You use this to write or draw"),
    ("MAP", "A picture that shows you where places are"),
    ("BELL", "It makes a ringing sound — ding ding!"),
    ("BALL", "A round thing you throw and catch"),
    ("BOOK", "You read stories in this"),
    ("DOOR", "You open this to go into a room"),
    ("LAMP", "It lights up your room at night"),
    ("SOAP", "You use this to wash your hands"),
    ("DRUM", "A musical thing you hit to make sounds"),
    ("KITE", "A toy that flies high in the wind"),
    ("RING", "A circle you wear on your finger"),
    ("GIFT", "A present wrapped with a bow"),
    ("BOAT", "It floats on water and takes you places"),
    ("FLAG", "A colorful cloth on a pole"),
    ("NEST", "A bird's home made of sticks"),
    ("SHOE", "You wear this on your foot"),
    ("MASK", "You wear this on your face to dress up"),
    ("CAGE", "A box with bars where birds live"),
    ("COIN", "A small round piece of money"),
    ("BIKE", "Two wheels you pedal to ride around"),
    ("TENT", "A camping house made of cloth"),
    ("CLOCK", "It tells you what time it is — tick tock!"),
    ("CROWN", "A sparkly hat that a king or queen wears"),
    ("BRUSH", "You use this to comb your hair"),
    ("TRAIN", "A long vehicle that rides on tracks — choo choo!"),
    ("PIANO", "A big instrument with black and white keys"),
    ("HOUSE", "The building where your family lives"),
    ("CHAIR", "You sit on this at the dinner table"),
    ("PAINT", "Colorful liquid you use to make art"),
    ("ROBOT", "A machine that can move and talk"),
    ("TRUCK", "A big vehicle that carries heavy things"),
    ("LIGHT", "It helps you see when it is dark"),
    ("SPOON", "You use this to eat soup or cereal"),
    ("BROOM", "You use this to sweep the floor"),
    ("SLIDE", "A fun thing at the playground you go down"),
    ("SWING", "A seat on ropes at the playground"),

    # 🎨 Colors & Fun
    ("RED", "The color of a fire truck and apples"),
    ("BLUE", "The color of the sky on a sunny day"),
    ("PINK", "A soft color — mix of red and white"),
    ("GOLD", "The shiny color of a treasure chest"),
    ("GAME", "Something fun you play with friends"),
    ("SONG", "Music with words that you can sing"),
    ("JUMP", "What you do on a trampoline — up and up!"),
    ("SKIP", "A happy way of walking and hopping"),
    ("SWIM", "Moving through water using your arms"),
    ("HERO", "A brave person who helps others"),
    ("KING", "A man who rules a kingdom and wears a crown"),
    ("WISH", "Something you hope for when you see a star"),
    ("MAGIC", "When amazing things happen like in fairy tales"),
    ("PARTY", "A fun event with cake, games and friends"),
    ("DANCE", "Moving your body to music"),
    ("DREAM", "Pictures and stories you see when you sleep"),
    ("SMILE", "The happy look on your face — say cheese!"),
    ("STORY", "A tale with a beginning, middle and end"),
    ("SPACE", "Where the stars and planets are — way up high!"),
    ("FAIRY", "A tiny magical creature with wings"),
    ("SILLY", "Being funny and making everyone laugh"),
    ("HAPPY", "The feeling when something great happens"),
]

# Remove duplicates by word
seen = set()
UNIQUE_BANK = []
for w, c in WORD_BANK:
    if w not in seen:
        seen.add(w)
        UNIQUE_BANK.append((w, c))
WORD_BANK = UNIQUE_BANK


# ─────────────────────────────────────────────────────
# CROSSWORD GENERATOR
# ─────────────────────────────────────────────────────
class CrosswordGenerator:
    """Generates a crossword grid by placing words with intersections."""

    def __init__(self, target_across, target_down, max_grid=15):
        self.max_grid = max_grid
        self.target_across = target_across
        self.target_down = target_down
        self.grid = {}  # (row, col) -> letter
        self.placements = []  # list of (word, clue, row, col, direction)

    def generate(self, attempts=80):
        """Try multiple times to build a good crossword."""
        best = None
        best_score = -1

        for _ in range(attempts):
            self.grid = {}
            self.placements = []
            words = random.sample(WORD_BANK, min(len(WORD_BANK), 40))
            random.shuffle(words)
            self._build(words)

            across = sum(1 for p in self.placements if p[4] == "across")
            down = sum(1 for p in self.placements if p[4] == "down")
            score = min(across, self.target_across) + min(down, self.target_down)

            if across >= self.target_across and down >= self.target_down:
                # Trim extras
                self._trim(self.target_across, self.target_down)
                best = (copy.deepcopy(self.grid), list(self.placements))
                break

            if score > best_score:
                best_score = score
                best = (copy.deepcopy(self.grid), list(self.placements))

        if best:
            self.grid, self.placements = best
            self._trim(self.target_across, self.target_down)

        return self._normalize()

    def _build(self, words):
        """Place words one by one."""
        for word, clue in words:
            if not self.placements:
                # Place first word horizontally in center
                row, col = self.max_grid // 2, (self.max_grid - len(word)) // 2
                self._place(word, clue, row, col, "across")
                continue

            placed = False
            positions = self._find_positions(word)
            random.shuffle(positions)

            for r, c, d in positions:
                if self._can_place(word, r, c, d):
                    self._place(word, clue, r, c, d)
                    placed = True
                    break

        return len(self.placements) > 0

    def _find_positions(self, word):
        """Find all valid intersecting positions for a word."""
        positions = []
        for i, ch in enumerate(word):
            for (r, c), letter in self.grid.items():
                if letter == ch:
                    # Try placing across (horizontal)
                    pos_c = c - i
                    positions.append((r, pos_c, "across"))
                    # Try placing down (vertical)
                    pos_r = r - i
                    positions.append((pos_r, c, "down"))
        return positions

    def _can_place(self, word, row, col, direction):
        """Check if word can be placed without conflicts."""
        dr = 0 if direction == "across" else 1
        dc = 1 if direction == "across" else 0

        # Check bounds
        end_r = row + dr * (len(word) - 1)
        end_c = col + dc * (len(word) - 1)
        if row < 0 or col < 0 or end_r >= self.max_grid or end_c >= self.max_grid:
            return False

        # Check cell before word start
        br, bc = row - dr, col - dc
        if 0 <= br < self.max_grid and 0 <= bc < self.max_grid:
            if (br, bc) in self.grid:
                return False

        # Check cell after word end
        ar, ac = row + dr * len(word), col + dc * len(word)
        if 0 <= ar < self.max_grid and 0 <= ac < self.max_grid:
            if (ar, ac) in self.grid:
                return False

        has_intersection = False
        for i, ch in enumerate(word):
            r = row + dr * i
            c = col + dc * i

            if (r, c) in self.grid:
                if self.grid[(r, c)] != ch:
                    return False
                has_intersection = True
            else:
                # Check parallel neighbors (perpendicular to direction)
                if direction == "across":
                    for nr in [r - 1, r + 1]:
                        if (nr, c) in self.grid:
                            return False
                else:
                    for nc in [c - 1, c + 1]:
                        if (r, nc) in self.grid:
                            return False

        return has_intersection

    def _place(self, word, clue, row, col, direction):
        """Place word on grid."""
        dr = 0 if direction == "across" else 1
        dc = 1 if direction == "across" else 0
        for i, ch in enumerate(word):
            self.grid[(row + dr * i, col + dc * i)] = ch
        self.placements.append((word, clue, row, col, direction))

    def _trim(self, target_across, target_down):
        """Trim placements to target counts."""
        across = [p for p in self.placements if p[4] == "across"]
        down = [p for p in self.placements if p[4] == "down"]
        random.shuffle(across)
        random.shuffle(down)
        kept = across[:target_across] + down[:target_down]
        self.placements = kept
        # Rebuild grid
        self.grid = {}
        for word, clue, row, col, d in self.placements:
            dr = 0 if d == "across" else 1
            dc = 1 if d == "across" else 0
            for i, ch in enumerate(word):
                self.grid[(row + dr * i, col + dc * i)] = ch

    def _normalize(self):
        """Shift grid to start at (0,0) and return compact result."""
        if not self.grid:
            return None

        min_r = min(r for r, c in self.grid)
        min_c = min(c for r, c in self.grid)

        new_grid = {}
        for (r, c), ch in self.grid.items():
            new_grid[(r - min_r, c - min_c)] = ch

        new_placements = []
        for word, clue, row, col, d in self.placements:
            new_placements.append((word, clue, row - min_r, col - min_c, d))

        max_r = max(r for r, c in new_grid) + 1
        max_c = max(c for r, c in new_grid) + 1

        return new_grid, new_placements, max_r, max_c


# ─────────────────────────────────────────────────────
# GAME UI
# ─────────────────────────────────────────────────────
class CrosswordGame:
    """Main game application."""

    # Color palette — bright & kid-friendly!
    COLORS = {
        "bg":             "#1b1464",
        "panel":          "#0c0c3a",
        "cell_bg":        "#3d5af1",
        "cell_active":    "#ff6b6b",
        "cell_correct":   "#2ecc71",
        "cell_wrong":     "#e74c3c",
        "cell_empty":     "#2d3436",
        "text":           "#ffffff",
        "text_dim":       "#c8d6e5",
        "player_a":       "#feca57",    # sunny yellow
        "player_b":       "#48dbfb",    # sky blue
        "hint_btn":       "#a55eea",
        "number":         "#ff9ff3",
        "border":         "#5f27cd",
        "header_bg":      "#0a0a2e",
        "clue_highlight": "#341f97",
        "cell_revealed":  "#a55eea",
    }

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧩 Crossword Duel — Kids Puzzle Game!")
        self.root.configure(bg=self.COLORS["bg"])
        self.root.resizable(True, True)

        # State
        self.grid_data = {}
        self.placements = []
        self.rows = 0
        self.cols = 0
        self.cell_widgets = {}
        self.cell_values = {}
        self.cell_numbers = {}
        self.word_cells = {}     # word_index -> list of (r,c)
        self.solved = {}         # word_index -> bool
        self.current_player = "A"
        self.scores = {"A": 0, "B": 0}
        self.hints = {"A": 3, "B": 3}
        self.selected_word = None
        self.selected_cells = []
        self.input_index = 0
        self.game_started = False

        self._show_menu()

    def _show_menu(self):
        """Show the start menu."""
        for w in self.root.winfo_children():
            w.destroy()

        self.root.geometry("700x600")

        menu = tk.Frame(self.root, bg=self.COLORS["bg"])
        menu.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        tk.Label(menu, text="🧩", font=("Segoe UI Emoji", 60),
                 bg=self.COLORS["bg"], fg=self.COLORS["cell_active"]).pack(pady=(0, 5))
        tk.Label(menu, text="CROSSWORD DUEL", font=("Helvetica", 32, "bold"),
                 bg=self.COLORS["bg"], fg=self.COLORS["text"]).pack()
        tk.Label(menu, text="Player 1 (Across)  vs  Player 2 (Down)",
                 font=("Helvetica", 14), bg=self.COLORS["bg"],
                 fg=self.COLORS["text_dim"]).pack(pady=(5, 30))

        # Difficulty buttons
        tk.Label(menu, text="HOW HARD DO YOU WANT IT?", font=("Helvetica", 13, "bold"),
                 bg=self.COLORS["bg"], fg=self.COLORS["text_dim"]).pack(pady=(0, 15))

        btn_frame = tk.Frame(menu, bg=self.COLORS["bg"])
        btn_frame.pack()

        difficulties = [
            ("🟢  Easy — I'm just starting!", "easy", "#2ecc71"),
            ("🟡  Medium — I like a challenge!", "medium", "#feca57"),
            ("🔴  Hard — Bring it on!", "hard", "#ff6b6b"),
        ]

        for label, diff, color in difficulties:
            btn = tk.Button(
                btn_frame, text=label, font=("Helvetica", 15, "bold"),
                bg=self.COLORS["panel"], fg=color,
                activebackground=self.COLORS["cell_bg"],
                activeforeground=color,
                relief="flat", cursor="hand2",
                width=20, height=2,
                command=lambda d=diff: self._start_game(d)
            )
            btn.pack(pady=6)

        # Footer
        tk.Label(menu, text="Each player gets 3 hints! Take turns guessing words! Have fun! 🎉",
                 font=("Helvetica", 10), bg=self.COLORS["bg"],
                 fg=self.COLORS["text_dim"]).pack(pady=(30, 0))

    def _start_game(self, difficulty):
        """Generate puzzle and show game board."""
        config = {
            "easy":   (3, 3),
            "medium": (4, 5),
            "hard":   (5, 6),
        }
        across_count, down_count = config[difficulty]

        # Show loading
        for w in self.root.winfo_children():
            w.destroy()
        loading = tk.Label(self.root, text="Generating puzzle...",
                           font=("Helvetica", 18), bg=self.COLORS["bg"],
                           fg=self.COLORS["text"])
        loading.place(relx=0.5, rely=0.5, anchor="center")
        self.root.update()

        gen = CrosswordGenerator(across_count, down_count, max_grid=18)
        result = gen.generate(attempts=150)

        if not result:
            messagebox.showerror("Error", "Could not generate puzzle. Try again.")
            self._show_menu()
            return

        self.grid_data, self.placements, self.rows, self.cols = result
        self.difficulty = difficulty
        self.current_player = "A"
        self.scores = {"A": 0, "B": 0}
        self.hints = {"A": 3, "B": 3}
        self.solved = {i: False for i in range(len(self.placements))}
        self.selected_word = None
        self.game_started = True

        # Build word-to-cells mapping
        self.word_cells = {}
        for idx, (word, clue, row, col, d) in enumerate(self.placements):
            dr = 0 if d == "across" else 1
            dc = 1 if d == "across" else 0
            cells = [(row + dr * i, col + dc * i) for i in range(len(word))]
            self.word_cells[idx] = cells

        # Number the words
        self._assign_numbers()

        self._build_ui()

    def _assign_numbers(self):
        """Assign clue numbers to starting cells."""
        starts = {}
        for idx, (word, clue, row, col, d) in enumerate(self.placements):
            if (row, col) not in starts:
                starts[(row, col)] = []
            starts[(row, col)].append(idx)

        sorted_starts = sorted(starts.keys(), key=lambda x: (x[0], x[1]))
        self.cell_numbers = {}
        self.word_numbers = {}
        num = 1
        for (r, c) in sorted_starts:
            self.cell_numbers[(r, c)] = num
            for idx in starts[(r, c)]:
                self.word_numbers[idx] = num
            num += 1

    def _build_ui(self):
        """Construct the game interface."""
        for w in self.root.winfo_children():
            w.destroy()

        # Calculate window size
        cell_size = 48
        grid_w = self.cols * cell_size + 40
        panel_w = 340
        total_w = max(grid_w + panel_w + 40, 900)
        total_h = max(self.rows * cell_size + 280, 680)
        self.root.geometry(f"{total_w}x{total_h}")

        # ── Header bar ──
        header = tk.Frame(self.root, bg=self.COLORS["header_bg"], height=70)
        header.pack(fill="x")
        header.pack_propagate(False)

        hinner = tk.Frame(header, bg=self.COLORS["header_bg"])
        hinner.pack(expand=True)

        # Player A info
        self.pa_frame = tk.Frame(hinner, bg=self.COLORS["header_bg"])
        self.pa_frame.pack(side="left", padx=30)
        self.pa_label = tk.Label(self.pa_frame, text="⭐ PLAYER 1 (Across)",
                                 font=("Helvetica", 13, "bold"),
                                 bg=self.COLORS["header_bg"],
                                 fg=self.COLORS["player_a"])
        self.pa_label.pack()
        self.pa_score = tk.Label(self.pa_frame, text="Score: 0",
                                 font=("Helvetica", 11),
                                 bg=self.COLORS["header_bg"],
                                 fg=self.COLORS["text_dim"])
        self.pa_score.pack()

        # Center info
        center = tk.Frame(hinner, bg=self.COLORS["header_bg"])
        center.pack(side="left", padx=40)
        self.turn_label = tk.Label(center, text="⭐ PLAYER 1's TURN!",
                                   font=("Helvetica", 16, "bold"),
                                   bg=self.COLORS["header_bg"],
                                   fg=self.COLORS["player_a"])
        self.turn_label.pack()
        diff_text = self.difficulty.upper()
        tk.Label(center, text=f"Difficulty: {diff_text}",
                 font=("Helvetica", 10),
                 bg=self.COLORS["header_bg"],
                 fg=self.COLORS["text_dim"]).pack()

        # Player B info
        self.pb_frame = tk.Frame(hinner, bg=self.COLORS["header_bg"])
        self.pb_frame.pack(side="left", padx=30)
        self.pb_label = tk.Label(self.pb_frame, text="  PLAYER 2 (Down)",
                                 font=("Helvetica", 13, "bold"),
                                 bg=self.COLORS["header_bg"],
                                 fg=self.COLORS["text_dim"])
        self.pb_label.pack()
        self.pb_score = tk.Label(self.pb_frame, text="Score: 0",
                                 font=("Helvetica", 11),
                                 bg=self.COLORS["header_bg"],
                                 fg=self.COLORS["text_dim"])
        self.pb_score.pack()

        # ── Main content ──
        main = tk.Frame(self.root, bg=self.COLORS["bg"])
        main.pack(fill="both", expand=True, padx=15, pady=10)

        # Left: Grid
        grid_frame = tk.Frame(main, bg=self.COLORS["bg"])
        grid_frame.pack(side="left", anchor="n", padx=(10, 15), pady=10)

        self.canvas = tk.Canvas(grid_frame,
                                width=self.cols * cell_size + 4,
                                height=self.rows * cell_size + 4,
                                bg=self.COLORS["bg"],
                                highlightthickness=0)
        self.canvas.pack()

        self.cell_widgets = {}
        self.cell_values = {}
        self.cell_entries = {}

        for r in range(self.rows):
            for c in range(self.cols):
                x = c * cell_size + 2
                y = r * cell_size + 2
                if (r, c) in self.grid_data:
                    # Draw cell background
                    rect = self.canvas.create_rectangle(
                        x, y, x + cell_size, y + cell_size,
                        fill=self.COLORS["cell_bg"],
                        outline=self.COLORS["border"], width=1.5
                    )

                    # Number label
                    if (r, c) in self.cell_numbers:
                        self.canvas.create_text(
                            x + 8, y + 8,
                            text=str(self.cell_numbers[(r, c)]),
                            font=("Helvetica", 8, "bold"),
                            fill=self.COLORS["number"],
                            anchor="nw"
                        )

                    # Letter text (empty at start)
                    letter_id = self.canvas.create_text(
                        x + cell_size // 2, y + cell_size // 2 + 3,
                        text="",
                        font=("Consolas", 18, "bold"),
                        fill=self.COLORS["text"]
                    )

                    self.cell_widgets[(r, c)] = rect
                    self.cell_values[(r, c)] = ""
                    self.cell_entries[(r, c)] = letter_id

                    # Bind click
                    self.canvas.tag_bind(rect, "<Button-1>",
                                         lambda e, row=r, col=c: self._on_cell_click(row, col))
                    self.canvas.tag_bind(letter_id, "<Button-1>",
                                         lambda e, row=r, col=c: self._on_cell_click(row, col))
                else:
                    # Black/empty cell
                    self.canvas.create_rectangle(
                        x, y, x + cell_size, y + cell_size,
                        fill=self.COLORS["bg"],
                        outline=self.COLORS["bg"]
                    )

        # Right: Clue panel
        panel = tk.Frame(main, bg=self.COLORS["panel"], width=panel_w, relief="flat")
        panel.pack(side="left", fill="both", expand=True, anchor="n", pady=10)
        panel.pack_propagate(False)

        # Clue lists
        clue_container = tk.Frame(panel, bg=self.COLORS["panel"])
        clue_container.pack(fill="both", expand=True, padx=15, pady=10)

        # Across clues
        tk.Label(clue_container, text="➡️  ACROSS (Player 1)",
                 font=("Helvetica", 11, "bold"), bg=self.COLORS["panel"],
                 fg=self.COLORS["player_a"]).pack(anchor="w", pady=(5, 5))

        self.across_clue_frame = tk.Frame(clue_container, bg=self.COLORS["panel"])
        self.across_clue_frame.pack(fill="x", anchor="w")

        self.across_labels = {}
        for idx, (word, clue, row, col, d) in enumerate(self.placements):
            if d == "across":
                num = self.word_numbers[idx]
                lbl = tk.Label(self.across_clue_frame,
                               text=f"  {num}. {clue} ({len(word)} letters)",
                               font=("Helvetica", 10), bg=self.COLORS["panel"],
                               fg=self.COLORS["text_dim"], anchor="w",
                               wraplength=290, justify="left",
                               cursor="hand2", padx=5, pady=3)
                lbl.pack(fill="x")
                lbl.bind("<Button-1>", lambda e, i=idx: self._select_word(i))
                self.across_labels[idx] = lbl

        # Down clues
        tk.Label(clue_container, text="⬇️  DOWN (Player 2)",
                 font=("Helvetica", 11, "bold"), bg=self.COLORS["panel"],
                 fg=self.COLORS["player_b"]).pack(anchor="w", pady=(15, 5))

        self.down_clue_frame = tk.Frame(clue_container, bg=self.COLORS["panel"])
        self.down_clue_frame.pack(fill="x", anchor="w")

        self.down_labels = {}
        for idx, (word, clue, row, col, d) in enumerate(self.placements):
            if d == "down":
                num = self.word_numbers[idx]
                lbl = tk.Label(self.down_clue_frame,
                               text=f"  {num}. {clue} ({len(word)} letters)",
                               font=("Helvetica", 10), bg=self.COLORS["panel"],
                               fg=self.COLORS["text_dim"], anchor="w",
                               wraplength=290, justify="left",
                               cursor="hand2", padx=5, pady=3)
                lbl.pack(fill="x")
                lbl.bind("<Button-1>", lambda e, i=idx: self._select_word(i))
                self.down_labels[idx] = lbl

        # ── Bottom bar: Input + Buttons ──
        bottom = tk.Frame(self.root, bg=self.COLORS["header_bg"], height=90)
        bottom.pack(fill="x", side="bottom")
        bottom.pack_propagate(False)

        binner = tk.Frame(bottom, bg=self.COLORS["header_bg"])
        binner.pack(expand=True)

        # Selected clue display
        self.clue_display = tk.Label(binner, text="👈 Click a clue to start guessing!",
                                     font=("Helvetica", 12, "italic"),
                                     bg=self.COLORS["header_bg"],
                                     fg=self.COLORS["text_dim"])
        self.clue_display.pack(pady=(8, 5))

        btn_bar = tk.Frame(binner, bg=self.COLORS["header_bg"])
        btn_bar.pack()

        # Word entry
        tk.Label(btn_bar, text="Your guess: ", font=("Helvetica", 12),
                 bg=self.COLORS["header_bg"], fg=self.COLORS["text"]).pack(side="left")

        self.answer_var = tk.StringVar()
        self.answer_entry = tk.Entry(btn_bar, textvariable=self.answer_var,
                                     font=("Consolas", 16, "bold"), width=14,
                                     bg=self.COLORS["cell_bg"],
                                     fg=self.COLORS["text"],
                                     insertbackground=self.COLORS["text"],
                                     relief="flat", justify="center")
        self.answer_entry.pack(side="left", padx=8)
        self.answer_entry.bind("<Return>", lambda e: self._submit_answer())

        tk.Button(btn_bar, text="Submit", font=("Helvetica", 11, "bold"),
                  bg=self.COLORS["cell_active"], fg="white", relief="flat",
                  cursor="hand2", padx=15,
                  command=self._submit_answer).pack(side="left", padx=5)

        # Hint button
        self.hint_btn = tk.Button(btn_bar, text="💡 Hint (3)", font=("Helvetica", 11, "bold"),
                                  bg=self.COLORS["hint_btn"], fg="white", relief="flat",
                                  cursor="hand2", padx=12,
                                  command=self._use_hint)
        self.hint_btn.pack(side="left", padx=5)

        # Skip turn
        tk.Button(btn_bar, text="Skip Turn", font=("Helvetica", 11),
                  bg=self.COLORS["cell_empty"], fg=self.COLORS["text_dim"],
                  relief="flat", cursor="hand2", padx=10,
                  command=self._skip_turn).pack(side="left", padx=5)

        # New Game
        tk.Button(btn_bar, text="New Game", font=("Helvetica", 11),
                  bg=self.COLORS["cell_empty"], fg=self.COLORS["text_dim"],
                  relief="flat", cursor="hand2", padx=10,
                  command=self._show_menu).pack(side="left", padx=5)

        # Keyboard binding
        self.root.bind("<Key>", self._on_key)
        self.answer_entry.focus_set()

    def _on_cell_click(self, row, col):
        """When a cell is clicked, find and select the relevant word."""
        direction = "across" if self.current_player == "A" else "down"
        for idx, cells in self.word_cells.items():
            if (row, col) in cells and self.placements[idx][4] == direction:
                if not self.solved.get(idx, False):
                    self._select_word(idx)
                    return

        # Try any unsolved word containing this cell for current player
        for idx, cells in self.word_cells.items():
            if (row, col) in cells and self.placements[idx][4] == direction:
                if not self.solved.get(idx, False):
                    self._select_word(idx)
                    return

    def _select_word(self, idx):
        """Highlight a word and its clue."""
        word, clue, row, col, d = self.placements[idx]

        # Check if this word belongs to current player
        expected_dir = "across" if self.current_player == "A" else "down"
        if d != expected_dir:
            player_name = "1 (Across)" if expected_dir == "across" else "2 (Down)"
            messagebox.showinfo("Oops! Wrong direction",
                                f"It's Player {player_name}'s turn!\n"
                                f"Pick a{'n across ➡️' if expected_dir == 'across' else ' down ⬇️'} clue.")
            return

        if self.solved.get(idx, False):
            messagebox.showinfo("Already done! ✅", "This word is already solved! Pick another one.")
            return

        self.selected_word = idx
        self.selected_cells = self.word_cells[idx]

        # Reset all cell colors
        for (r, c), rect in self.cell_widgets.items():
            if any(self.solved.get(i) and (r, c) in self.word_cells[i]
                   for i in self.solved if self.solved.get(i)):
                self.canvas.itemconfig(rect, fill=self.COLORS["cell_correct"])
            else:
                self.canvas.itemconfig(rect, fill=self.COLORS["cell_bg"])

        # Highlight selected word cells
        color = self.COLORS["player_a"] if d == "across" else self.COLORS["player_b"]
        for (r, c) in self.selected_cells:
            self.canvas.itemconfig(self.cell_widgets[(r, c)], fill=color)

        # Reset clue label highlights
        all_labels = {**self.across_labels, **self.down_labels}
        for i, lbl in all_labels.items():
            if self.solved.get(i):
                lbl.configure(fg=self.COLORS["cell_correct"])
            else:
                lbl.configure(fg=self.COLORS["text_dim"], bg=self.COLORS["panel"])

        # Highlight active clue
        if idx in all_labels:
            all_labels[idx].configure(fg=self.COLORS["text"],
                                      bg=self.COLORS["clue_highlight"])

        num = self.word_numbers[idx]
        first_letter = word[0]
        self.clue_display.config(
            text=f"{'🔶' if d == 'across' else '🔷'} {num}-{d.upper()}: {clue}  •  {len(word)} letters, starts with '{first_letter}'",
            fg=color
        )

        self.answer_var.set("")
        self.answer_entry.focus_set()

    def _submit_answer(self):
        """Check the submitted answer."""
        if self.selected_word is None:
            messagebox.showinfo("Pick a word first! 🤔", "Click on a clue from the list to get started!")
            return

        answer = self.answer_var.get().strip().upper()
        word, clue, row, col, d = self.placements[self.selected_word]

        if len(answer) != len(word):
            messagebox.showwarning("Hmm... 🤔",
                                   f"The word needs {len(word)} letters, but you typed {len(answer)}.\nTry again!")
            return

        if answer == word:
            # Correct!
            self.solved[self.selected_word] = True
            self.scores[self.current_player] += 10

            # Fill cells green
            for i, (r, c) in enumerate(self.selected_cells):
                self.canvas.itemconfig(self.cell_widgets[(r, c)],
                                       fill=self.COLORS["cell_correct"])
                self.canvas.itemconfig(self.cell_entries[(r, c)],
                                       text=word[i], fill="white")
                self.cell_values[(r, c)] = word[i]

            # Update clue label
            all_labels = {**self.across_labels, **self.down_labels}
            if self.selected_word in all_labels:
                all_labels[self.selected_word].configure(
                    fg=self.COLORS["cell_correct"],
                    bg=self.COLORS["panel"]
                )

            self.selected_word = None
            self.answer_var.set("")
            self._update_scores()

            # Check win condition
            if all(self.solved.values()):
                self._game_over()
                return

            # Switch turn
            self._switch_turn()
        else:
            # Wrong — flash red briefly
            for (r, c) in self.selected_cells:
                self.canvas.itemconfig(self.cell_widgets[(r, c)],
                                       fill=self.COLORS["cell_wrong"])
            self.root.after(500, self._restore_selection_color)

            self.answer_var.set("")
            # Small penalty — keep it fun!
            self.scores[self.current_player] = max(0, self.scores[self.current_player] - 1)
            self._update_scores()
            # Let them try again on easy, switch on medium/hard
            if self.difficulty != "easy":
                self._switch_turn()

    def _restore_selection_color(self):
        """Restore selected cells to normal."""
        if self.selected_word is not None:
            d = self.placements[self.selected_word][4]
            color = self.COLORS["player_a"] if d == "across" else self.COLORS["player_b"]
            for (r, c) in self.selected_cells:
                self.canvas.itemconfig(self.cell_widgets[(r, c)], fill=color)
        else:
            for (r, c) in self.selected_cells:
                if not any(self.solved.get(i) and (r, c) in self.word_cells[i]
                           for i in self.solved if self.solved.get(i)):
                    self.canvas.itemconfig(self.cell_widgets[(r, c)],
                                           fill=self.COLORS["cell_bg"])

    def _use_hint(self):
        """Reveal a random unrevealed letter of the selected word."""
        if self.selected_word is None:
            messagebox.showinfo("Pick a word first! 🤔", "Click a clue first, then use a hint!")
            return

        p = self.current_player
        player_num = "1" if p == "A" else "2"
        if self.hints[p] <= 0:
            messagebox.showinfo("No hints left! 😅", f"Player {player_num} used all their hints!\nYou can do it without help!")
            return

        word = self.placements[self.selected_word][0]
        cells = self.selected_cells

        # Find unrevealed cells in this word
        unrevealed = [(i, r, c) for i, (r, c) in enumerate(cells)
                      if self.cell_values.get((r, c), "") != word[i]]

        if not unrevealed:
            messagebox.showinfo("All shown! ✨", "All letters are already on the board!")
            return

        # Reveal one random letter
        i, r, c = random.choice(unrevealed)
        self.cell_values[(r, c)] = word[i]
        self.canvas.itemconfig(self.cell_entries[(r, c)],
                               text=word[i], fill=self.COLORS["cell_revealed"])
        self.canvas.itemconfig(self.cell_widgets[(r, c)],
                               fill=self.COLORS["hint_btn"])

        self.hints[p] -= 1
        self.hint_btn.config(text=f"💡 Hint ({self.hints[p]})")

        # After 800ms, restore color
        self.root.after(800, lambda: self._restore_hint_cell(r, c))

    def _restore_hint_cell(self, r, c):
        """Restore hint cell color to selection color."""
        if self.selected_word is not None:
            d = self.placements[self.selected_word][4]
            color = self.COLORS["player_a"] if d == "across" else self.COLORS["player_b"]
            if (r, c) in self.selected_cells:
                self.canvas.itemconfig(self.cell_widgets[(r, c)], fill=color)

    def _skip_turn(self):
        """Skip current player's turn."""
        self.selected_word = None
        self.answer_var.set("")
        # Reset highlights
        for (r, c), rect in self.cell_widgets.items():
            if any(self.solved.get(i) and (r, c) in self.word_cells[i]
                   for i in self.solved if self.solved.get(i)):
                self.canvas.itemconfig(rect, fill=self.COLORS["cell_correct"])
            else:
                self.canvas.itemconfig(rect, fill=self.COLORS["cell_bg"])
        self._switch_turn()

    def _switch_turn(self):
        """Toggle between Player A and B."""
        # Check if current player has any unsolved words
        self.current_player = "B" if self.current_player == "A" else "A"

        expected_dir = "across" if self.current_player == "A" else "down"
        has_words = any(
            not self.solved[i] for i, (w, cl, r, c, d) in enumerate(self.placements)
            if d == expected_dir
        )

        # If no words left for this player, switch again or end
        if not has_words:
            if all(self.solved.values()):
                self._game_over()
                return
            # Other player still has words
            self.current_player = "B" if self.current_player == "A" else "A"

        self._update_turn_display()
        self.selected_word = None
        player_num = "1" if self.current_player == "A" else "2"
        self.clue_display.config(
            text=f"👈 Player {player_num}'s turn — pick a clue!",
            fg=self.COLORS[f"player_{self.current_player.lower()}"]
        )
        self.hint_btn.config(text=f"💡 Hint ({self.hints[self.current_player]})")

    def _update_turn_display(self):
        """Update header to reflect current turn."""
        if self.current_player == "A":
            self.turn_label.config(text="⭐ PLAYER 1's TURN!", fg=self.COLORS["player_a"])
            self.pa_label.config(text="⭐ PLAYER 1 (Across)", fg=self.COLORS["player_a"])
            self.pb_label.config(text="  PLAYER 2 (Down)", fg=self.COLORS["text_dim"])
        else:
            self.turn_label.config(text="⭐ PLAYER 2's TURN!", fg=self.COLORS["player_b"])
            self.pa_label.config(text="  PLAYER 1 (Across)", fg=self.COLORS["text_dim"])
            self.pb_label.config(text="⭐ PLAYER 2 (Down)", fg=self.COLORS["player_b"])

    def _update_scores(self):
        """Refresh score display."""
        self.pa_score.config(text=f"Score: {self.scores['A']}")
        self.pb_score.config(text=f"Score: {self.scores['B']}")

    def _game_over(self):
        """Show game over screen."""
        sa, sb = self.scores["A"], self.scores["B"]
        if sa > sb:
            winner = "🏆 PLAYER 1 WINS! Amazing job!"
            color = self.COLORS["player_a"]
        elif sb > sa:
            winner = "🏆 PLAYER 2 WINS! You're a star!"
            color = self.COLORS["player_b"]
        else:
            winner = "🤝 IT'S A TIE! You're both awesome!"
            color = self.COLORS["text"]

        msg = (f"{winner}\n\n"
               f"⭐ Player 1 (Across): {sa} points\n"
               f"⭐ Player 2 (Down): {sb} points\n\n"
               f"Great game! Want to play again?")

        result = messagebox.askyesno("Game Over! 🎉", msg)
        if result:
            self._show_menu()

    def _on_key(self, event):
        """Global key handler."""
        if event.widget == self.answer_entry:
            return  # Let the entry handle its own input
        ch = event.char.upper()
        if ch in string.ascii_uppercase:
            self.answer_entry.focus_set()
            self.answer_var.set(self.answer_var.get() + ch)

    def run(self):
        """Start the application."""
        self.root.mainloop()


# ─────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────
if __name__ == "__main__":
    game = CrosswordGame()
    game.run()
