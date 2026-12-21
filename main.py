# Snooze Forgiveness, Paid in Installments
# A tiny program for the make.fun one-line snooze excuse bounty.
# It writes exactly one English sentence to the entry file.
# The sentence bargains with the alarm instead of blaming it.
# Yesterday-me set the alarm; today-me is the one who pays.
# Forgiveness is possible, but the payment plan is the joke.
# Each snooze buys one small installment of that forgiveness.
# The output path comes from the harness environment.
# MAKEFUN_OUTPUT_DIR wins when the harness provides it.
# Otherwise the program falls back to the fixed /output folder.
# It never writes beside itself and never uses a relative path.
# The repository copy of entry.txt is only a static preview.
import os
from pathlib import Path
EXCUSE = "Please, five more minutes — I can forgive yesterday-me for setting you, but only in five-minute installments."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_path = output_dir / "entry.txt"
assert 1 <= len(EXCUSE) <= 200, "the excuse must fit the 200 character gate"
assert EXCUSE.strip(), "the excuse must not be only whitespace"
output_dir.mkdir(parents=True, exist_ok=True)
output_path.write_text(EXCUSE, encoding="utf-8")
