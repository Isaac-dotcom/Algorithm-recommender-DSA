"""
Core recommendation engine for suggesting optimal data structures.
"""

from typing import List, Dict, Tuple, Set, Optional
from dataclasses import dataclass
import re
from data_structures import DATA_STRUCTURES, PROBLEM_CATEGORIES, OperationType, TimeComplexity

@dataclass
class ProblemRequirements:
    """Represents the requirements and constraints of a problem."""
    operations: List[OperationType]
    frequency: Dict[OperationType, str]  # "high", "medium", "low"
    data_size: str  # "small", "medium", "large", "very_large"
    memory_constraints: bool
    performance_critical: bool
    insertion_pattern: str  # "beginning", "end", "middle", "random"
    access_pattern: str  # "sequential", "random", "range"
    data_type: str  # "numeric", "string", "mixed", "custom"
    ordering_required: bool
    unique_keys: bool
    problem_domain: str  # e.g., "web_development", "algorithms", "systems"

@dataclass
class Recommendation:
    """Represents a data structure recommendation with reasoning."""
    data_structure: str
    score: float
    reasoning: List[str]
    pros: List[str]
    cons: List[str]
    time_complexity: Dict[OperationType, TimeComplexity]
    space_complexity: TimeComplexity

class AlgorithmRecommender:
    """Main recommendation engine for data structures."""
    
    def __init__(self):
        self.data_structures = DATA_STRUCTURES
        self.problem_categories = PROBLEM_CATEGORIES
        
    def analyze_problem_description(self, description: str) -> ProblemRequirements:
        """Analyze a natural language problem description to extract requirements."""
        description = description.lower()
        
        # Detect operations with more context
        operations = []
        
        # More specific pattern matching
        if any(word in description for word in ["search", "find", "lookup", "query", "retrieve"]):
            operations.append(OperationType.SEARCH)
        if any(word in description for word in ["insert", "add", "append", "create", "push", "enqueue"]):
            operations.append(OperationType.INSERT)
        if any(word in description for word in ["delete", "remove", "pop", "dequeue"]):
            operations.append(OperationType.DELETE)
        if any(word in description for word in ["access", "get", "index", "peek", "top"]):
            operations.append(OperationType.ACCESS)
        if any(word in description for word in ["update", "modify", "change", "edit"]):
            operations.append(OperationType.UPDATE)
        if any(word in description for word in ["iterate", "traverse", "loop", "scan"]):
            operations.append(OperationType.ITERATE)
        if any(word in description for word in ["sort", "order", "arrange"]):
            operations.append(OperationType.SORT)
        
        # Enhanced pattern matching for specific use cases
        # Check for stack-specific patterns
        if any(word in description for word in ["undo", "recursive", "backtrack", "reverse", "lifo"]):
            if OperationType.INSERT not in operations:
                operations.append(OperationType.INSERT)
            if OperationType.DELETE not in operations:
                operations.append(OperationType.DELETE)
        
        # Check for queue-specific patterns
        if any(word in description for word in ["schedule", "order", "fifo", "process", "manage"]):
            if OperationType.INSERT not in operations:
                operations.append(OperationType.INSERT)
            if OperationType.DELETE not in operations:
                operations.append(OperationType.DELETE)
        
        # Check for trie-specific patterns
        if any(word in description for word in ["autocomplete", "prefix", "suggestion", "word", "string"]):
            data_type = "string"
            if OperationType.SEARCH not in operations:
                operations.append(OperationType.SEARCH)
        
        # Check for heap/priority queue patterns
        if any(word in description for word in ["priority", "top", "maximum", "minimum", "ranking", "leaderboard"]):
            ordering_required = True
            if OperationType.INSERT not in operations:
                operations.append(OperationType.INSERT)
            if OperationType.ACCESS not in operations:
                operations.append(OperationType.ACCESS)
        
        # Detect operation frequency with better context
        frequency = {}
        for op in operations:
            op_context = f"{op.value} in description"
            if any(word in description for word in ["frequent", "often", "many times", "repeatedly", "constantly"]):
                frequency[op] = "high"
            elif any(word in description for word in ["occasional", "sometimes", "few times"]):
                frequency[op] = "medium"
            else:
                frequency[op] = "low"
        
        # Detect data size
        data_size = "medium"  # default
        if any(word in description for word in ["large", "big", "huge", "massive", "millions"]):
            data_size = "large"
        elif any(word in description for word in ["small", "few", "tiny", "limited"]):
            data_size = "small"
        elif any(word in description for word in ["very large", "enormous", "billions"]):
            data_size = "very_large"
        
        # Detect memory constraints
        memory_constraints = any(word in description for word in 
                               ["memory", "space", "limited memory", "memory efficient"])
        
        # Detect performance requirements
        performance_critical = any(word in description for word in 
                                 ["fast", "quick", "performance", "efficient", "speed", "real-time"])
        
        # Detect insertion pattern
        insertion_pattern = "random"  # default
        if any(word in description for word in ["beginning", "start", "front", "head"]):
            insertion_pattern = "beginning"
        elif any(word in description for word in ["end", "tail", "back", "append"]):
            insertion_pattern = "end"
        elif any(word in description for word in ["middle", "arbitrary", "random"]):
            insertion_pattern = "middle"
        
        # Detect access pattern
        access_pattern = "random"  # default
        if any(word in description for word in ["sequential", "in order", "one by one"]):
            access_pattern = "sequential"
        elif any(word in description for word in ["range", "between", "from to"]):
            access_pattern = "range"
        
        # Detect data type
        data_type = "mixed"  # default
        if any(word in description for word in ["number", "integer", "numeric", "math"]):
            data_type = "numeric"
        elif any(word in description for word in ["string", "text", "word", "character"]):
            data_type = "string"
        
        # Detect ordering requirement
        ordering_required = any(word in description for word in 
                              ["sorted", "ordered", "ranking", "priority", "sequence"])
        
        # Detect unique keys
        unique_keys = any(word in description for word in 
                         ["unique", "distinct", "no duplicates", "key-value"])
        
        # Detect problem domain
        problem_domain = "general"
        if any(word in description for word in ["web", "http", "server", "api"]):
            problem_domain = "web_development"
        elif any(word in description for word in ["algorithm", "sorting", "searching"]):
            problem_domain = "algorithms"
        elif any(word in description for word in ["system", "os", "kernel", "driver"]):
            problem_domain = "systems"
        elif any(word in description for word in ["database", "sql", "query"]):
            problem_domain = "database"
        elif any(word in description for word in ["graph", "network", "node", "edge", "path", "route", "navigation"]):
            problem_domain = "graph"
        
        # Add specific use case detection
        use_case_keywords = {
            "undo": ["undo", "reverse", "backtrack", "redo"],
            "scheduling": ["schedule", "queue", "order", "fifo", "process"],
            "autocomplete": ["autocomplete", "prefix", "suggestion", "complete"],
            "priority": ["priority", "important", "urgent", "ranking", "leaderboard"],
            "navigation": ["path", "route", "navigation", "shortest", "graph"],
            "cache": ["cache", "lookup", "session", "fast access"]
        }
        
        detected_use_cases = []
        for use_case, keywords in use_case_keywords.items():
            if any(keyword in description for keyword in keywords):
                detected_use_cases.append(use_case)
        
        return ProblemRequirements(
            operations=operations,
            frequency=frequency,
            data_size=data_size,
            memory_constraints=memory_constraints,
            performance_critical=performance_critical,
            insertion_pattern=insertion_pattern,
            access_pattern=access_pattern,
            data_type=data_type,
            ordering_required=ordering_required,
            unique_keys=unique_keys,
            problem_domain=problem_domain
        )
    
    def score_data_structure(self, ds_name: str, requirements: ProblemRequirements) -> float:
        """Calculate a score for how well a data structure fits the requirements."""
        ds = self.data_structures[ds_name]
        score = 0.0
        max_score = 0.0
        
        # Score based on required operations
        for operation in requirements.operations:
            weight = 3.0 if requirements.frequency.get(operation, "low") == "high" else \
                    2.0 if requirements.frequency.get(operation, "low") == "medium" else 1.0
            max_score += weight
            
            if operation in ds.operations:
                complexity = ds.operations[operation]
                if complexity == TimeComplexity.CONSTANT:
                    score += weight * 1.0
                elif complexity == TimeComplexity.LOGARITHMIC:
                    score += weight * 0.8
                elif complexity == TimeComplexity.LINEAR:
                    score += weight * 0.6
                elif complexity == TimeComplexity.LINEARITHMIC:
                    score += weight * 0.4
                else:
                    score += weight * 0.2
            else:
                # Penalty for missing critical operations
                score += weight * 0.1
        
        # Apply use-case specific bonuses and penalties
        use_case_bonus, use_case_penalty = self._get_use_case_modifiers(ds_name, requirements)
        score += use_case_bonus
        score -= use_case_penalty
        max_score += 3.0  # For use case bonuses
        
        # Bonus points for specific requirements
        if requirements.memory_constraints:
            max_score += 2.0
            if ds.space_complexity in [TimeComplexity.CONSTANT, TimeComplexity.LINEAR]:
                score += 2.0
            elif ds.space_complexity == TimeComplexity.LOGARITHMIC:
                score += 1.5
        
        if requirements.performance_critical:
            max_score += 2.0
            avg_complexity = self._average_operation_complexity(ds, requirements.operations)
            if avg_complexity <= 1.5:  # Constant to log
                score += 2.0
            elif avg_complexity <= 2.5:  # Linear
                score += 1.0
        
        if requirements.ordering_required:
            max_score += 1.5
            if ds_name in ["binary_search_tree", "heap", "priority_queue"]:
                score += 1.5
            elif ds_name == "array":
                score += 0.5  # Arrays can be kept sorted
        
        if requirements.unique_keys:
            max_score += 1.0
            if ds_name in ["hash_table", "binary_search_tree"]:
                score += 1.0
        
        # Data size considerations
        if requirements.data_size == "large" or requirements.data_size == "very_large":
            max_score += 1.0
            if ds_name in ["hash_table", "binary_search_tree"]:
                score += 1.0
            elif ds_name == "array":
                score += 0.8
        
        # Pattern-specific bonuses
        if requirements.insertion_pattern == "beginning" and ds_name in ["linked_list", "stack"]:
            score += 0.5
            max_score += 0.5
        
        if requirements.access_pattern == "sequential" and ds_name in ["array", "linked_list"]:
            score += 0.5
            max_score += 0.5
        
        if requirements.access_pattern == "random" and ds_name in ["array", "hash_table"]:
            score += 0.5
            max_score += 0.5
        
        # Domain-specific bonuses
        domain_bonus = self._get_domain_bonus(ds_name, requirements.problem_domain)
        score += domain_bonus
        max_score += 1.0 if domain_bonus > 0 else 0
        
        return max(0, (score / max_score) * 100) if max_score > 0 else 0
    
    def _average_operation_complexity(self, ds, operations: List[OperationType]) -> float:
        """Calculate average time complexity for required operations."""
        complexity_values = {
            TimeComplexity.CONSTANT: 1,
            TimeComplexity.LOGARITHMIC: 2,
            TimeComplexity.LINEAR: 3,
            TimeComplexity.LINEARITHMIC: 4,
            TimeComplexity.QUADRATIC: 5,
            TimeComplexity.EXPONENTIAL: 6
        }
        
        total = 0
        count = 0
        for op in operations:
            if op in ds.operations:
                total += complexity_values[ds.operations[op]]
                count += 1
        
        return total / count if count > 0 else 0
    
    def _get_use_case_modifiers(self, ds_name: str, requirements: ProblemRequirements) -> Tuple[float, float]:
        """Get use-case specific bonuses and penalties."""
        bonus = 0.0
        penalty = 0.0
        
        # Use the stored description for better pattern matching
        description = getattr(self, '_current_description', '')
        
        # Stack-specific use cases
        if ds_name == "stack":
            if any(word in description for word in ["undo", "recursive", "reverse", "backtrack", "lifo"]):
                bonus += 3.0
            elif OperationType.ACCESS in requirements.operations:
                penalty += 1.0
        
        # Queue-specific use cases  
        if ds_name == "queue":
            if any(word in description for word in ["schedule", "order", "fifo", "process", "manage", "job"]):
                bonus += 3.0
            elif OperationType.ACCESS in requirements.operations:
                penalty += 1.0
        
        # Trie-specific use cases
        if ds_name == "trie":
            if any(word in description for word in ["prefix", "autocomplete", "suggestion", "word", "string"]):
                bonus += 3.0
            elif requirements.data_type != "string" and requirements.data_type != "mixed":
                penalty += 2.0
        
        # Heap-specific use cases
        if ds_name == "heap":
            if any(word in description for word in ["priority", "maximum", "minimum", "top", "extreme", "leaderboard", "ranking"]):
                bonus += 3.0
            elif not requirements.ordering_required:
                penalty += 0.5
        
        # Priority queue bonuses
        if ds_name == "priority_queue":
            if any(word in description for word in ["priority", "schedule", "important", "urgent"]):
                bonus += 3.0
        
        # Graph-specific use cases
        if ds_name == "graph":
            if any(word in description for word in ["path", "network", "relationship", "connection", "navigation", "route"]):
                bonus += 3.0
            elif len(requirements.operations) <= 2 and not any(word in description for word in ["graph", "network", "path"]):
                penalty += 1.0
        
        # Binary search tree bonuses
        if ds_name == "binary_search_tree":
            if any(word in description for word in ["sorted", "ordered", "range", "between"]):
                bonus += 2.0
        
        # Array bonuses for mathematical operations
        if ds_name == "array":
            if any(word in description for word in ["mathematical", "numeric", "index", "position", "computation"]):
                bonus += 2.0
        
        return bonus, penalty
    
    def _get_domain_bonus(self, ds_name: str, domain: str) -> float:
        """Get bonus score based on problem domain."""
        domain_preferences = {
            "web_development": {"hash_table": 1.0, "queue": 0.5},
            "algorithms": {"array": 1.0, "binary_search_tree": 0.8, "heap": 0.8},
            "systems": {"array": 1.0, "queue": 0.8, "hash_table": 0.6},
            "database": {"hash_table": 1.0, "binary_search_tree": 0.8},
            "graph": {"graph": 1.0, "queue": 0.5, "stack": 0.5}
        }
        
        return domain_preferences.get(domain, {}).get(ds_name, 0)
    
    def get_recommendations(self, requirements: ProblemRequirements, top_n: int = 3) -> List[Recommendation]:
        """Get top N recommendations based on requirements."""
        recommendations = []
        
        for ds_name, ds in self.data_structures.items():
            score = self.score_data_structure(ds_name, requirements)
            
            reasoning = self._generate_reasoning(ds_name, requirements, score)
            pros, cons = self._generate_pros_cons(ds, requirements)
            
            recommendation = Recommendation(
                data_structure=ds.name,
                score=score,
                reasoning=reasoning,
                pros=pros,
                cons=cons,
                time_complexity=ds.operations,
                space_complexity=ds.space_complexity
            )
            
            recommendations.append(recommendation)
        
        # Sort by score and return top N
        recommendations.sort(key=lambda x: x.score, reverse=True)
        return recommendations[:top_n]
    
    def _generate_reasoning(self, ds_name: str, requirements: ProblemRequirements, score: float) -> List[str]:
        """Generate reasoning for why this data structure was recommended."""
        ds = self.data_structures[ds_name]
        reasoning = []
        
        if score >= 80:
            reasoning.append("Excellent match for your requirements")
        elif score >= 60:
            reasoning.append("Good fit with some trade-offs")
        else:
            reasoning.append("Suboptimal but workable solution")
        
        # Operation-specific reasoning
        for operation in requirements.operations:
            if operation in ds.operations:
                complexity = ds.operations[operation]
                freq = requirements.frequency.get(operation, "low")
                if complexity == TimeComplexity.CONSTANT and freq == "high":
                    reasoning.append(f"Excellent {operation.value} performance (O(1)) for high-frequency use")
                elif complexity == TimeComplexity.LOGARITHMIC:
                    reasoning.append(f"Good {operation.value} performance (O(log n))")
        
        # Specific advantages
        if requirements.memory_constraints and ds.space_complexity == TimeComplexity.LINEAR:
            reasoning.append("Memory-efficient with linear space complexity")
        
        if requirements.ordering_required and ds_name in ["binary_search_tree", "heap"]:
            reasoning.append("Maintains ordering automatically")
        
        return reasoning
    
    def _generate_pros_cons(self, ds, requirements: ProblemRequirements) -> Tuple[List[str], List[str]]:
        """Generate contextual pros and cons based on requirements."""
        pros = []
        cons = []
        
        # Filter advantages/disadvantages based on requirements
        for advantage in ds.advantages:
            if any(keyword in advantage.lower() for keyword in 
                  ["fast", "efficient", "memory"] if requirements.performance_critical or requirements.memory_constraints):
                pros.append(advantage)
            elif "access" in advantage.lower() and OperationType.ACCESS in requirements.operations:
                pros.append(advantage)
            elif len(pros) < 3:  # Include up to 3 general advantages
                pros.append(advantage)
        
        for disadvantage in ds.disadvantages:
            if any(keyword in disadvantage.lower() for keyword in 
                  ["memory", "space"] if requirements.memory_constraints):
                cons.append(disadvantage)
            elif "access" in disadvantage.lower() and OperationType.ACCESS in requirements.operations:
                cons.append(disadvantage)
            elif len(cons) < 3:  # Include up to 3 general disadvantages
                cons.append(disadvantage)
        
        return pros[:3], cons[:3]
    
    def recommend_from_description(self, description: str, top_n: int = 3) -> List[Recommendation]:
        """Main method to get recommendations from a natural language description."""
        requirements = self.analyze_problem_description(description)
        
        # Store original description for better pattern matching
        self._current_description = description.lower()
        
        recommendations = self.get_recommendations(requirements, top_n)
        
        # Clean up
        self._current_description = None
        
        return recommendations
    
    def explain_choice(self, data_structure_name: str, requirements: ProblemRequirements) -> str:
        """Provide detailed explanation for why a specific data structure is good/bad."""
        if data_structure_name.lower().replace(" ", "_") not in self.data_structures:
            return f"Data structure '{data_structure_name}' not found in knowledge base."
        
        ds_key = data_structure_name.lower().replace(" ", "_")
        ds = self.data_structures[ds_key]
        score = self.score_data_structure(ds_key, requirements)
        
        explanation = f"\n{ds.name} Analysis:\n"
        explanation += f"Overall Fitness Score: {score:.1f}/100\n\n"
        
        explanation += "Time Complexities for your required operations:\n"
        for operation in requirements.operations:
            if operation in ds.operations:
                complexity = ds.operations[operation]
                frequency = requirements.frequency.get(operation, "low")
                explanation += f"  • {operation.value}: {complexity.value} (frequency: {frequency})\n"
        
        explanation += f"\nSpace Complexity: {ds.space_complexity.value}\n"
        
        pros, cons = self._generate_pros_cons(ds, requirements)
        explanation += f"\nPros for your use case:\n"
        for pro in pros:
            explanation += f"  + {pro}\n"
        
        explanation += f"\nCons for your use case:\n"
        for con in cons:
            explanation += f"  - {con}\n"
        
        return explanation