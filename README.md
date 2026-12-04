Starter template for my projects to get back into programming. It sets up a Python, R and C++ toolchain
and checks it with a small example: log returns of a price series,
implemented in all three languages.

## Setup
Requires [uv](https://docs.astral.sh/uv/), R and CMake.
```
uv sync
```

## Run
- Python tests: `uv run pytest`
- R: `Rscript r/returns.R`
- C++: `cmake -S cpp -B build && cmake --build build && ./build/returns`

All three print the same values for the prices `[100, 101, 99, 102]`.

## Layout
- `src/project_template/` – Python package
- `tests/` – pytest tests
- `r/` – R scripts
- `cpp/` – C++ code and CMakeLists.txt
- `notes/` – notes on papers and derivations
- `data/` – local data (not committed)
