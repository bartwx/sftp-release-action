import sys

from src.package import package
from src.upload import upload_source
from src.utils import validate_arguments, validate_path


def main():
    print(sys.argv)
    build, protocol, version, host, port, user, password, path = validate_arguments(
        sys.argv
    )

    ## The path must be a WordPress theme location
    validate_path(path)

    package(version, build)
    upload_source("./package", path, host, port, user, password)


if __name__ == "__main__":
    main()
