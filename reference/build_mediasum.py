"""REFERENCE corpus 2: MediaSum (Zhu et al. 2021), NPR and CNN interview transcripts, interviewee turns only.

Source: Hugging Face dataset ccdv/mediasum (test + validation splits, 20,000 transcripts, 2000-2020), downloaded
to reference/cache/mediasum/ (gitignored; the dataset is public and re-downloadable; sha256 recorded below).
Kept: transcripts dated 2014-01-01 or later (closest to the study era). Dropped speakers:
  - labels containing HOST, ANCHOR, CORRESPONDENT, REPORTER, CONTRIBUTOR, CNN, NPR, BYLINE, ANNOUNCER,
    UNIDENTIFIED, QUESTION, CROSSTALK, BEGIN/END (videotape markers);
  - any other label whose surname matches a staff surname anywhere in the dataset (CNN often labels anchors by
    surname only), and the speaker of each transcript's first utterance (the anchor/host opens the segment).
Caveat: CNN segments include clips of politicians' speeches and press conferences (e.g. TRUMP), which are not
interview answers; the NPR subset is cleaner. Results are reported for NPR and CNN separately.
Output: reference/cache/mediasum_guests.jsonl  {doc_id, source, program, date, text}
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "reference" / "cache" / "mediasum"
OUT = ROOT / "reference" / "cache" / "mediasum_guests.jsonl"
STAFF = re.compile(r"HOST|ANCHOR|CORRESPONDENT|REPORTER|CONTRIBUTOR|\bCNN\b|\bNPR\b|BYLINE|ANNOUNCER|UNIDENTIFIED|"
                   r"QUESTION|CROSSTALK|BEGIN|END VIDEO|COMMERCIAL|\(VOICE-OVER\)", re.I)


def surname(label):
    name = re.split(r"[,(]", label)[0].strip()
    toks = [t for t in re.findall(r"[A-Za-z'\-]+", name) if t.lower() not in ("mr", "ms", "mrs", "dr")]
    return toks[-1].upper() if toks else ""


def main():
    n_in = n_out = words = 0
    staff_all = set()
    for f in ("test_data.txt", "val_data.txt"):
        for line in open(SRC / f, encoding="utf-8"):
            d = json.loads(line)
            staff_all |= {surname(s) for s in d["speaker"] if STAFF.search(s)}
    staff_all.discard("")
    with open(OUT, "w", encoding="utf-8") as out:
        for f in ("test_data.txt", "val_data.txt"):
            for line in open(SRC / f, encoding="utf-8"):
                d = json.loads(line)
                n_in += 1
                if d["date"] < "2014-01-01":
                    continue
                staff = staff_all | {surname(d["speaker"][0])} if d["speaker"] else staff_all
                keep = [u for s, u in zip(d["speaker"], d["utt"])
                        if not STAFF.search(s) and surname(s) not in staff]
                if not keep:
                    continue
                text = "\n\n".join(keep)
                words += len(text.split())
                n_out += 1
                out.write(json.dumps({"doc_id": d["id"], "source": d["id"].split("-")[0], "program": d["program"],
                                      "date": d["date"], "text": text}) + "\n")
    shas = {f: hashlib.sha256((SRC / f).read_bytes()).hexdigest() for f in ("test_data.zip", "val_data.zip")}
    meta = {"transcripts_read": n_in, "kept_2014plus_with_guest_turns": n_out, "words": words, "zip_sha256": shas,
            "source": "https://huggingface.co/datasets/ccdv/mediasum"}
    (ROOT / "reference" / "mediasum_meta.json").write_text(json.dumps(meta, indent=1))
    print(meta)


if __name__ == "__main__":
    main()
