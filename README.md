# ♟️ Chess Analyzer with Stockfish

A simple Python interface to interact with the powerful Stockfish chess engine. This tool allows you to analyze chess positions, get best moves, evaluate positions, and explore chess games programmatically.

## 🚀 Features

- **Position Analysis**: Analyze any chess position from FEN notation or move sequences
- **Best Move Calculation**: Get the best move for any position with detailed evaluation
- **Interactive Mode**: User-friendly interactive interface for chess analysis
- **Demo Mode**: Demonstration of various analysis capabilities
- **Move Sequence Analysis**: Analyze entire games move by move
- **UCI Protocol**: Direct communication with Stockfish using the Universal Chess Interface

## 📋 Prerequisites

### Install Stockfish

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install stockfish
```

**macOS:**
```bash
brew install stockfish
```

**Windows:**
Download from [https://stockfishchess.org/download/](https://stockfishchess.org/download/)

### Python Requirements
This project uses only Python's standard library - no additional packages required!

## 🛠️ Installation

1. Clone or download this repository
2. Make sure Stockfish is installed and accessible in your PATH
3. Make the script executable (optional):
   ```bash
   chmod +x chess_analyzer.py
   ```

## 🎮 Usage

### Interactive Mode (Recommended for beginners)

Run the script in interactive mode to explore different analysis options:

```bash
python3 chess_analyzer.py
```

Choose option 1 for interactive mode, which provides:
- Analysis of the starting position
- Custom FEN position analysis
- Move sequence analysis
- Best move calculation

### Demo Mode

See a demonstration of various analysis capabilities:

```bash
python3 chess_analyzer.py demo
```

Or choose option 2 when prompted.

### Programmatic Usage

You can also import and use the `StockfishEngine` class in your own Python scripts:

```python
from chess_analyzer import StockfishEngine

# Initialize the engine
engine = StockfishEngine(depth=15)

# Analyze starting position
engine.set_position()
best_move, analysis = engine.get_best_move()
print(f"Best move: {best_move}")
print(f"Evaluation: {analysis}")

# Analyze a specific position
engine.set_position(moves=["e2e4", "e7e5", "g1f3"])
best_move, analysis = engine.get_best_move()
print(f"Best move after 1.e4 e5 2.Nf3: {best_move}")

# Clean up
engine.quit()
```

## 📖 Examples

### Example 1: Analyzing the Italian Game Opening

```python
from chess_analyzer import StockfishEngine

engine = StockfishEngine()

# Italian Game: 1.e4 e5 2.Nf3 Nc6 3.Bc4
italian_moves = ["e2e4", "e7e5", "g1f3", "b8c6", "f1c4"]
engine.set_position(moves=italian_moves)

best_move, analysis = engine.get_best_move()
print(f"Best move: {best_move}")
print(f"Evaluation: {analysis['score_value']/100:.2f}")

engine.quit()
```

### Example 2: Analyzing from FEN

```python
from chess_analyzer import StockfishEngine

engine = StockfishEngine()

# Analyze a specific position using FEN
fen = "r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4"
engine.set_position(fen=fen)

best_move, analysis = engine.get_best_move()
print(f"Best move: {best_move}")

engine.quit()
```

## 🔧 Configuration

### Engine Settings

You can customize the engine behavior:

```python
# Initialize with custom depth and path
engine = StockfishEngine(
    stockfish_path="/custom/path/to/stockfish",  # Custom stockfish path
    depth=20  # Deeper analysis (slower but more accurate)
)
```

### Understanding the Output

The analysis returns information including:
- **Best Move**: In algebraic notation (e.g., "e2e4")
- **Score**: 
  - Centipawns (cp): 100 centipawns = 1 pawn advantage
  - Mate: "mate 3" means mate in 3 moves
- **Depth**: How many moves ahead the engine calculated
- **Principal Variation**: The expected best line of play

## 🎯 Move Notation

This script uses **coordinate notation** for moves:
- `e2e4` = pawn from e2 to e4
- `g1f3` = knight from g1 to f3
- `e1g1` = king from e1 to g1 (castling)
- `e7e8q` = pawn promotion to queen

## 🐛 Troubleshooting

### "Stockfish not found" Error

1. Make sure Stockfish is installed:
   ```bash
   which stockfish  # Should return the path to stockfish
   ```

2. If installed in a custom location, specify the path:
   ```python
   engine = StockfishEngine(stockfish_path="/path/to/your/stockfish")
   ```

### Permission Errors

Make sure the script is executable:
```bash
chmod +x chess_analyzer.py
```

### Engine Not Responding

If the engine seems stuck:
1. Try reducing the search depth
2. Make sure you're using valid FEN notation
3. Check that moves are in correct coordinate notation

## 🎓 Learning Resources

- [Stockfish Official Website](https://stockfishchess.org/)
- [UCI Protocol Documentation](http://wbec-ridderkerk.nl/html/UCIProtocol.html)
- [FEN Notation Guide](https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation)
- [Chess Programming Wiki](https://www.chessprogramming.org/)

## 📄 License

This project is released under the MIT License. Stockfish itself is licensed under the GNU GPL v3.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

Happy chess analyzing! ♟️✨

