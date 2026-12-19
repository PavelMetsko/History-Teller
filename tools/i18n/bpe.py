"""Moses tokenization and subword BPE for the English → Polish Argos model.

Install sacremoses and subword-nmt alongside CTranslate2. Import lazily so other
language packs with SentencePiece can still run without either dependency.
"""
from pathlib import Path


class BPEProcessor:
    def __init__(self, model_file, lang='pl'):
        from sacremoses import MosesDetokenizer, MosesPunctNormalizer, MosesTokenizer
        from subword_nmt.apply_bpe import BPE

        self.normalize = MosesPunctNormalizer(lang='en').normalize
        self.tokenize = MosesTokenizer(lang='en').tokenize
        self.detokenize = MosesDetokenizer(lang=lang).detokenize
        with Path(model_file).open(encoding='utf-8') as codes:
            self.bpe = BPE(codes)

    def encode(self, texts, out_type=str):
        if out_type is not str:
            raise TypeError('CTranslate2 BPE input must be token strings')
        if isinstance(texts, str):
            return self.bpe.segment_tokens(self.tokenize(self.normalize(texts)))
        return [self.encode(text) for text in texts]

    def decode(self, tokens):
        # Only join continuation markers, leaving punctuation for Moses.
        words = ' '.join(tokens).replace('@@ ', '').removesuffix('@@').split()
        return self.detokenize(words).replace(' @-@ ', '-')
