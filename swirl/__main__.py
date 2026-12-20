"""Play After you. Keep the original post's command-line switches working."""

import sys

if __name__ == "__main__":
    old = {"--opening", "--direct", "--locked", "--cycle", "--turns", "--trace",
           "--tally", "--pace"}
    if any(arg.split("=", 1)[0] in old for arg in sys.argv[1:]):
        from .universe.__main__ import main
    else:
        from .after_you import main
    main()
