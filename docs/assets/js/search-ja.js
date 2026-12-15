(function () {
  if (!window.lunr) return;

  if (typeof Intl.Segmenter === 'function') {
    const japanese = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}]/u;
    const particle = /^[がでとにのはへもやを]$/;
    const segmenter = new Intl.Segmenter('ja', { granularity: 'word' });
    const tokenize = lunr.tokenizer;
    const trim = lunr.trimmer;
    const filterStopWords = lunr.stopWordFilter;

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
    lunr.stopWordFilter = token => particle.test(token.toString()) ? undefined : filterStopWords(token);
    lunr.Pipeline.registerFunction(lunr.trimmer, 'trimKeepingJapanese');
    lunr.Pipeline.registerFunction(lunr.stopWordFilter, 'filterJapaneseParticles');
  }

  jtd.onReady(() => {
    const search = document.getElementById('search-input');
    if (!search) return;
    let lastInput;

    function refresh() {
      if (search.value === lastInput) return;
      lastInput = search.value;
      search.dispatchEvent(new KeyboardEvent('keyup'));
    }

    search.addEventListener('keydown', event => {
      if (event.isComposing || event.keyCode === 229) event.stopImmediatePropagation();
    }, true);

    // The theme updates on keyup, which virtual keyboards and paste can omit.
    search.addEventListener('input', event => {
      if (!event.isComposing) refresh();
    });
    search.addEventListener('compositionend', () => setTimeout(refresh, 0));
    search.addEventListener('keyup', event => {
      if (event.isComposing || (event.isTrusted && event.key !== 'Escape')) {
        event.stopImmediatePropagation();
      } else if (event.key === 'Escape') {
        lastInput = '';
      }
    }, true);
  });
})();
