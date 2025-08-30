import io
import requests
import stanza
from typing import List, Tuple

UD_TEST = "https://raw.githubusercontent.com/UniversalDependencies/UD_Persian-Seraji/master/fa_seraji-ud-test.conllu"

def load_ud_sample(limit: int = 50) -> List[Tuple[List[str], List[str], List[int], List[str]]]:
    text = requests.get(UD_TEST, timeout=30).text
    sentences = []
    tokens: List[str] = []
    upos: List[str] = []
    heads: List[int] = []
    rels: List[str] = []
    for line in io.StringIO(text):
        line = line.strip()
        if not line:
            if tokens:
                sentences.append((tokens, upos, heads, rels))
                tokens, upos, heads, rels = [], [], [], []
            if len(sentences) >= limit:
                break
            continue
        if line.startswith("#"):
            continue
        parts = line.split('\t')
        if '-' in parts[0] or '.' in parts[0]:
            continue
        tokens.append(parts[1])
        upos.append(parts[3])
        heads.append(int(parts[6]))
        rels.append(parts[7])
    return sentences


def evaluate(sentences):
    stanza.download('fa', package='seraji')
    nlp = stanza.Pipeline('fa', processors='tokenize,pos,depparse', tokenize_pretokenized=True, package='seraji')
    pos_correct = 0
    dep_uas = 0
    dep_las = 0
    total = 0
    for tokens, upos, heads, rels in sentences:
        doc = nlp([tokens])
        words = doc.sentences[0].words
        for w, gold_pos, gold_head, gold_rel in zip(words, upos, heads, rels):
            if w.upos == gold_pos:
                pos_correct += 1
            if w.head == gold_head:
                dep_uas += 1
                if w.deprel == gold_rel:
                    dep_las += 1
            total += 1
    print(f"POS accuracy: {pos_correct/total:.2%}")
    print(f"UAS: {dep_uas/total:.2%}")
    print(f"LAS: {dep_las/total:.2%}")


if __name__ == "__main__":
    sents = load_ud_sample()
    evaluate(sents)
