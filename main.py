from engine.pattern_loader import PatternLoader


def main():

    patterns = PatternLoader.load_melody_patterns("Atlanta")

    print("\n=== ATLANTA MELODY PATTERNS ===\n")

    for pattern in patterns:
        print(pattern)


if __name__ == "__main__":
    main()