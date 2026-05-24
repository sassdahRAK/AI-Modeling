"""
Complete String Operations - Processing ALL Records from CSV
Chapter 02: Languages and Operations on Languages
"""

import csv
import re
from collections import Counter, defaultdict
import os
# ============================================================================
# LOAD DATA FROM CSV
# ============================================================================

def load_csv_data(filename):
    """Load product data from CSV file."""
    
    print(f"\n Loading data from '{filename}'...")
    
    products = []
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            
            for row in csv_reader:
                products.append(row)
        
        print(f"Successfully loaded {len(products)} products")
        return products
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return []
    except Exception as e:
        print(f" Error loading file: {e}")
        return []


def display_all_records(products):
    """Display ALL records from the dataset."""
    
    print("\n" + "="*80)
    print("ALL RECORDS IN DATASET")
    print("="*80)
    
    print(f"\n{'#':<4} {'Code':<20} {'Category':<15} {'Name':<35} {'Price':<10} {'Stock':<8}")
    print("-" * 95)
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        category = product['category']
        name = product['name'][:33]
        price = f"${product['price']}"
        stock = product['stock']
        
        print(f"{i:<4} {code:<20} {category:<15} {name:<35} {price:<10} {stock:<8}")
    
    print(f"\nTotal: {len(products)} records")


# ============================================================================
# OPERATION 1: CONCATENATION - ALL RECORDS
# ============================================================================

def operation_concatenation_all(products):
    """Concatenate fields for ALL products."""
    
    print("\n" + "="*80)
    print("OPERATION 1: STRING CONCATENATION - ALL RECORDS")
    print("="*80)
    
    print("\n Building full descriptions for all products\n")
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        name = product['name']
        price = product['price']
        stock = product['stock']
        
        # Concatenate fields
        full_desc = f"{code} | {name} | ${price} | Stock: {stock}"
        
        print(f"{i:2d}. {full_desc}")
    
    print(f"\n✓ Generated {len(products)} concatenated descriptions")


# ============================================================================
# OPERATION 2: PARSING - ALL RECORDS
# ============================================================================

def operation_parsing_all(products):
    """Parse ALL product codes into components."""
    
    print("\n" + "="*80)
    print("OPERATION 2: SUBSTRING EXTRACTION - ALL RECORDS")
    print("="*80)
    
    print("\n Parsing all product codes\n")
    
    print(f"{'#':<4} {'Code':<20} {'Parts':<40} {'Category':<10} {'Numbers':<15}")
    print("-" * 95)
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        
        # Split by delimiter
        parts = code.split('-')
        parts_str = str(parts)[:38]
        
        # Extract category (first 3 chars)
        category = code[0:3] if len(code) >= 3 else code
        
        # Extract numeric parts
        numbers = ''.join(c for c in code if c.isdigit())
        
        print(f"{i:<4} {code:<20} {parts_str:<40} {category:<10} {numbers:<15}")
    
    print(f"\n Parsed {len(products)} product codes")


# ============================================================================
# OPERATION 3: VALIDATION - ALL RECORDS
# ============================================================================

def operation_validation_all(products):
    """Validate ALL product codes."""
    
    print("\n" + "="*80)
    print("OPERATION 3: PATTERN VALIDATION - ALL RECORDS")
    print("="*80)
    
    patterns = {
        'ELC': r'^ELC-[A-Z]{2}-\d{4}$',
        'CLO': r'^CLO-[SM][ML]-[A-Z]{3}-\d{3}$',
        'BOK': r'^BOK-[FNS]-\d{10}$',
        'FOD': r'^FOD-[DFVC]-\d{2}[A-Z]{2}\d{2}$'
    }
    
    print("\n Validating all codes against formal language patterns\n")
    
    print(f"{'#':<4} {'Code':<20} {'Status':<10} {'Category':<15} {'Pattern Match'}")
    print("-" * 80)
    
    valid_count = 0
    invalid_count = 0
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        category = product['category']
        
        # Get pattern
        code_type = code.split('-')[0] if '-' in code else 'UNKNOWN'
        pattern = patterns.get(code_type)
        
        if pattern and re.match(pattern, code):
            status = "✓ VALID"
            valid_count += 1
            match_info = f"Matches L_{code_type}"
        else:
            status = "✗ INVALID"
            invalid_count += 1
            match_info = "No pattern match"
        
        print(f"{i:<4} {code:<20} {status:<10} {category:<15} {match_info}")
    
    print(f"\n{'='*80}")
    print(f"VALIDATION SUMMARY:")
    print(f"  Valid codes:   {valid_count} ({valid_count/len(products)*100:.1f}%)")
    print(f"  Invalid codes: {invalid_count} ({invalid_count/len(products)*100:.1f}%)")


# ============================================================================
# OPERATION 4: LENGTH ANALYSIS - ALL RECORDS
# ============================================================================

