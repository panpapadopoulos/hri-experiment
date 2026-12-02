"""Package existing combined exports; no scores or statistics are computed."""
import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    names = ["trial_data.csv", "participant_data.csv", "trust_wide.csv", "trust_long.csv", "behavior_summary.csv"]
    source = args.source.resolve()
    output = args.output.resolve()
    if source == output or output in source.parents:
        raise ValueError("Output must be separate from the source exports")
    before = {name: hashlib.sha256((source/name).read_bytes()).hexdigest() for name in names}
    pf, participants = read(source/"participant_data.csv")
    tf, trust = read(source/"trust_wide.csv")
    def index(rows):
        result = {row["participant_id"]: row for row in rows}
        if len(result) != len(rows):
            raise ValueError("Duplicate participant IDs")
        return result
    pi, ti = index(participants), index(trust)
    if pi.keys() != ti.keys():
        raise ValueError("Participant and questionnaire IDs differ")
    common = set(pf) & set(tf)
    for key in pi:
        for field in common:
            if pi[key][field] != ti[key][field]:
                raise ValueError(f"Conflicting shared value: {field}")
    fields = pf + [field for field in tf if field not in pf]
    output.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source/"trial_data.csv", output/"trialdata.csv")
    with (output/"questiondata.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows([{**row, **ti[row["participant_id"]]} for row in participants])
    analysis = output/"analysis_exports"
    analysis.mkdir(exist_ok=True)
    for name in names:
        shutil.copyfile(source/name, analysis/name)
    _, trial_rows = read(output/"trialdata.csv")
    _, question_rows = read(output/"questiondata.csv")
    assert len(question_rows) == len(participants)
    assert all(row == {**pi[row["participant_id"]], **ti[row["participant_id"]]} for row in question_rows)
    assert (output/"trialdata.csv").read_bytes() == (source/"trial_data.csv").read_bytes()
    assert all(hashlib.sha256((source/name).read_bytes()).hexdigest() == value for name, value in before.items())
    manifest = {"source_sha256": before, "trial_rows": len(trial_rows), "question_rows": len(question_rows), "question_columns": len(fields), "operation": "Byte-copy trials; one-to-one participant/trust-wide join. No new scores or tests."}
    (output/"manifest.json").write_text(json.dumps(manifest, indent=2)+"\n")
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
