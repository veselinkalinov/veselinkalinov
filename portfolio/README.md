# Portfolio case studies

- [Aivolio](Aivolio.md)
- [AI Prompt Optimizer](AI%20Prompt%20Optimizer.md)

## Run the synthetic workflow demo

From this directory with Python 3.10 or later:

```sh
python demo.py
```

The example shows two checks on fictional data. The first ties an approval to exact editorial inputs and rejects an edit until the changed material is approved. The second rejects a citation that is absent from the source set. Each prints a result code. The program exits nonzero if a check gives the wrong result. It uses the Python standard library and runs offline. Both examples are illustrative implementations for the portfolio.
