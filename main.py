from engine.config import config


def main():

    config.create_directories()

    print("Project Root:")
    print(config.ROOT)

    print()

    print("Data Folder:")
    print(config.DATA)

    print()

    print("Configuration Folder:")
    print(config.CONFIG)

    print()

    print("Output Folder:")
    print(config.OUTPUT)


if __name__ == "__main__":
    main()