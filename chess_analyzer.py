#!/usr/bin/env python3
"""
Simple Stockfish Chess Engine Interaction Script
================================================

This script provides a simple interface to interact with the Stockfish chess engine.
You can analyze positions, get best moves, evaluate positions, and play interactively.
"""

import subprocess
import time
import re
from typing import Optional, List, Dict, Tuple


class StockfishEngine:
    """A simple interface to the Stockfish chess engine using UCI protocol."""
    
    def __init__(self, stockfish_path: str = "stockfish", depth: int = 15):
        """
        Initialize the Stockfish engine.
        
        Args:
            stockfish_path: Path to the stockfish binary
            depth: Default search depth for analysis
        """
        self.depth = depth
        self.process = None
        self.stockfish_path = stockfish_path
        self._start_engine()
    
    def _start_engine(self):
        """Start the Stockfish process."""
        try:
            self.process = subprocess.Popen(
                [self.stockfish_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            # Initialize UCI
            self._send_command("uci")
            self._wait_for_response("uciok")
            self._send_command("isready")
            self._wait_for_response("readyok")
            print("✅ Stockfish engine initialized successfully!")
        except FileNotFoundError:
            raise FileNotFoundError("Stockfish not found. Please install stockfish or provide the correct path.")
    
    def _send_command(self, command: str):
        """Send a command to the engine."""
        if self.process and self.process.stdin:
            self.process.stdin.write(command + "\n")
            self.process.stdin.flush()
    
    def _wait_for_response(self, expected: str = None) -> List[str]:
        """Wait for response from engine."""
        responses = []
        if not self.process or not self.process.stdout:
            return responses
            
        while True:
            line = self.process.stdout.readline().strip()
            if not line:
                break
            responses.append(line)
            if expected and expected in line:
                break
                
        return responses
    
    def set_position(self, fen: str = None, moves: List[str] = None):
        """
        Set the current position.
        
        Args:
            fen: FEN string for the position (if None, uses starting position)
            moves: List of moves in algebraic notation
        """
        if fen:
            command = f"position fen {fen}"
        else:
            command = "position startpos"
            
        if moves:
            command += " moves " + " ".join(moves)
            
        self._send_command(command)
    
    def get_best_move(self, depth: int = None) -> Tuple[str, Dict]:
        """
        Get the best move for the current position.
        
        Args:
            depth: Search depth (uses default if None)
            
        Returns:
            Tuple of (best_move, analysis_info)
        """
        search_depth = depth or self.depth
        self._send_command(f"go depth {search_depth}")
        
        responses = []
        best_move = ""
        analysis_info = {}
        
        while True:
            line = self.process.stdout.readline().strip()
            if not line:
                break
            responses.append(line)
            
            if line.startswith("info"):
                # Parse analysis information
                if "depth" in line and "score" in line and "pv" in line:
                    parts = line.split()
                    try:
                        depth_idx = parts.index("depth") + 1
                        score_idx = parts.index("score") + 1
                        pv_idx = parts.index("pv") + 1
                        
                        analysis_info = {
                            "depth": int(parts[depth_idx]),
                            "score_type": parts[score_idx],
                            "score_value": int(parts[score_idx + 1]) if score_idx + 1 < len(parts) else 0,
                            "principal_variation": parts[pv_idx:pv_idx + 5]  # First 5 moves of PV
                        }
                    except (ValueError, IndexError):
                        pass
            
            elif line.startswith("bestmove"):
                best_move = line.split()[1]
                break
                
        return best_move, analysis_info
    
    def evaluate_position(self, depth: int = None) -> Dict:
        """
        Evaluate the current position.
        
        Args:
            depth: Search depth
            
        Returns:
            Dictionary with evaluation information
        """
        _, analysis = self.get_best_move(depth)
        return analysis
    
    def analyze_moves(self, moves: List[str], depth: int = None) -> List[Dict]:
        """
        Analyze a sequence of moves.
        
        Args:
            moves: List of moves in algebraic notation
            depth: Search depth
            
        Returns:
            List of analysis for each position
        """
        results = []
        
        for i, move in enumerate(moves):
            self.set_position(moves=moves[:i+1])
            analysis = self.evaluate_position(depth)
            analysis["move"] = move
            analysis["move_number"] = i + 1
            results.append(analysis)
            
        return results
    
    def quit(self):
        """Quit the engine."""
        if self.process:
            self._send_command("quit")
            self.process.wait()
            self.process = None
            print("👋 Stockfish engine closed.")


def format_score(score_type: str, score_value: int) -> str:
    """Format the score for display."""
    if score_type == "cp":
        # Centipawns
        return f"{score_value/100:.2f}"
    elif score_type == "mate":
        # Mate in N moves
        return f"Mate in {abs(score_value)}" if score_value > 0 else f"Mated in {abs(score_value)}"
    return f"{score_type} {score_value}"


def interactive_mode():
    """Run the interactive chess analysis mode."""
    print("🏁 Starting Interactive Chess Analysis")
    print("=" * 50)
    
    engine = StockfishEngine()
    
    try:
        while True:
            print("\nOptions:")
            print("1. Analyze starting position")
            print("2. Set custom FEN position")
            print("3. Analyze a sequence of moves")
            print("4. Get best move from current position")
            print("5. Quit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                print("\n📋 Analyzing starting position...")
                engine.set_position()
                best_move, analysis = engine.get_best_move()
                
                print(f"🎯 Best move: {best_move}")
                if analysis:
                    print(f"📊 Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
                    print(f"🔍 Search depth: {analysis.get('depth', 'N/A')}")
                    if analysis.get('principal_variation'):
                        print(f"📈 Principal variation: {' '.join(analysis['principal_variation'])}")
            
            elif choice == "2":
                fen = input("Enter FEN string: ").strip()
                try:
                    engine.set_position(fen=fen)
                    best_move, analysis = engine.get_best_move()
                    
                    print(f"🎯 Best move: {best_move}")
                    if analysis:
                        print(f"📊 Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
                        print(f"🔍 Search depth: {analysis.get('depth', 'N/A')}")
                except Exception as e:
                    print(f"❌ Error: {e}")
            
            elif choice == "3":
                moves_input = input("Enter moves separated by spaces (e.g., e2e4 e7e5 g1f3): ").strip()
                if moves_input:
                    moves = moves_input.split()
                    print(f"\n📋 Analyzing {len(moves)} moves...")
                    
                    analyses = engine.analyze_moves(moves)
                    for analysis in analyses:
                        move_num = analysis.get('move_number', 0)
                        move = analysis.get('move', '')
                        score = format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))
                        depth = analysis.get('depth', 'N/A')
                        
                        print(f"Move {move_num}: {move} | Eval: {score} | Depth: {depth}")
            
            elif choice == "4":
                best_move, analysis = engine.get_best_move()
                print(f"🎯 Best move: {best_move}")
                if analysis:
                    print(f"📊 Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
                    print(f"🔍 Search depth: {analysis.get('depth', 'N/A')}")
                    if analysis.get('principal_variation'):
                        print(f"📈 Principal variation: {' '.join(analysis['principal_variation'])}")
            
            elif choice == "5":
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-5.")
                
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    finally:
        engine.quit()


def demo_analysis():
    """Run a demonstration of the chess analysis capabilities."""
    print("🚀 Stockfish Chess Analysis Demo")
    print("=" * 40)
    
    engine = StockfishEngine(depth=12)
    
    try:
        # Analyze starting position
        print("\n1️⃣ Analyzing starting position...")
        engine.set_position()
        best_move, analysis = engine.get_best_move()
        print(f"   Best move: {best_move}")
        print(f"   Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
        
        # Analyze a famous opening
        print("\n2️⃣ Analyzing Italian Game opening (e2e4 e7e5 g1f3 b8c6 f1c4)...")
        italian_moves = ["e2e4", "e7e5", "g1f3", "b8c6", "f1c4"]
        engine.set_position(moves=italian_moves)
        best_move, analysis = engine.get_best_move()
        print(f"   Best move: {best_move}")
        print(f"   Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
        
        # Analyze a tactical position
        print("\n3️⃣ Analyzing a tactical position (Scholar's Mate setup)...")
        scholars_moves = ["e2e4", "e7e5", "d1h5", "b8c6", "f1c4", "g8f6"]
        engine.set_position(moves=scholars_moves)
        best_move, analysis = engine.get_best_move()
        print(f"   Best move: {best_move}")
        print(f"   Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
        
        # Analyze from a FEN position (endgame)
        print("\n4️⃣ Analyzing a King and Pawn endgame...")
        endgame_fen = "8/8/8/8/8/8/4K3/4k3 w - - 0 1"
        engine.set_position(fen=endgame_fen)
        best_move, analysis = engine.get_best_move()
        print(f"   Best move: {best_move}")
        print(f"   Evaluation: {format_score(analysis.get('score_type', ''), analysis.get('score_value', 0))}")
        
    except Exception as e:
        print(f"❌ Error during demo: {e}")
    finally:
        engine.quit()


if __name__ == "__main__":
    import sys
    
    print("♟️  Stockfish Chess Analyzer")
    print("=" * 30)
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_analysis()
    else:
        print("\nChoose mode:")
        print("1. Interactive mode")
        print("2. Demo mode")
        
        choice = input("Enter choice (1 or 2): ").strip()
        
        if choice == "1":
            interactive_mode()
        elif choice == "2":
            demo_analysis()
        else:
            print("Invalid choice. Running interactive mode...")
            interactive_mode()
