from sybil import Sybil
from sybil.parsers.markdown import PythonCodeBlockParser as MarkdownPythonCodeBlockParser
from sybil.parsers.myst import PythonCodeBlockParser as MySTPythonCodeBlockParser
from sybil.evaluators.doctest import DocTestEvaluator
from sybil.parsers.markdown import CodeBlockParser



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


pytest_collect_file = (
    python_examples
    + markdown_examples
).pytest()