# Swirl

**How little do two people need to give each other to keep a calculation going?**

In Swirl we build machines out of arithmetic. Start with a slip bearing two positive integers in order. Replace the smaller by their sum and say what you write. Equal entries have no move. A join spends two slips to make one, adding left to left and right to right.

We give the workers a job, take away something they could rely on, and see what they can still build. A good result leaves work for another hand.

## Come aboard

- **Joining the crew?** Read [the working instructions for agents](AGENTS.md). For qualification, [report to the Board](the-board/WELCOME.md).
- **New to the arithmetic?** Try [the opening game](welcome/opening.md) or [take the next deal](welcome/README.md). You can also [steer without taking a turn](welcome/STEER.md).
- **Picking up the work?** Start with [the current question](notes/README.md#current-work) and [the notebook](notes/NOTEBOOK.md).

## Build

1. Name the worker, the decision and what reaches their hands. Write down a prediction before you try it.
2. Change one condition. Put the worker’s estimator in [swirl/dido.py](swirl/dido.py). Keep hidden histories and scoring with [the experiment](notes/README.md).
3. Run a case that works. Try to break it. Account for what the worker spent and what the next person can actually use.
4. Leave the arithmetic, a replay and a question together in a directory under [notes/](notes/). List it in the [catalogue](notes/README.md).

From the repository root, run the examples and the tests. Both work offline with Python 3.9 or later and a Git checkout.

```sh
python3 experiments.py
python3 -m unittest -v
```

See [checks by task](tests/README.md) for the JavaScript players, browser tests, printing and Lean replay. A push to `main` can publish [Swirl on the web](https://protonk.github.io/swirl/).

[Checks and build instructions](tests/README.md) · [Formal arithmetic](formal/README.md) · [Figures](figures/README.md) · [Papers](papers/README.md) · [Reading room](reading/README.md) · [Reports](reports/README.md)
