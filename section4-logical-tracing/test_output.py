"""Test script to demonstrate all bug fixes"""
import sys
sys.path.insert(0, 'section4-logical-tracing')
from logic_tracing import *

print("=" * 60)
print("TESTING ALL FIXED FUNCTIONS")
print("=" * 60)

# Test 1: Discount Calculator
print("\n1. DISCOUNT CALCULATOR")
print(f"   $100 order: {calculate_discount(100)} (expected: 0.10)")
print(f"   $50 order: {calculate_discount(50)} (expected: 0.05)")
print(f"   $49 order: {calculate_discount(49)} (expected: 0.0)")

# Test 2: Authentication
print("\n2. USER AUTHENTICATION")
print(f"   Both filled: {authenticate_user('user', 'pass')} (expected: True)")
print(f"   Empty password: {authenticate_user('user', '')} (expected: False)")
print(f"   Both empty: {authenticate_user('', '')} (expected: False)")

# Test 3: Majority Element
print("\n3. MAJORITY ELEMENT")
print(f"   [3,3,4]: {find_majority_element([3,3,4])} (expected: 3)")
print(f"   [1,2,3]: {find_majority_element([1,2,3])} (expected: None)")
print(f"   []: {find_majority_element([])} (expected: None)")

# Test 4: Compound Interest
print("\n4. COMPOUND INTEREST")
result = calculate_compound_interest(1000, 0.05, 4, 10)
print(f"   $1000 at 5%, 4x/year, 10 years: ${result} (expected: ~$1643.62)")

# Test 5: Merge Sorted Arrays
print("\n5. MERGE SORTED ARRAYS")
print(f"   [1,3,5] + [2,4,6]: {merge_sorted_arrays([1,3,5], [2,4,6])}")
print(f"   Expected: [1, 2, 3, 4, 5, 6]")

# Test 6: Password Validator
print("\n6. PASSWORD VALIDATOR")
print(f"   'Pass1234': {validate_password('Pass1234')} (expected: True)")
print(f"   'short1': {validate_password('short1')} (expected: False)")
print(f"   'NoDigits': {validate_password('NoDigits')} (expected: False)")

# Test 7: Binary Search
print("\n7. BINARY SEARCH")
arr = [1, 3, 5, 7, 9, 11]
print(f"   Find 5 in {arr}: {binary_search(arr, 5)} (expected: 2)")
print(f"   Find 1 in {arr}: {binary_search(arr, 1)} (expected: 0)")
print(f"   Find 99: {binary_search(arr, 99)} (expected: -1)")

# Test 8: Cycle Detection
print("\n8. LINKED LIST CYCLE DETECTION")
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)
node1.next = node2
node2.next = node3
print(f"   No cycle: {detect_cycle(node1)} (expected: False)")
node3.next = node1  # Create cycle
print(f"   With cycle: {detect_cycle(node1)} (expected: True)")

# Test 9: Tax Bracket
print("\n9. TAX BRACKET CALCULATOR")
print(f"   $50,000 income: ${calculate_tax_bracket(50000)} (expected: $9000.0)")
print(f"   $100,000 income: ${calculate_tax_bracket(100000)} (expected: $24500.0)")
print(f"   $0 income: ${calculate_tax_bracket(0)} (expected: $0.0)")

# Test 10: Graph Shortest Path
print("\n10. GRAPH SHORTEST PATH (BFS)")
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print(f"   A to F: {graph_shortest_path(graph, 'A', 'F')} (expected: ['A', 'C', 'F'])")
print(f"   A to A: {graph_shortest_path(graph, 'A', 'A')} (expected: ['A'])")

# Bonus: Fibonacci
print("\n11. FIBONACCI (BONUS)")
print(f"   F(0): {calculate_fibonacci(0)} (expected: 0)")
print(f"   F(1): {calculate_fibonacci(1)} (expected: 1)")
print(f"   F(10): {calculate_fibonacci(10)} (expected: 55)")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED!")
print("=" * 60)
