# OpenKey provider for goose

Use [OpenKey](https://openkey.ai) models in [goose](https://github.com/aaif-goose/goose) with one OpenKey API key. Models from OpenAI, Anthropic, Google, DeepSeek and more, plus your own provider keys (BYOK), are available through one OpenAI-compatible endpoint.

## Install

Tested with goose 1.62.

```bash
mkdir -p ~/.config/goose/custom_providers
curl -fsSL https://raw.githubusercontent.com/openkeyhq/goose-openkey-provider/main/openkey.json \
  -o ~/.config/goose/custom_providers/openkey.json
export OPENKEY_API_KEY=sk-ok-...          # from https://openkey.ai/console/keys
goose run --provider openkey --model openai/gpt-4.1-mini -t "Hello"
```

To make OpenKey your default, run `goose configure`, choose **Configure Providers**, then **OpenKey**. goose stores the key in your system keyring and asks for a model.

## What the file does

- Adds an `openkey` provider to goose's OpenAI-compatible engine at `https://api.openkey.ai/v1`. goose sends GPT-5 and o-series models to OpenKey's `/v1/responses` and every other model to `/v1/chat/completions`.
- Reads the models your key can reach from OpenKey's `GET /v1/models`. goose leaves out models it knows cannot call tools or take text. The eight models in the file are the list goose falls back to when the model list cannot be read, with their context windows.
- Contains no code. goose reads the file when it starts.

## Configuration

| Setting | Default | Purpose |
|---|---|---|
| `OPENKEY_API_KEY` | none | Your OpenKey API key (`sk-ok-…`) |
| `OPENKEY_GOOSE_BASE_URL` | `https://api.openkey.ai/v1` | Another OpenKey endpoint, such as a regional one, in the `/v1` form |

The file does not read `OPENKEY_BASE_URL`. OpenKey's SDKs use that variable for the API root without `/v1`.

## Development

```bash
python3 -m unittest discover -s tests   # offline checks of openkey.json
```
