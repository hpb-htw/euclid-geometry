from doctest import ELLIPSIS, NORMALIZE_WHITESPACE

from sybil import Sybil
from sybil.parsers.markdown import PythonCodeBlockParser as MarkdownPythonCodeBlockParser
from sybil.parsers.myst import PythonCodeBlockParser as MySTPythonCodeBlockParser

from sybil.parsers.rest import DocTestParser

python_examples = Sybil(
    parsers=[
        MySTPythonCodeBlockParser(),
    ],
    patterns=["*.py"],
)

markdown_examples = Sybil(
    parsers=[
        MarkdownPythonCodeBlockParser(),
    ],
    patterns=["*.md"],
)

"""
pytest_collect_file = (
    python_examples
#    + markdown_examples
).pytest()
"""

pytest_collect_file = Sybil(
    parsers=[DocTestParser(optionflags=ELLIPSIS | NORMALIZE_WHITESPACE)],
    patterns=["*.py"],
).pytest()