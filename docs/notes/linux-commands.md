# Linux Commands I Reach For

```bash
ls -la                 # list with details
pwd                    # where am I
find . -name '*.py'    # locate files
grep -rn 'TODO' .      # search contents
tail -f app.log        # follow a log
ps aux | grep python   # find processes
du -sh *               # what is eating disk
```

Read a command's output before piping it into something destructive, and prefer `rm -i` when unsure.
