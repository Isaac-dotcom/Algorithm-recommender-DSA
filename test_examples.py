"""
Test suite and examples for the Algorithm Recommender System.
"""

import unittest
from recommender import AlgorithmRecommender, ProblemRequirements
from data_structures import OperationType

class TestAlgorithmRecommender(unittest.TestCase):
    """Test cases for the recommendation engine."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.recommender = AlgorithmRecommender()
    
    def test_hash_table_recommendation(self):
        """Test that hash table is recommended for key-value lookups."""
        description = "I need fast lookups by user ID in a web application with millions of users"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Hash table should be the top recommendation
        self.assertEqual(recommendations[0].data_structure, "Hash Table")
        self.assertGreater(recommendations[0].score, 60)
    
    def test_stack_recommendation(self):
        """Test that stack is recommended for undo functionality."""
        description = "I need to implement undo functionality in a text editor"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Stack should be highly recommended
        stack_rec = next((rec for rec in recommendations if rec.data_structure == "Stack"), None)
        self.assertIsNotNone(stack_rec)
        self.assertGreater(stack_rec.score, 60)
    
    def test_queue_recommendation(self):
        """Test that queue is recommended for task scheduling."""
        description = "I need to schedule tasks in first-come-first-served order"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Queue should be recommended
        queue_rec = next((rec for rec in recommendations if rec.data_structure == "Queue"), None)
        self.assertIsNotNone(queue_rec)
        self.assertGreater(queue_rec.score, 60)
    
    def test_trie_recommendation(self):
        """Test that trie is recommended for autocomplete."""
        description = "I need autocomplete functionality for a search engine with prefix matching"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Trie should be highly recommended
        trie_rec = next((rec for rec in recommendations if rec.data_structure == "Trie (Prefix Tree)"), None)
        self.assertIsNotNone(trie_rec)
        self.assertGreater(trie_rec.score, 70)
    
    def test_heap_recommendation(self):
        """Test that heap is recommended for priority-based operations."""
        description = "I need to find the top 10 highest scores frequently in a gaming leaderboard"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Heap should be recommended
        heap_rec = next((rec for rec in recommendations if rec.data_structure == "Heap"), None)
        self.assertIsNotNone(heap_rec)
        self.assertGreater(heap_rec.score, 60)
    
    def test_array_recommendation(self):
        """Test that array is recommended for mathematical computations."""
        description = "I need to perform mathematical operations on numeric data with frequent access by index"
        recommendations = self.recommender.recommend_from_description(description)
        
        # Array should be recommended
        array_rec = next((rec for rec in recommendations if rec.data_structure == "Array"), None)
        self.assertIsNotNone(array_rec)
        self.assertGreater(array_rec.score, 60)
    
    def test_problem_analysis(self):
        """Test problem description analysis."""
        description = "I frequently search and insert data, performance is critical, memory is limited"
        requirements = self.recommender.analyze_problem_description(description)
        
        self.assertIn(OperationType.SEARCH, requirements.operations)
        self.assertIn(OperationType.INSERT, requirements.operations)
        self.assertTrue(requirements.performance_critical)
        self.assertTrue(requirements.memory_constraints)
    
    def test_scoring_system(self):
        """Test the scoring system."""
        requirements = ProblemRequirements(
            operations=[OperationType.SEARCH, OperationType.INSERT],
            frequency={OperationType.SEARCH: "high", OperationType.INSERT: "medium"},
            data_size="large",
            memory_constraints=False,
            performance_critical=True,
            insertion_pattern="random",
            access_pattern="random",
            data_type="mixed",
            ordering_required=False,
            unique_keys=True,
            problem_domain="web_development"
        )
        
        # Hash table should score highly for this scenario
        hash_score = self.recommender.score_data_structure("hash_table", requirements)
        array_score = self.recommender.score_data_structure("array", requirements)
        
        self.assertGreater(hash_score, array_score)
    
    def test_all_data_structures_covered(self):
        """Test that all data structures can be recommended."""
        all_structures = set(ds.name for ds in self.recommender.data_structures.values())
        recommended_structures = set()
        
        test_descriptions = [
            "fast array access with indexing",
            "linked list for dynamic insertions",
            "stack for recursive operations",
            "queue for task scheduling",
            "priority queue for event scheduling",
            "hash table for fast lookups",
            "binary tree for hierarchical data",
            "binary search tree for sorted data",
            "heap for priority operations",
            "graph for network relationships",
            "trie for string prefix matching"
        ]
        
        for description in test_descriptions:
            recommendations = self.recommender.recommend_from_description(description)
            for rec in recommendations:
                recommended_structures.add(rec.data_structure)
        
        # Should cover most data structures
        coverage = len(recommended_structures) / len(all_structures)
        self.assertGreater(coverage, 0.8)  # At least 80% coverage

def run_example_scenarios():
    """Run example scenarios to demonstrate the recommender."""
    recommender = AlgorithmRecommender()
    
    scenarios = [
        {
            "title": "Web Application User Cache",
            "description": "I need to store user sessions in a web application. I frequently look up users by session ID, occasionally remove expired sessions, and memory efficiency is important since I have millions of users.",
            "expected": "Hash Table"
        },
        {
            "title": "Text Editor Undo Feature",
            "description": "I'm building a text editor and need to implement undo functionality. I frequently add new operations and occasionally need to undo the most recent operations.",
            "expected": "Stack"
        },
        {
            "title": "Print Job Queue",
            "description": "I need to manage print jobs in an office printer. Jobs should be processed in the order they were submitted, and I occasionally need to add new jobs.",
            "expected": "Queue"
        },
        {
            "title": "Autocomplete System",
            "description": "I'm building an autocomplete feature for a search engine. I need fast prefix matching for millions of words and want to be memory efficient for common prefixes.",
            "expected": "Trie"
        },
        {
            "title": "Gaming Leaderboard",
            "description": "I need to maintain a leaderboard for a gaming application. I frequently update player scores and need to quickly find the top players.",
            "expected": "Heap"
        },
        {
            "title": "Navigation System",
            "description": "I'm building a GPS navigation system. I need to find shortest paths between locations, explore routes efficiently, and handle millions of road segments.",
            "expected": "Graph"
        },
        {
            "title": "Database Index",
            "description": "I need to create an index for a database table. I frequently search for records by key, occasionally insert new records, and need to maintain sorted order for range queries.",
            "expected": "Binary Search Tree"
        },
        {
            "title": "Mathematical Computation",
            "description": "I'm doing mathematical computations on large arrays of numbers. I need fast access by index, frequent arithmetic operations, and memory efficiency.",
            "expected": "Array"
        }
    ]
    
    print("🧪 RUNNING EXAMPLE SCENARIOS")
    print("="*60)
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{i}. {scenario['title']}")
        print(f"📝 Problem: {scenario['description']}")
        print(f"🎯 Expected: {scenario['expected']}")
        
        recommendations = recommender.recommend_from_description(scenario['description'])
        
        print(f"🏆 Top Recommendation: {recommendations[0].data_structure} (Score: {recommendations[0].score:.1f})")
        
        # Check if expected is in top 3
        top3_names = [rec.data_structure for rec in recommendations[:3]]
        if scenario['expected'] in top3_names:
            print("✅ Expected result in top 3 recommendations")
        else:
            print("❌ Expected result not in top 3 recommendations")
        
        print(f"📊 Top 3: {', '.join(top3_names)}")

if __name__ == "__main__":
    print("🔬 Running Algorithm Recommender Tests")
    print("="*50)
    
    # Run unit tests
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    print("\n" + "="*50)
    
    # Run example scenarios
    run_example_scenarios()
    
    print("\n✅ All tests and examples completed!")