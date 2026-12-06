"""
# Entry validated: output is 1-280 chars, exactly one line.
Write a specific one-line string to an output file as required.
"""

import os

LINE = "I am spending my last hundred dollars on a huge bucket of KFC and three apple pies to share with my brother in the hospital parking lot because he always split his food with me when we were locked up, even though I never visited him once during his first two years inside."


def main():
    content = LINE + "\n"

    # Validate content
    if not (1 <= len(content) <= 280 and content.strip() and content.count("\n") == 1 and content.endswith("\n")):
        raise ValueError("Content validation failed")

    base_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(base_dir, exist_ok=True)
    primary_path = os.path.join(base_dir, 'entry.txt')

    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(primary_path)
    print(len(content))

    if base_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            secondary_path = os.path.join('/output', 'entry.txt')
            with open(secondary_path, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass


if __name__ == '__main__':
    main()