def operation_length_all(products):
    """Analyze lengths of ALL codes."""
    
    print("\n" + "="*80)
    print("OPERATION 4: STRING LENGTH - ALL RECORDS")
    print("="*80)
    
    print("\n Length analysis for every product code\n")
    
    print(f"{'#':<4} {'Code':<20} {'Length':<10} {'Category':<15}")
    print("-" * 55)
    
    length_by_category = defaultdict(list)
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        category = product['category']
        length = len(code)
        
        length_by_category[category].append(length)
        
        print(f"{i:<4} {code:<20} {length:<10} {category:<15}")
    
    # Summary statistics
    print(f"\n{'='*80}")
    print("LENGTH STATISTICS BY CATEGORY:")
    print(f"{'='*80}\n")
    
    for category in sorted(length_by_category.keys()):
        lengths = length_by_category[category]
        avg = sum(lengths) / len(lengths)
        min_len = min(lengths)
        max_len = max(lengths)
        
        print(f"{category}:")
        print(f"  Count: {len(lengths)}")
        print(f"  Average: {avg:.1f} characters")
        print(f"  Range: {min_len} - {max_len}")
        print(f"  All lengths: {sorted(set(lengths))}")
        print()


# ============================================================================
# OPERATION 5: LANGUAGE OPERATIONS - ALL RECORDS
# ============================================================================

def operation_language_operations_all(products):
    """Perform language operations on ALL codes."""
    
    print("\n" + "="*80)
    print("OPERATION 5: LANGUAGE OPERATIONS - ALL RECORDS")
    print("="*80)
    
    # Separate into languages
    languages = defaultdict(set)
    
    for product in products:
        code = product['product_code']
        category = product['category']
        languages[category].add(code)
    
    print("\n Individual Languages (Sets of Codes)\n")
    
    for category in sorted(languages.keys()):
        codes = languages[category]
        print(f"L_{category} = {len(codes)} codes:")
        for code in sorted(codes):
            print(f"  {code}")
        print()
    
    # Union operations
    print("="*80)
    print("UNION OPERATIONS:")
    print("="*80 + "\n")
    
    valid_categories = [cat for cat in languages.keys() if cat != 'Invalid']
    
    if len(valid_categories) >= 2:
        L1 = languages[valid_categories[0]]
        L2 = languages[valid_categories[1]]
        union = L1 | L2
        
        print(f"L_{valid_categories[0]} ∪ L_{valid_categories[1]}:")
        print(f"  Size: {len(union)} codes")
        print(f"  Codes: {sorted(union)}\n")
    
    # Union of all valid categories
    L_all = set()
    for cat in valid_categories:
        L_all |= languages[cat]
    
    print(f"L_all (union of all valid categories):")
    print(f"  Size: {len(L_all)} codes")
    print(f"  Total from: {', '.join(valid_categories)}")


# ============================================================================
# OPERATION 6: CHARACTER ANALYSIS - ALL RECORDS
# ============================================================================

def operation_character_analysis_all(products):
    """Analyze characters in ALL codes."""
    
    print("\n" + "="*80)
    print("OPERATION 6: CHARACTER FREQUENCY - ALL RECORDS")
    print("="*80)
    
    # Collect all codes
    all_codes = [p['product_code'] for p in products]
    all_text = ''.join(all_codes)
    
    # Character frequency
    char_freq = Counter(all_text)
    
    print("\n Complete character frequency analysis\n")
    print("ALL CHARACTER FREQUENCIES (sorted by frequency):")
    print(f"{'Char':<8} {'Count':<10} {'Percentage':<12} {'Visual'}")
    print("-" * 60)
    
    total_chars = len(all_text)
    
    for char, count in char_freq.most_common():
        char_display = char if char not in [' ', '\t', '\n'] else repr(char)
        percentage = (count / total_chars) * 100
        bar = '█' * int(count / 2)
        
        print(f"{char_display:<8} {count:<10} {percentage:>5.1f}%       {bar}")
    
    # Character type analysis
    print(f"\n{'='*80}")
    print("CHARACTER TYPE DISTRIBUTION:")
    print("="*80 + "\n")
    
    digits = sum(1 for c in all_text if c.isdigit())
    uppercase = sum(1 for c in all_text if c.isupper())
    lowercase = sum(1 for c in all_text if c.islower())
    special = sum(1 for c in all_text if not c.isalnum())
    
    print(f"Digits:     {digits:4d} ({digits/total_chars*100:5.1f}%)")
    print(f"Uppercase:  {uppercase:4d} ({uppercase/total_chars*100:5.1f}%)")
    print(f"Lowercase:  {lowercase:4d} ({lowercase/total_chars*100:5.1f}%)")
    print(f"Special:    {special:4d} ({special/total_chars*100:5.1f}%)")
    print(f"Total:      {total_chars:4d}")


# ============================================================================
# OPERATION 7: TRANSFORMATIONS - ALL RECORDS
# ============================================================================

