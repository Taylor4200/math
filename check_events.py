import zstandard as zstd

# Decompress and read the file
decompressor = zstd.ZstdDecompressor()
with open('games/0_0_lines/library/publish_files/books_base.jsonl.zst', 'rb') as f:
    data = decompressor.decompress(f.read()).decode('UTF-8')

lines = data.split('\n')
total_lines = len(lines)
empty_events = len([l for l in lines if l and '"events":[]' in l])
non_empty_events = len([l for l in lines if l and '"events":[' in l and '"events":[]' not in l])

print(f'Total lines: {total_lines}')
print(f'Lines with empty events: {empty_events}')
print(f'Lines with non-empty events: {non_empty_events}')
print(f'Percentage with empty events: {empty_events/total_lines*100:.1f}%') 