# Spotify Extractor

Extract and analyze Spotify data.

## Installation

### Development Installation

```bash
git clone <repository-url>
cd spotipy_extractor
pip install -e ".[dev]"
```

### Production Installation

```bash
pip install spotipy-extractor
```

## Usage

### Command Line

Run the module directly:

```bash
python -m spotipy_extractor --help
```

Or use the installed command:

```bash
spotipy-extractor --help
```

#### Available Commands

```bash
spotipy-extractor extract --output data.json
```

### As a Library

```python
from spotipy_extractor import extract_spotify_data

data = extract_spotify_data()
```

## Development

### Running Tests

```bash
pytest
```

### Code Quality

Format code:
```bash
black src tests
```

Check linting:
```bash
flake8 src tests
```

Type checking:
```bash
mypy src
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.
