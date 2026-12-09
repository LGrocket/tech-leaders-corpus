One file per speaker agent: `<slug>.py`, defining `PARSERS = {"<slug>_<site>": function}`.
Import helpers with `from extract import el_text, norm, add_turn, meta, parse_date, ParseError, block_paras`.
A dialogue parser returns {"title", "date", "turns": [{"speaker", "paras": [...]}], "method"}; optional
"note", "date_note", "dropped_cold_open_segments". The coordinator may later promote parsers into extract.py.
