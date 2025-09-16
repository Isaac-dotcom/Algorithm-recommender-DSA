"""
User interface for the Algorithm Recommender System.
"""

import sys
from typing import List
from recommender import AlgorithmRecommender, Recommendation
from data_structures import OperationType

class ConsoleInterface:
    """Console-based user interface for the recommender."""
    
    def __init__(self, recommender: AlgorithmRecommender):
        self.recommender = recommender
        self.running = True
    
    def start(self):
        """Start the interactive console interface."""
        while self.running:
            self.show_main_menu()
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                self.natural_language_mode()
            elif choice == "2":
                self.guided_mode()
            elif choice == "3":
                self.comparison_mode()
            elif choice == "4":
                self.show_examples()
            elif choice == "5":
                self.exit_application()
            else:
                print("❌ Invalid choice. Please try again.")
    
    def show_main_menu(self):
        """Display the main menu options."""
        print("\n" + "="*60)
        print("🧠 ALGORITHM & DATA STRUCTURE RECOMMENDER")
        print("="*60)
        print("1. 📝 Natural Language Mode (Describe your problem)")
        print("2. 🔧 Guided Mode (Answer specific questions)")
        print("3. ⚖️  Compare Data Structures")
        print("4. 💡 View Example Problems")
        print("5. 🚪 Exit")
        print("="*60)
    
    def natural_language_mode(self):
        """Handle natural language problem description."""
        print("\n🔤 NATURAL LANGUAGE MODE")
        print("-" * 30)
        print("Describe your problem in plain English. Include details about:")
        print("• What operations you need (search, insert, delete, etc.)")
        print("• How often you'll perform each operation")
        print("• Size of your data")
        print("• Performance requirements")
        print("• Memory constraints")
        print()
        print("Example: 'I need to frequently search for users by ID in a web application")
        print("         with millions of users where response time is critical.'")
        print()
        
        description = input("📋 Describe your problem: ").strip()
        
        if not description:
            print("❌ Please provide a problem description.")
            return
        
        print("\n🔍 Analyzing your problem...")
        recommendations = self.recommender.recommend_from_description(description)
        self.display_recommendations(recommendations)
        
        # Ask if user wants detailed explanation
        self.offer_detailed_explanation(recommendations, description)
    
    def guided_mode(self):
        """Handle guided questionnaire mode."""
        print("\n🔧 GUIDED MODE")
        print("-" * 20)
        print("I'll ask you specific questions to understand your requirements better.\n")
        
        # Collect requirements through questions
        requirements = self.collect_requirements()
        
        if requirements:
            print("\n🔍 Finding the best data structures for your needs...")
            recommendations = self.recommender.get_recommendations(requirements)
            self.display_recommendations(recommendations)
            self.offer_detailed_explanation(recommendations)
    
    def collect_requirements(self):
        """Collect requirements through guided questions."""
        from recommender import ProblemRequirements
        
        # Operations
        print("1️⃣ Which operations will you perform? (Select all that apply)")
        operations_map = {
            "1": OperationType.SEARCH,
            "2": OperationType.INSERT, 
            "3": OperationType.DELETE,
            "4": OperationType.ACCESS,
            "5": OperationType.UPDATE,
            "6": OperationType.ITERATE,
            "7": OperationType.SORT
        }
        
        print("   1. Search/Find elements")
        print("   2. Insert/Add elements")
        print("   3. Delete/Remove elements")
        print("   4. Access elements by position/key")
        print("   5. Update/Modify elements")
        print("   6. Iterate through all elements")
        print("   7. Sort elements")
        
        op_input = input("Enter numbers separated by commas (e.g., 1,2,3): ").strip()
        operations = []
        frequency = {}
        
        try:
            for num in op_input.split(","):
                num = num.strip()
                if num in operations_map:
                    operations.append(operations_map[num])
        except:
            print("❌ Invalid input format.")
            return None
        
        if not operations:
            print("❌ Please select at least one operation.")
            return None
        
        # Operation frequency
        print("\n2️⃣ How frequently will you perform these operations?")
        for op in operations:
            while True:
                freq = input(f"   {op.value} frequency (high/medium/low): ").strip().lower()
                if freq in ["high", "medium", "low"]:
                    frequency[op] = freq
                    break
                print("   ❌ Please enter 'high', 'medium', or 'low'")
        
        # Data size
        print("\n3️⃣ What's the expected size of your data?")
        print("   1. Small (< 1,000 elements)")
        print("   2. Medium (1,000 - 100,000 elements)")
        print("   3. Large (100,000 - 1,000,000 elements)")
        print("   4. Very Large (> 1,000,000 elements)")
        
        size_map = {"1": "small", "2": "medium", "3": "large", "4": "very_large"}
        size_choice = input("Enter choice (1-4): ").strip()
        data_size = size_map.get(size_choice, "medium")
        
        # Memory constraints
        print("\n4️⃣ Do you have memory constraints?")
        memory_input = input("   (yes/no): ").strip().lower()
        memory_constraints = memory_input in ["yes", "y", "true"]
        
        # Performance critical
        print("\n5️⃣ Is performance critical for your application?")
        perf_input = input("   (yes/no): ").strip().lower()
        performance_critical = perf_input in ["yes", "y", "true"]
        
        # Ordering requirement
        print("\n6️⃣ Do you need your data to be kept in sorted order?")
        order_input = input("   (yes/no): ").strip().lower()
        ordering_required = order_input in ["yes", "y", "true"]
        
        # Unique keys
        print("\n7️⃣ Do you need unique keys/no duplicates?")
        unique_input = input("   (yes/no): ").strip().lower()
        unique_keys = unique_input in ["yes", "y", "true"]
        
        return ProblemRequirements(
            operations=operations,
            frequency=frequency,
            data_size=data_size,
            memory_constraints=memory_constraints,
            performance_critical=performance_critical,
            insertion_pattern="random",  # default
            access_pattern="random",     # default
            data_type="mixed",           # default
            ordering_required=ordering_required,
            unique_keys=unique_keys,
            problem_domain="general"     # default
        )
    
    def comparison_mode(self):
        """Handle data structure comparison."""
        print("\n⚖️  COMPARISON MODE")
        print("-" * 20)
        print("Available data structures:")
        
        ds_list = list(self.recommender.data_structures.keys())
        for i, ds in enumerate(ds_list, 1):
            print(f"  {i:2d}. {self.recommender.data_structures[ds].name}")
        
        print(f"  {len(ds_list)+1:2d}. Compare all")
        
        choice = input(f"\nSelect data structure to analyze (1-{len(ds_list)+1}): ").strip()
        
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(ds_list):
                # Single data structure analysis
                ds_key = ds_list[choice_num - 1]
                self.show_data_structure_details(ds_key)
            elif choice_num == len(ds_list) + 1:
                # Compare all
                self.show_comparison_table()
            else:
                print("❌ Invalid choice.")
        except ValueError:
            print("❌ Please enter a valid number.")
    
    def show_data_structure_details(self, ds_key: str):
        """Show detailed information about a specific data structure."""
        ds = self.recommender.data_structures[ds_key]
        
        print(f"\n📊 {ds.name.upper()} DETAILS")
        print("="*50)
        print(f"Description: {ds.description}\n")
        
        print("⏱️  TIME COMPLEXITIES:")
        for operation, complexity in ds.operations.items():
            print(f"   {operation.value:12s}: {complexity.value}")
        
        print(f"\n💾 SPACE COMPLEXITY: {ds.space_complexity.value}")
        
        print(f"\n✅ ADVANTAGES:")
        for advantage in ds.advantages:
            print(f"   • {advantage}")
        
        print(f"\n❌ DISADVANTAGES:")
        for disadvantage in ds.disadvantages:
            print(f"   • {disadvantage}")
        
        print(f"\n🎯 BEST FOR:")
        for use_case in ds.best_for:
            print(f"   • {use_case}")
        
        print(f"\n🚫 AVOID WHEN:")
        for avoid in ds.avoid_when:
            print(f"   • {avoid}")
    
    def show_comparison_table(self):
        """Show a comparison table of all data structures."""
        print("\n📋 DATA STRUCTURE COMPARISON TABLE")
        print("="*80)
        
        # Header
        print(f"{'Data Structure':<20} {'Search':<10} {'Insert':<10} {'Delete':<10} {'Space':<10}")
        print("-"*80)
        
        for ds_key, ds in self.recommender.data_structures.items():
            search_complexity = ds.operations.get(OperationType.SEARCH, "N/A")
            insert_complexity = ds.operations.get(OperationType.INSERT, "N/A") 
            delete_complexity = ds.operations.get(OperationType.DELETE, "N/A")
            
            search_str = search_complexity.value if search_complexity != "N/A" else "N/A"
            insert_str = insert_complexity.value if insert_complexity != "N/A" else "N/A"
            delete_str = delete_complexity.value if delete_complexity != "N/A" else "N/A"
            space_str = ds.space_complexity.value
            
            print(f"{ds.name:<20} {search_str:<10} {insert_str:<10} {delete_str:<10} {space_str:<10}")
    
    def show_examples(self):
        """Show example problems and their solutions."""
        print("\n💡 EXAMPLE PROBLEMS")
        print("="*50)
        
        examples = [
            {
                "problem": "Building a cache for a web application that stores user sessions",
                "description": "Need fast lookups by session ID, occasional cleanup of expired sessions, memory efficiency is important",
                "solution": "Hash Table"
            },
            {
                "problem": "Implementing an undo feature in a text editor",
                "description": "Need to store operations in reverse order, frequent additions, occasional removal of recent operations",
                "solution": "Stack"
            },
            {
                "problem": "Managing print jobs in an office printer",
                "description": "Jobs should be processed in order they were submitted, occasional job cancellation",
                "solution": "Queue"
            },
            {
                "problem": "Autocomplete feature for a search engine",
                "description": "Need fast prefix matching for millions of words, memory efficiency for common prefixes",
                "solution": "Trie (Prefix Tree)"
            },
            {
                "problem": "Finding shortest path in a navigation system",
                "description": "Need to explore routes efficiently, priority-based exploration, handle millions of road segments",
                "solution": "Graph with Priority Queue"
            },
            {
                "problem": "Leaderboard for a gaming application",
                "description": "Frequent score updates, need to find top players quickly, maintain ranking order",
                "solution": "Heap (Priority Queue)"
            }
        ]
        
        for i, example in enumerate(examples, 1):
            print(f"\n{i}. {example['problem']}")
            print(f"   📝 Requirements: {example['description']}")
            print(f"   💡 Recommended: {example['solution']}")
        
        # Ask if user wants to analyze any example
        choice = input(f"\nAnalyze an example in detail? (1-{len(examples)} or 'no'): ").strip()
        
        try:
            if choice.lower() != 'no' and choice:
                example_num = int(choice)
                if 1 <= example_num <= len(examples):
                    example = examples[example_num - 1]
                    print(f"\n🔍 Analyzing: {example['problem']}")
                    recommendations = self.recommender.recommend_from_description(example['description'])
                    self.display_recommendations(recommendations)
        except ValueError:
            pass
    
    def display_recommendations(self, recommendations: List[Recommendation]):
        """Display the list of recommendations."""
        print("\n🏆 RECOMMENDATIONS")
        print("="*50)
        
        for i, rec in enumerate(recommendations, 1):
            print(f"\n{i}. {rec.data_structure} (Score: {rec.score:.1f}/100)")
            print("   " + "⭐" * min(5, int(rec.score // 20) + 1))
            
            print("   💭 Reasoning:")
            for reason in rec.reasoning:
                print(f"      • {reason}")
            
            print("   ✅ Pros:")
            for pro in rec.pros[:2]:  # Show top 2 pros
                print(f"      + {pro}")
            
            print("   ❌ Cons:")
            for con in rec.cons[:2]:  # Show top 2 cons
                print(f"      - {con}")
    
    def offer_detailed_explanation(self, recommendations: List[Recommendation], description: str = None):
        """Offer detailed explanation for any recommendation."""
        if not recommendations:
            return
        
        choice = input(f"\nWant detailed analysis of any recommendation? (1-{len(recommendations)} or 'no'): ").strip()
        
        try:
            if choice.lower() != 'no' and choice:
                rec_num = int(choice)
                if 1 <= rec_num <= len(recommendations):
                    rec = recommendations[rec_num - 1]
                    print(f"\n📊 DETAILED ANALYSIS: {rec.data_structure}")
                    print("="*60)
                    
                    print("⏱️  Time Complexities:")
                    for operation, complexity in rec.time_complexity.items():
                        print(f"   {operation.value:12s}: {complexity.value}")
                    
                    print(f"\n💾 Space Complexity: {rec.space_complexity.value}")
                    
                    print("\n💭 Complete Reasoning:")
                    for reason in rec.reasoning:
                        print(f"   • {reason}")
                    
                    print("\n✅ All Advantages:")
                    for pro in rec.pros:
                        print(f"   + {pro}")
                    
                    print("\n❌ All Disadvantages:")
                    for con in rec.cons:
                        print(f"   - {con}")
        except ValueError:
            pass
    
    def exit_application(self):
        """Exit the application."""
        print("\n👋 Thank you for using the Algorithm Recommender!")
        print("💡 Remember: The best data structure depends on your specific use case.")
        print("📚 Keep learning and happy coding!")
        self.running = False