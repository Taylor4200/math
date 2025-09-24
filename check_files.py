import os
import json
import zstandard as zstd
from pathlib import Path

def check_file_exists(filepath):
    """Check if a file exists and return its size."""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        return True, size
    return False, 0

def decompress_and_check_zst(filepath):
    """Decompress a .zst file and check its contents."""
    try:
        decompressor = zstd.ZstdDecompressor()
        with open(filepath, 'rb') as f:
            data = decompressor.decompress(f.read()).decode('UTF-8')
        
        lines = data.split('\n')
        total_lines = len([l for l in lines if l.strip()])
        
        # Check for empty events
        empty_events = len([l for l in lines if l and '"events":[]' in l])
        non_empty_events = len([l for l in lines if l and '"events":[' in l and '"events":[]' not in l])
        
        # Check first few lines for structure
        first_lines = []
        for i, line in enumerate(lines[:3]):
            if line.strip():
                try:
                    parsed = json.loads(line)
                    first_lines.append(f"Line {i+1}: {parsed.get('id', 'N/A')} - Events: {len(parsed.get('events', []))}")
                except:
                    first_lines.append(f"Line {i+1}: Invalid JSON")
        
        return {
            'exists': True,
            'size': os.path.getsize(filepath),
            'total_lines': total_lines,
            'empty_events': empty_events,
            'non_empty_events': non_empty_events,
            'first_lines': first_lines
        }
    except Exception as e:
        return {
            'exists': False,
            'error': str(e)
        }

def check_csv_file(filepath):
    """Check a CSV file."""
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                lines = f.readlines()
            return {
                'exists': True,
                'size': os.path.getsize(filepath),
                'lines': len(lines)
            }
        else:
            return {'exists': False}
    except Exception as e:
        return {'exists': False, 'error': str(e)}

def main():
    base_path = Path('games/0_0_lines/library')
    
    print("=== Checking 0_0_lines Math Files ===\n")
    
    # Check publish_files directory
    publish_path = base_path / 'publish_files'
    print(f"Publish files directory: {publish_path}")
    if publish_path.exists():
        files = list(publish_path.glob('*'))
        print(f"Found {len(files)} files:")
        for file in files:
            print(f"  - {file.name} ({file.stat().st_size} bytes)")
    else:
        print("  Publish files directory does not exist!")
    
    print("\n=== Checking Key Files ===")
    
    # Check index.json
    index_path = publish_path / 'index.json'
    print(f"\n1. Index file: {index_path}")
    if index_path.exists():
        try:
            with open(index_path, 'r') as f:
                index_data = json.load(f)
            print(f"   ✓ Exists ({index_path.stat().st_size} bytes)")
            print(f"   Modes: {[mode['name'] for mode in index_data.get('modes', [])]}")
        except Exception as e:
            print(f"   ✗ Error reading: {e}")
    else:
        print("   ✗ Does not exist!")
    
    # Check books files
    books_to_check = [
        'books_base.jsonl.zst',
        'books_bonus.jsonl.zst'
    ]
    
    for book_file in books_to_check:
        book_path = publish_path / book_file
        print(f"\n2. Book file: {book_file}")
        
        if book_path.exists():
            result = decompress_and_check_zst(book_path)
            if result['exists']:
                print(f"   ✓ Exists ({result['size']} bytes)")
                print(f"   Total lines: {result['total_lines']}")
                print(f"   Empty events: {result['empty_events']}")
                print(f"   Non-empty events: {result['non_empty_events']}")
                if result['empty_events'] > 0:
                    percentage = (result['empty_events'] / result['total_lines']) * 100
                    print(f"   ⚠️  {percentage:.1f}% have empty events!")
                
                print("   First few lines:")
                for line in result['first_lines'][:2]:
                    print(f"     {line}")
            else:
                print(f"   ✗ Error: {result.get('error', 'Unknown error')}")
        else:
            print("   ✗ Does not exist!")
    
    # Check lookup tables
    lookup_tables = [
        'lookUpTable_base_0.csv',
        'lookUpTable_shadow_spins_0.csv'
    ]
    
    for lookup_file in lookup_tables:
        lookup_path = publish_path / lookup_file
        print(f"\n3. Lookup table: {lookup_file}")
        
        result = check_csv_file(lookup_path)
        if result['exists']:
            print(f"   ✓ Exists ({result['size']} bytes, {result['lines']} lines)")
        else:
            print("   ✗ Does not exist!")
    
    print("\n=== Summary ===")
    if not publish_path.exists() or not list(publish_path.glob('*')):
        print("❌ No publish files found! Run the simulation first.")
    else:
        print("✅ Files found. Check the details above for any issues.")

if __name__ == "__main__":
    main() 