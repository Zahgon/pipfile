import toml

import codecs
import json
import hashlib
import platform
import sys
import os


def format_full_version(info):
    pass



class PipfileParser(object):
    def __init__(self, filename='Pipfile'):
        self.filename = filename
        self.sources = []
        self.groups = {
            'default': [],
            'develop': []
        }
        self.group_stack = ['default']
        self.requirements = []

    def __repr__(self):
        return '<PipfileParser path={0!r}>'.format(self.filename)

    def inject_environment_variables(self, d):
        """
        Recursively injects environment variables into TOML values
        """
        pass

    def parse(self):
        # Open the Pipfile.
        pass


class Pipfile(object):
    def __init__(self, filename):
        super(Pipfile, self).__init__()
        self.filename = filename
        self.data = None

    @staticmethod
    def find(max_depth=3):
        """Returns the path of a Pipfile in parent directories."""
        pass

    @classmethod
    def load(klass, filename):
        """Load a Pipfile from a given filename."""
        pass

    @property
    def hash(self):
        """Returns the SHA256 of the pipfile's data."""
        pass

    @property
    def contents(self):
        """Returns the contents of the pipfile."""
        pass

    def lock(self):
        """Returns a JSON representation of the Pipfile."""
        pass

    def assert_requirements(self):
        """"Asserts PEP 508 specifiers."""
        pass


def load(pipfile_path=None):
    """Loads a pipfile from a given path.
    If none is provided, one will try to be found.
    """
    pass
