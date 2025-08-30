"""Pipeline composition utilities.

The ``Pipeline`` class allows chaining together multiple processing steps. Each
step in the pipeline can be either a callable that takes a single argument
(usually a string or list of tokens) and returns its processed output, or an
object implementing the ``__call__`` method. The output of one step is passed
directly into the next. The final output of :meth:`Pipeline.run` is the
result of the last step.

Example
-------

>>> from naghz.pipeline import Pipeline
>>> from naghz.normalizer import Normalizer
>>> from naghz.tokenizer import Tokenizer
>>> text = "سلام، دنیا!"
>>> pipeline = Pipeline(steps=[Normalizer(), Tokenizer().tokenize_words])
>>> pipeline.run(text)
['سلام', ',', 'دنیا', '!']

"""

from typing import Any, Callable, Iterable, List


class Pipeline:
    """Simple pipeline for sequential text processing.

    Steps can be appended dynamically via :meth:`add_step`.

    Parameters
    ----------
    steps : Iterable[Callable]
        An iterable of callables. Each step should accept a single input and
        return the processed output, which will be passed to the next step.
    """

    def __init__(self, steps: Iterable[Callable[[Any], Any]]) -> None:
        self.steps: List[Callable[[Any], Any]] = list(steps)

    def add_step(self, step: Callable[[Any], Any]) -> None:
        """Append a new processing step to the pipeline.

        Parameters
        ----------
        step : Callable[[Any], Any]
            A callable that accepts the current pipeline output and returns a
            new output to be fed into the next step.
        """
        self.steps.append(step)

    def run(self, text: Any) -> Any:
        """Run the pipeline on the given text.

        Parameters
        ----------
        text : Any
            Input text or tokens for the first step of the pipeline.

        Returns
        -------
        Any
            The output of the final pipeline step.
        """
        result: Any = text
        for step in self.steps:
            result = step(result)
        return result

    def __call__(self, text: Any) -> Any:
        return self.run(text)
