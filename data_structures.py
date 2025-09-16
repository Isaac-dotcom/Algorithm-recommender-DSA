"""
Data Structures knowledge base with characteristics and use cases.
"""

from dataclasses import dataclass
from typing import List, Dict, Set
from enum import Enum

class OperationType(Enum):
    """Types of operations that can be performed on data structures."""
    INSERT = "insert"
    DELETE = "delete"
    SEARCH = "search"
    ACCESS = "access"
    UPDATE = "update"
    ITERATE = "iterate"
    SORT = "sort"
    MERGE = "merge"
    SPLIT = "split"

class TimeComplexity(Enum):
    """Time complexity classifications."""
    CONSTANT = "O(1)"
    LOGARITHMIC = "O(log n)"
    LINEAR = "O(n)"
    LINEARITHMIC = "O(n log n)"
    QUADRATIC = "O(n²)"
    EXPONENTIAL = "O(2ⁿ)"

@dataclass
class DataStructure:
    """Represents a data structure with its characteristics."""
    name: str
    description: str
    operations: Dict[OperationType, TimeComplexity]
    space_complexity: TimeComplexity
    advantages: List[str]
    disadvantages: List[str]
    use_cases: List[str]
    best_for: List[str]
    avoid_when: List[str]

# Data structures knowledge base
DATA_STRUCTURES = {
    "array": DataStructure(
        name="Array",
        description="A collection of elements stored in contiguous memory locations",
        operations={
            OperationType.ACCESS: TimeComplexity.CONSTANT,
            OperationType.SEARCH: TimeComplexity.LINEAR,
            OperationType.INSERT: TimeComplexity.LINEAR,
            OperationType.DELETE: TimeComplexity.LINEAR,
            OperationType.UPDATE: TimeComplexity.CONSTANT,
            OperationType.ITERATE: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Fast random access by index",
            "Memory efficient",
            "Cache-friendly due to locality",
            "Simple implementation"
        ],
        disadvantages=[
            "Fixed size (static arrays)",
            "Expensive insertion/deletion in middle",
            "May waste memory if not fully utilized"
        ],
        use_cases=[
            "Storing homogeneous data",
            "Mathematical computations",
            "Implementing other data structures",
            "Image processing (pixel data)"
        ],
        best_for=[
            "Frequent random access",
            "Mathematical operations",
            "When memory is limited",
            "Sequential data processing"
        ],
        avoid_when=[
            "Frequent insertions/deletions in middle",
            "Unknown or highly variable data size",
            "Need for automatic resizing"
        ]
    ),
    
    "linked_list": DataStructure(
        name="Linked List",
        description="A linear data structure where elements are stored in nodes with pointers",
        operations={
            OperationType.ACCESS: TimeComplexity.LINEAR,
            OperationType.SEARCH: TimeComplexity.LINEAR,
            OperationType.INSERT: TimeComplexity.CONSTANT,
            OperationType.DELETE: TimeComplexity.CONSTANT,
            OperationType.UPDATE: TimeComplexity.LINEAR,
            OperationType.ITERATE: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Dynamic size",
            "Efficient insertion/deletion at beginning",
            "Memory allocated as needed",
            "No memory waste"
        ],
        disadvantages=[
            "No random access",
            "Extra memory for pointers",
            "Not cache-friendly",
            "Sequential access only"
        ],
        use_cases=[
            "Undo functionality",
            "Music playlist",
            "Browser history",
            "Implementation of stacks and queues"
        ],
        best_for=[
            "Frequent insertions/deletions",
            "Unknown data size",
            "Memory-conscious applications",
            "Sequential processing"
        ],
        avoid_when=[
            "Need random access",
            "Memory is very limited",
            "Cache performance is critical",
            "Frequent searches by value"
        ]
    ),
    
    "stack": DataStructure(
        name="Stack",
        description="LIFO (Last In, First Out) data structure",
        operations={
            OperationType.INSERT: TimeComplexity.CONSTANT,  # push
            OperationType.DELETE: TimeComplexity.CONSTANT,  # pop
            OperationType.ACCESS: TimeComplexity.CONSTANT,  # top/peek
            OperationType.SEARCH: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Simple implementation",
            "Fast push/pop operations",
            "Automatic memory management",
            "Perfect for recursive problems"
        ],
        disadvantages=[
            "Limited access (only top element)",
            "No random access",
            "Can cause stack overflow"
        ],
        use_cases=[
            "Function call management",
            "Expression evaluation",
            "Undo operations",
            "Backtracking algorithms",
            "Browser back button"
        ],
        best_for=[
            "Recursive algorithms",
            "Expression parsing",
            "Temporary data storage",
            "Reversing data"
        ],
        avoid_when=[
            "Need access to middle elements",
            "Random access required",
            "Large datasets (stack overflow risk)"
        ]
    ),
    
    "queue": DataStructure(
        name="Queue",
        description="FIFO (First In, First Out) data structure",
        operations={
            OperationType.INSERT: TimeComplexity.CONSTANT,  # enqueue
            OperationType.DELETE: TimeComplexity.CONSTANT,  # dequeue
            OperationType.ACCESS: TimeComplexity.CONSTANT,  # front
            OperationType.SEARCH: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Fair scheduling (FIFO)",
            "Simple implementation",
            "Fast enqueue/dequeue operations",
            "Natural for sequential processing"
        ],
        disadvantages=[
            "Limited access (only front/rear)",
            "No random access",
            "May waste memory in array implementation"
        ],
        use_cases=[
            "Task scheduling",
            "Breadth-first search",
            "Print queue",
            "Handling requests in servers",
            "Level-order tree traversal"
        ],
        best_for=[
            "Scheduling systems",
            "Buffering",
            "Sequential processing",
            "Resource sharing"
        ],
        avoid_when=[
            "Need priority handling",
            "Random access required",
            "Need to access middle elements"
        ]
    ),
    
    "priority_queue": DataStructure(
        name="Priority Queue",
        description="Queue where elements are served based on priority, not order",
        operations={
            OperationType.INSERT: TimeComplexity.LOGARITHMIC,
            OperationType.DELETE: TimeComplexity.LOGARITHMIC,  # remove max/min
            OperationType.ACCESS: TimeComplexity.CONSTANT,     # peek max/min
            OperationType.SEARCH: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Automatic ordering by priority",
            "Efficient for finding extremes",
            "Dynamic priority handling",
            "Good for scheduling algorithms"
        ],
        disadvantages=[
            "More complex than regular queue",
            "Higher time complexity for insertion",
            "Extra memory for maintaining order"
        ],
        use_cases=[
            "Dijkstra's algorithm",
            "Huffman coding",
            "Operating system scheduling",
            "Event simulation",
            "A* pathfinding"
        ],
        best_for=[
            "Scheduling with priorities",
            "Finding extremes efficiently",
            "Graph algorithms",
            "Event-driven simulation"
        ],
        avoid_when=[
            "All elements have same priority",
            "Simple FIFO processing needed",
            "Memory is very limited"
        ]
    ),
    
    "hash_table": DataStructure(
        name="Hash Table",
        description="Data structure that maps keys to values using a hash function",
        operations={
            OperationType.ACCESS: TimeComplexity.CONSTANT,   # average case
            OperationType.SEARCH: TimeComplexity.CONSTANT,   # average case
            OperationType.INSERT: TimeComplexity.CONSTANT,   # average case
            OperationType.DELETE: TimeComplexity.CONSTANT,   # average case
            OperationType.UPDATE: TimeComplexity.CONSTANT    # average case
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Very fast average-case operations",
            "Flexible key types",
            "Good for caching",
            "Constant-time lookups"
        ],
        disadvantages=[
            "Hash collisions can degrade performance",
            "No ordering of elements",
            "Worst-case O(n) operations",
            "Memory overhead for hash function"
        ],
        use_cases=[
            "Database indexing",
            "Caching systems",
            "Symbol tables in compilers",
            "Counting frequencies",
            "Set operations"
        ],
        best_for=[
            "Fast lookups",
            "Caching",
            "Counting/frequency analysis",
            "Unique key-value relationships"
        ],
        avoid_when=[
            "Need sorted order",
            "Memory is very limited",
            "Keys are sequential integers",
            "Worst-case performance matters"
        ]
    ),
    
    "binary_tree": DataStructure(
        name="Binary Tree",
        description="Hierarchical structure where each node has at most two children",
        operations={
            OperationType.SEARCH: TimeComplexity.LINEAR,      # unbalanced worst case
            OperationType.INSERT: TimeComplexity.LINEAR,      # unbalanced worst case
            OperationType.DELETE: TimeComplexity.LINEAR,      # unbalanced worst case
            OperationType.ITERATE: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Hierarchical organization",
            "Natural for recursive algorithms",
            "Can represent mathematical expressions",
            "Flexible structure"
        ],
        disadvantages=[
            "Can become unbalanced",
            "No guaranteed performance",
            "Complex implementation",
            "May degrade to linked list"
        ],
        use_cases=[
            "Expression trees",
            "Decision trees",
            "Hierarchical data",
            "File system representation"
        ],
        best_for=[
            "Hierarchical relationships",
            "Expression evaluation",
            "Decision making processes",
            "Recursive problem solving"
        ],
        avoid_when=[
            "Need guaranteed performance",
            "Sequential data access",
            "Simple linear relationships"
        ]
    ),
    
    "binary_search_tree": DataStructure(
        name="Binary Search Tree",
        description="Binary tree with ordering property: left < parent < right",
        operations={
            OperationType.SEARCH: TimeComplexity.LOGARITHMIC,  # average case
            OperationType.INSERT: TimeComplexity.LOGARITHMIC,  # average case
            OperationType.DELETE: TimeComplexity.LOGARITHMIC,  # average case
            OperationType.ITERATE: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Sorted order maintained",
            "Good average-case performance",
            "In-order traversal gives sorted sequence",
            "Dynamic size"
        ],
        disadvantages=[
            "Can become unbalanced",
            "Worst-case O(n) performance",
            "More complex than arrays",
            "Extra memory for pointers"
        ],
        use_cases=[
            "Maintaining sorted data",
            "Range queries",
            "Database indexing",
            "Symbol tables"
        ],
        best_for=[
            "Sorted data maintenance",
            "Range queries",
            "Dynamic sorted collections",
            "Search-heavy applications"
        ],
        avoid_when=[
            "Data is frequently unsorted",
            "Guaranteed performance needed",
            "Simple array access sufficient"
        ]
    ),
    
    "heap": DataStructure(
        name="Heap",
        description="Complete binary tree with heap property (min-heap or max-heap)",
        operations={
            OperationType.INSERT: TimeComplexity.LOGARITHMIC,
            OperationType.DELETE: TimeComplexity.LOGARITHMIC,  # remove root
            OperationType.ACCESS: TimeComplexity.CONSTANT,     # peek root
            OperationType.SEARCH: TimeComplexity.LINEAR
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Efficient priority operations",
            "Can be implemented with arrays",
            "Guaranteed logarithmic operations",
            "Space efficient"
        ],
        disadvantages=[
            "No efficient search for arbitrary elements",
            "Not suitable for sorted iteration",
            "Complex maintenance of heap property"
        ],
        use_cases=[
            "Priority queues",
            "Heap sort algorithm",
            "Finding k largest/smallest elements",
            "Graph algorithms (Dijkstra, Prim)"
        ],
        best_for=[
            "Priority-based operations",
            "Finding extremes",
            "Heap sort",
            "Graph algorithms"
        ],
        avoid_when=[
            "Need sorted iteration",
            "Frequent arbitrary searches",
            "Simple FIFO/LIFO needed"
        ]
    ),
    
    "graph": DataStructure(
        name="Graph",
        description="Collection of vertices connected by edges",
        operations={
            OperationType.SEARCH: TimeComplexity.LINEAR,      # DFS/BFS
            OperationType.INSERT: TimeComplexity.CONSTANT,    # add vertex/edge
            OperationType.DELETE: TimeComplexity.LINEAR,      # remove vertex
        },
        space_complexity=TimeComplexity.QUADRATIC,           # adjacency matrix worst case
        advantages=[
            "Models complex relationships",
            "Flexible connections",
            "Rich algorithms available",
            "Real-world problem modeling"
        ],
        disadvantages=[
            "Complex implementation",
            "High space complexity possible",
            "Algorithms can be complex",
            "Not cache-friendly"
        ],
        use_cases=[
            "Social networks",
            "Maps and navigation",
            "Network topology",
            "Dependency resolution",
            "Web page links"
        ],
        best_for=[
            "Relationship modeling",
            "Network analysis",
            "Pathfinding",
            "Dependency tracking"
        ],
        avoid_when=[
            "Simple linear relationships",
            "No relationships between data",
            "Memory is very limited"
        ]
    ),
    
    "trie": DataStructure(
        name="Trie (Prefix Tree)",
        description="Tree structure for storing strings with common prefixes",
        operations={
            OperationType.SEARCH: TimeComplexity.LINEAR,      # O(m) where m is string length
            OperationType.INSERT: TimeComplexity.LINEAR,      # O(m) where m is string length
            OperationType.DELETE: TimeComplexity.LINEAR,      # O(m) where m is string length
        },
        space_complexity=TimeComplexity.LINEAR,
        advantages=[
            "Efficient prefix matching",
            "Space-efficient for common prefixes",
            "Fast autocomplete",
            "Natural for string operations"
        ],
        disadvantages=[
            "High memory overhead for sparse data",
            "Complex implementation",
            "Only works with strings/sequences"
        ],
        use_cases=[
            "Autocomplete systems",
            "Spell checkers",
            "IP routing tables",
            "Dictionary lookups",
            "DNA sequence analysis"
        ],
        best_for=[
            "String prefix operations",
            "Autocomplete features",
            "Dictionary implementations",
            "Pattern matching"
        ],
        avoid_when=[
            "Non-string data",
            "No prefix relationships",
            "Memory is very limited",
            "Simple exact matching only"
        ]
    )
}

# Problem categories and their typical data structure preferences
PROBLEM_CATEGORIES = {
    "searching": ["hash_table", "binary_search_tree", "array"],
    "sorting": ["heap", "array", "binary_search_tree"],
    "caching": ["hash_table", "linked_list"],
    "scheduling": ["priority_queue", "queue", "heap"],
    "graph_algorithms": ["graph", "priority_queue", "queue"],
    "string_processing": ["trie", "array", "hash_table"],
    "mathematical": ["array", "stack", "queue"],
    "hierarchical": ["binary_tree", "trie", "heap"],
    "sequential": ["array", "linked_list", "queue", "stack"],
    "key_value": ["hash_table", "binary_search_tree"],
    "range_queries": ["binary_search_tree", "heap", "array"],
    "prefix_matching": ["trie", "hash_table"],
    "priority_based": ["priority_queue", "heap"],
    "undo_redo": ["stack", "linked_list"],
    "breadth_first": ["queue", "graph"],
    "depth_first": ["stack", "graph"],
    "frequency_counting": ["hash_table", "array"],
    "set_operations": ["hash_table", "binary_search_tree"]
}