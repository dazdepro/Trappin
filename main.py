from engine.data_loader import DataLoader


def main():

    scales = DataLoader.load_scales()

    print("\nLoaded Scales\n")

    for scale in scales:
        print(scale)


if __name__ == "__main__":
    main()