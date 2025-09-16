#!/usr/bin/env python3
"""
Algorithm Recommender System
A tool that suggests the best data structure for a given problem based on requirements.
"""

from recommender import AlgorithmRecommender
from ui import ConsoleInterface

def main():
    """Main entry point for the algorithm recommender."""
    print("🧠 Algorithm & Data Structure Recommender")
    print("=" * 50)
    print("Welcome! I'll help you choose the best data structure for your problem.\n")
    
    recommender = AlgorithmRecommender()
    interface = ConsoleInterface(recommender)
    
    interface.start()

if __name__ == "__main__":
    main()