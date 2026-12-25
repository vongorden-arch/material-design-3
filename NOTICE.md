# Copyright and upstream notice

- Material Design, Material Symbols and the official Material Design documentation,
  images, videos and trademarks are the property of Google and their respective
  authors. Official texts and linked media are included here as an offline,
  attributed engineering reference; each archived Markdown page keeps its
  official source URL. Verify the official site terms and upstream licences
  before commercial redistribution of those materials.
- The original Chinese engineering summaries, CSS token generator, starter
  application, validation and build scripts are provided under the MIT License
  (see LICENSE). The MIT license does not grant rights to Google's upstream
  documentation, images, videos or fonts.
- The repository intentionally does not commit the 2.2 GB media cache.
  Run `python scripts/rehydrate_source.py`, then `python scripts/download_media.py
  --research raw/_work` to download official media locally, and finally
  `python scripts/build_archive.py --research raw/_work` to rewrite links.
