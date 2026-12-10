# examples/marea · a finished example

MAREA is the fictional mineral sunscreen for runners in Barcelona that you used in Sessions 2 to 6. This folder shows what a repository looks like at LEVEL 4 (CAPSTONE READY): a filled brand file, a scout report, the designer skill with every GROUP block written, the design, four agents and one run.

**Honesty note.** These files were written by hand to show the format and the level of specificity expected. They are not the output of a real run, and every figure in them is illustrative. Your files must come from your own runs.

To look at it in place (for example, if your group is stuck or your session failed):

```
python3 tools/load_example.py marea
python3 tools/check_repo.py
```

`load_example.py` copies these files into brand/, briefs/, scout/, design/, .claude/ and runs/. It refuses to overwrite files you have already filled unless you add `--force`.
