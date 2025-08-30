"""Command-line interface for naghz.

This module uses the ``click`` library to expose the main functionality of the
package via a set of subcommands. Invoke ``naghz --help`` for usage
information.
"""

from __future__ import annotations

import json
import sys
from typing import Optional

import click

from .colloquial import ColloquialConverter
from .ner import recognize_entities
from .normalizer import Normalizer
from .sentiment import analyze_sentiment
from .summarizer import summarize
from .tokenizer import Tokenizer


def _read_input(text: Optional[str], file: Optional[click.File]) -> str:
    """Read input from either a direct string or a file object."""
    if file is not None:
        return file.read()
    if text is not None:
        return text
    # Read from stdin
    return sys.stdin.read()


@click.group()
def cli() -> None:
    """naghz: پردازش زبان طبیعی فارسی از خط فرمان."""
    pass


@cli.command(help="Normalize Persian text")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def normalize(file: Optional[click.File], text: Optional[str]) -> None:
    normalizer = Normalizer()
    inp = _read_input(text, file)
    click.echo(normalizer.normalize(inp))


@cli.command(help="Tokenize Persian text into words")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def tokenize(file: Optional[click.File], text: Optional[str]) -> None:
    tokenizer = Tokenizer()
    inp = _read_input(text, file)
    tokens = tokenizer.tokenize_words(inp)
    click.echo(" ".join(tokens))


@cli.command(help="Convert colloquial forms to formal")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def colloquial(file: Optional[click.File], text: Optional[str]) -> None:
    conv = ColloquialConverter()
    inp = _read_input(text, file)
    click.echo(conv.convert(inp))


@cli.command(help="Perform sentiment analysis")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def sentiment(file: Optional[click.File], text: Optional[str]) -> None:
    inp = _read_input(text, file)
    result = analyze_sentiment(inp)
    click.echo(json.dumps(result, ensure_ascii=False))


@cli.command(help="Recognise named entities (PERSON/ORG/LOC)")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def ner(file: Optional[click.File], text: Optional[str]) -> None:
    inp = _read_input(text, file)
    ents = recognize_entities(inp)
    # Format as JSON for easy parsing
    res = [
        {"span": span, "type": typ, "start": start, "end": end}
        for span, typ, start, end in ents
    ]
    click.echo(json.dumps(res, ensure_ascii=False))


@cli.command(help="Summarise text by extracting top-k sentences")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.option("-k", "--sentences", default=3, show_default=True, type=int,
              help="Number of sentences in the summary")
@click.argument("text", required=False)
def summarise(file: Optional[click.File], sentences: int, text: Optional[str]) -> None:
    inp = _read_input(text, file)
    summary = summarize(inp, sentences=sentences)
    for sent in summary:
        click.echo(sent)


@cli.command(help="Part-of-speech tagging")
@click.option("--backend", default="stanza", show_default=True, help="Backend model name")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.option("--conllu", is_flag=True, help="Output in CoNLL-U format")
@click.argument("text", required=False)
def pos(
    file: Optional[click.File],
    backend: str,
    conllu: bool,
    text: Optional[str],
) -> None:
    from .models.registry import resolve_pos
    from .normalizer import Normalizer
    from .tokenizer import Tokenizer
    from .parsing.ud import pos_to_conllu

    inp = _read_input(text, file)
    norm = Normalizer().normalize(inp)
    tokens = Tokenizer().tokenize_words(norm)
    tagger = resolve_pos(backend)
    tags = tagger.tag(tokens)
    if conllu:
        click.echo(pos_to_conllu(tokens, tags))
    else:
        click.echo(" ".join(f"{tok}/{tag}" for tok, tag in zip(tokens, tags)))


@cli.command(help="Dependency parsing")
@click.option("--backend", default="stanza", show_default=True, help="Backend model name")
@click.option("--input", "file", type=click.File("r"), help="Input file path")
@click.argument("text", required=False)
def parse(
    file: Optional[click.File],
    backend: str,
    text: Optional[str],
) -> None:
    from .models.registry import resolve_dep
    from .normalizer import Normalizer
    from .tokenizer import Tokenizer
    from .parsing.ud import to_conllu

    inp = _read_input(text, file)
    norm = Normalizer().normalize(inp)
    tokens = Tokenizer().tokenize_words(norm)
    parser = resolve_dep(backend)
    deps = parser.parse(tokens)
    click.echo(to_conllu(deps))
