from engine.data_loader import DataLoader
from engine.settings import GeneratorSettings


def main():

    settings = GeneratorSettings()

    scales = DataLoader.load_scales()

    print("\n=== TRAPPIN SETTINGS ===\n")

    print(settings)

    print("\n=== AVAILABLE SCALES ===\n")

    for scale in scales:
        print(f"• {scale.name}")


if __name__ == "__main__":
    main()