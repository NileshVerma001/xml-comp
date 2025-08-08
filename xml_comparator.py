#!/usr/bin/env python3
import xml.etree.ElementTree as ET
import sys
from collections import defaultdict
import time

def extract_tags_optimized(file_path):
    """Extract all unique tags from XML file efficiently"""
    print(f"Processing {file_path}...")
    start_time = time.time()
    
    tags = set()
    try:
        # Use iterparse for memory-efficient parsing of large files
        for event, elem in ET.iterparse(file_path, events=('start',)):
            tags.add(elem.tag)
            # Clear element to free memory
            elem.clear()
    except ET.ParseError as e:
        print(f"Error parsing {file_path}: {e}")
        return set()
    
    end_time = time.time()
    print(f"Extracted {len(tags)} unique tags from {file_path} in {end_time - start_time:.2f}s")
    return tags

def compare_xml_files(file_a_path, file_b_path):
    """Compare two XML files and return tag differences"""
    print("Starting XML comparison...")
    
    # Extract tags from both files
    tags_a = extract_tags_optimized(file_a_path)
    tags_b = extract_tags_optimized(file_b_path)
    
    if not tags_a or not tags_b:
        return None, None, None
    
    # Calculate differences using set operations
    common_tags = tags_a & tags_b
    only_in_a = tags_a - tags_b
    only_in_b = tags_b - tags_a
    
    print(f"\nComparison Results:")
    print(f"Common tags: {len(common_tags)}")
    print(f"Only in A: {len(only_in_a)}")
    print(f"Only in B: {len(only_in_b)}")
    
    return sorted(common_tags), sorted(only_in_a), sorted(only_in_b)

def main():
    if len(sys.argv) != 3:
        print("Usage: python xml_comparator.py <file_a.xml> <file_b.xml>")
        sys.exit(1)
    
    file_a = sys.argv[1]
    file_b = sys.argv[2]
    
    common, only_a, only_b = compare_xml_files(file_a, file_b)
    
    if common is None:
        print("Failed to process files")
        return
    
    # Output results
    print("\n" + "="*50)
    print("COMMON TAGS:")
    for tag in common:
        print(f"  {tag}")
    
    print(f"\nTAGS ONLY IN {file_a}:")
    for tag in only_a:
        print(f"  {tag}")
    
    print(f"\nTAGS ONLY IN {file_b}:")
    for tag in only_b:
        print(f"  {tag}")

if __name__ == "__main__":
    main()