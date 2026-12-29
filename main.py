import os

def write_key_story():
    text = "After years in your coat pocket with lint and grocery receipts, we latched ourselves and the spare key in for one Tuesday night, just to watch you stand at the door jangling for us."
    
    assert 1 <= len(text) <= 200
    assert '\n' not in text
    assert text == text.strip()
    assert text.endswith('.') and text.count('.') == 1
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    try:
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        file_path = os.path.join(output_dir, 'entry.txt')
        with open(file_path, 'w') as f:
            f.write(text)
    except Exception:
        # Fallback to ./output
        fallback_dir = './output'
        if not os.path.exists(fallback_dir):
            os.makedirs(fallback_dir)
        file_path = os.path.join(fallback_dir, 'entry.txt')
        with open(file_path, 'w') as f:
            f.write(text)

if __name__ == "__main__":
    write_key_story()
