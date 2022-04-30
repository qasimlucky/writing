#!/usr/bin/env python3

import sys
from flake8.main import git

import utils.transport
import utils.session
STRICT = True

if __name__ == '__main__':
    sys.exit(git.hook(strict=STRICT))
