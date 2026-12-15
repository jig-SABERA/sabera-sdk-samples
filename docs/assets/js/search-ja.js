(function () {
  if (!window.lunr || typeof Intl.Segmenter !== 'function') return;

  const japanese = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}]/u;
  const segmenter = new Intl.Segmenter('ja', { granularity: 'word' });
  const tokenize = lunr.tokenizer;
  const trim = lunr.trimmer;

  function tokenizeJapanese(input, metadata) {
    return tokenize(input, metadata).flatMap(token => {
      const position = token.metadata.position;
      const word = token.toString();
      if (!position || !japanese.test(word)) return [token];

      return Array.from(segmenter.segment(word))
        .filter(part => part.isWordLike)
        .map(part => new lunr.Token(part.segment, {
          ...token.metadata,
          position: [position[0] + part.index, part.segment.length]
        }));
    });
  }

  tokenizeJapanese.separator = tokenize.separator;
  lunr.tokenizer = tokenizeJapanese;
  lunr.trimmer = token => japanese.test(token.toString()) ? token : trim(token);
  lunr.Pipeline.registerFunction(lunr.trimmer, 'trimKeepingJapanese');

  jtd.onReady(() => {
    const search = document.getElementById('search-input');
    if (!search) return;

    function keepCompositionKeys(event) {
      if (event.isComposing || event.keyCode === 229) event.stopImmediatePropagation();
    }

    search.addEventListener('keydown', keepCompositionKeys, true);
    search.addEventListener('keyup', keepCompositionKeys, true);
    search.addEventListener('compositionend', () => {
      setTimeout(() => search.dispatchEvent(new KeyboardEvent('keyup')), 0);
    });
  });
})();
