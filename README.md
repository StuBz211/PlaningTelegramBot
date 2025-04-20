# PlaningTelegramBot

## Requires.

install `uv` for virtual enviroments: https://docs.astral.sh/uv/getting-started/installation/#installation-methods

MacOS or Linux
```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```


### create virtual enviroment.
```sh
uv venv 
```

### add libs to virtual env
```sh
uv add aiogram==3.20.0
```

#### install to DEV group
```sh
uv add --group=dev ruff==0.11.6
```


### run in uv 

```sh
uv run ruff check
```