def operation_transformations_all(products):
    """Transform ALL product codes."""
    
    print("\n" + "="*80)
    print("OPERATION 7: DATA TRANSFORMATIONS - ALL RECORDS")
    print("="*80)
    
    print("\n Transforming all codes to different formats\n")
    
    print(f"{'#':<4} {'Original':<20} {'Lowercase':<20} {'No-Dash':<15} {'Hash':<8}")
    print("-" * 75)
    
    for i, product in enumerate(products, 1):
        code = product['product_code']
        
        # Transformations
        lowercase = code.lower()
        no_dash = code.replace('-', '')
        hash_code = sum(ord(c) for c in code) % 10000
        
        print(f"{i:<4} {code:<20} {lowercase:<20} {no_dash:<15} {hash_code:04d}")
    
    print(f"\n✓ Transformed {len(products)} codes")


# ============================================================================
# OPERATION 8: PATTERN STATISTICS - ALL RECORDS
# ============================================================================

def operation_pattern_statistics_all(products):
    """Statistical analysis of ALL patterns."""
    
    print("\n" + "="*80)
    print("OPERATION 8: PATTERN STATISTICS - ALL RECORDS")
    print("="*80)
    
    print("\n Comprehensive pattern analysis\n")
    
    # Analyze patterns
    prefix_count = Counter()
    length_count = Counter()
    delimiter_count = Counter()
    
    for product in products:
        code = product['product_code']
        
        # Count prefix (first 3 chars)
        if len(code) >= 3:
            prefix_count[code[:3]] += 1
        
        # Count length
        length_count[len(code)] += 1
        
        # Count delimiters
        delimiter_count[code.count('-')] += 1
    
    print("PREFIX DISTRIBUTION:")
    print(f"{'Prefix':<10} {'Count':<10} {'Visual'}")
    print("-" * 40)
    for prefix, count in prefix_count.most_common():
        bar = '█' * count
        print(f"{prefix:<10} {count:<10} {bar}")
    
    print("\n" + "="*80)
    print("LENGTH DISTRIBUTION:")
    print(f"{'Length':<10} {'Count':<10} {'Visual'}")
    print("-" * 40)
    for length in sorted(length_count.keys()):
        count = length_count[length]
        bar = '█' * count
        print(f"{length:<10} {count:<10} {bar}")
    
    print("\n" + "="*80)
    print("DELIMITER COUNT DISTRIBUTION:")
    print(f"{'Delimiters':<12} {'Count':<10} {'Visual'}")
    print("-" * 40)
    for delim_count in sorted(delimiter_count.keys()):
        count = delimiter_count[delim_count]
        bar = '█' * count
        print(f"{delim_count:<12} {count:<10} {bar}")


# ============================================================================
# MAIN PROGRAM
# ============================================================================

def main():
    """Process ALL records with complete analysis."""
    
    print("\n" + "█" * 80)
    print("COMPLETE STRING OPERATIONS - PROCESSING ALL RECORDS")
    print("Chapter 02: Languages and Operations on Languages")
    print("█" * 80)
    
    # Load data
    csv_file = os.path.abspath("products.csv")
    products = load_csv_data(csv_file)
    
    if not products:
        print("\n  No data loaded. Exiting...")
        return
    
    # Execute ALL operations on ALL records
    display_all_records(products)
    operation_concatenation_all(products)
    operation_parsing_all(products)
    operation_validation_all(products)
    operation_length_all(products)
    operation_language_operations_all(products)
    operation_character_analysis_all(products)
    operation_transformations_all(products)
    operation_pattern_statistics_all(products)
    
    # Final summary
    print("\n" + "="*80)
    print("FINAL SUMMARY - ALL RECORDS PROCESSED")
    print("="*80)
    
    print(f"\n✓ Total records processed: {len(products)}")
    
    # Category breakdown
    categories = Counter(p['category'] for p in products)
    print(f"\nRecords by category:")
    for category, count in sorted(categories.items()):
        print(f"  {category:<20}: {count:3d} records")
    
    # Valid vs invalid
    patterns = {
        'ELC': r'^ELC-[A-Z]{2}-\d{4}$',
        'CLO': r'^CLO-[SM][ML]-[A-Z]{3}-\d{3}$',
        'BOK': r'^BOK-[FNS]-\d{10}$',
        'FOD': r'^FOD-[DFVC]-\d{2}[A-Z]{2}\d{2}$'
    }
    
    valid = sum(1 for p in products 
                if patterns.get(p['product_code'].split('-')[0] if '-' in p['product_code'] else '')
                and re.match(patterns.get(p['product_code'].split('-')[0]), p['product_code']))
    
    invalid = len(products) - valid
    
    print(f"\nValidation results:")
    print(f"  Valid codes:   {valid:3d} ({valid/len(products)*100:.1f}%)")
    print(f"  Invalid codes: {invalid:3d} ({invalid/len(products)*100:.1f}%)")
    

if __name__ == "__main__":
    main()