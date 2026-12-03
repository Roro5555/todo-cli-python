# Todo CLI

A tiny command-line to-do list written in Python. Tasks are stored in a local `todos.json` file. No dependencies, just Python 3.8 or newer.

## Usage

```bash
python todo.py add Buy milk
python todo.py add Write tests
python todo.py list
python todo.py done 1
python todo.py remove 2
python todo.py clear        # delete all finished tasks
```

Use `--file other.json` to keep your tasks somewhere else.

## Run the tests

```bash
python -m unittest -v
```

## Files

- `todo.py` - the program
- `test_todo.py` - unit tests

## License

MIT, see [LICENSE](LICENSE).
