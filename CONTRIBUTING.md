# Contributing to the Pygame-ce Book

Thanks for helping make this book and its examples easier to learn from. A
typo fix, a clear bug report, or a more helpful explanation is a welcome
contribution.

## What you can help with

- **Correct the text and comments.** Fix typos, repeated words, and unclear
  explanations, or point out where a listing and its explanation disagree.
  [PR #16](https://github.com/adamsralf/pygame_book/pull/16) is an example of a
  small proofreading contribution.
- **Fix an example.** Check edge cases and compare the program's behavior with
  the book. In [PR #22](https://github.com/adamsralf/pygame_book/pull/22), the
  particle swarm examples were corrected so circles disappear only after
  they have fully moved off the left or right edge of the screen.
- **Flag changes in Pygame-ce.** Include the version and the affected chapter
  or example. [Issue #15](https://github.com/adamsralf/pygame_book/issues/15)
  shows how a change to mouse-click events led to a review of the mouse chapter.
- **Improve a video reference.** If a link is broken or starts at the wrong
  point, include the chapter, the example version, and the correct video URL
  and timestamp. The book uses timestamped links so readers can jump straight
  to the relevant demonstration.

Thanks to [@uche-wealth](https://github.com/uche-wealth) for proofreading the
book and its examples, and to [@FeketeCode](https://github.com/FeketeCode) for
fixing the particle swarm edge checks.

## Report a problem

[Open an issue](https://github.com/adamsralf/pygame_book/issues/new) with the
chapter or page number and, if relevant, the file path and example version
under `src/`. For a code issue, include the steps to reproduce it, what you
expected, what happened, and your Python, Pygame-ce, and operating system
versions. For a text correction, quote the short passage and suggest wording
if you have it.

## Submit a pull request

1. Fork the repository and create a branch from `main`.
2. Make a focused change. Chapter sources are the numbered `.tex` files in
   the repository root. The runnable, versioned examples live under `src/`.
   Keep the explanation and the affected example versions in sync. If you add
   or remove lines in a Python example, check the chapter's `\lstsource` line
   ranges and the labels used by the text.
3. For Python changes, run the affected example with Pygame-ce and check the
   behavior you changed. The repository uses autopep8 with a 79-character
   line length. See the [README](README.md#python-source-formatting) for the
   formatter setup.
4. For LaTeX changes, compile `00 pygamece.tex` with LuaLaTeX if you have the
   tooling available. If you change index entries, run MakeIndex and check
   the result. Report which checks you were able to run.
5. Open a pull request with a short description of the change and how you
   checked it. Link any related issue, using `Closes #<number>` if the change
   fully resolves it.

Keep the English clear and approachable for readers learning game
programming. For index changes, use `\index` for general topics and
`\pygindex` for Pygame API names. Omit the leading `pygame` and separate
namespace components with `!`, as in `\pygindex{sprite!Sprite!kill()}`.
For repeated entries, mark the most detailed explanation with
`|underline`.

See the [README](README.md#license) and [LICENSE](LICENSE) for licensing
information. If you contribute third-party assets, include their source,
license, and any required attribution.
