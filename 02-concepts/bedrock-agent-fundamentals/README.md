# AI Agents on AWS

Hands-on masterclass code. Build agents with the AWS Strands SDK on Amazon Bedrock.

**Open `GUIDE.html` in your browser first** — that's the full teaching companion, with diagrams, explanations, and a copy-paste run command after every concept.

---

## Quick start

### 1. Install

```bash
./setup.sh          # macOS / Linux
setup.bat           # Windows
```

Or manually:
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. AWS credentials

**Option A — temporary SSO credentials (easiest).** In the AWS access portal → your account → *Command line or programmatic access* → copy the block and paste into your terminal:

```bash
export AWS_ACCESS_KEY_ID="ASIA..."
export AWS_SECRET_ACCESS_KEY="..."
export AWS_SESSION_TOKEN="..."
export AWS_DEFAULT_REGION=us-east-1
```

These expire after a few hours — paste a fresh block when they do. They also apply only to the terminal you paste them into.

**Option B — permanent IAM key.** Run `aws configure`.

### 3. Enable the models

AWS console → **Bedrock** → **Model access** (region **us-east-1**) → enable:
- Claude Haiku 4.5
- Amazon Nova Lite
- Claude Sonnet 4.5 *(optional)*

### 4. Verify

```bash
python 00_check_setup.py
```

Checks Python, packages, credentials, region, Bedrock — **and makes a real model call**. If it passes, every lesson will run. If not, it prints the exact fix.

---

## Running the lessons

Run everything **from this folder** (the one with `00_check_setup.py`). The lessons import the shared model settings from [common/bedrock_config.py](../../common/bedrock_config.py) at the repo root, and find it themselves.

### Module 1 — first agents (lessons 01–02)

```bash
python module/01_hello_world_agent.py        # simplest agent, no tools
python module/02_hello_world_langgraph.py    # with a tool — watch the loop
```

### Module 2 — tools (lessons 03–11)

```bash
python module/03_function_to_tool.py         # THE core idea: @tool
python module/04_tip_calculator.py           # first useful tool agent
python module/05_multi_tool_sales.py         # 3 tools, agent picks the order
python module/06_custom_tool_inventory.py    # build your own tool
python module/07_prebuilt_tools.py           # community tools + system prompt
python module/08_multi_prebuilt_tools.py     # combining several tools
python module/09_use_aws.py                  # one tool, many AWS services
python module/10_class_based_tools.py        # shared-resource pattern
python module/11_async_tools.py              # parallel tools: 2s not 6s
```

### Module 3 — capstone (now in `projects/`)

```bash
# see projects/bedrock-travel-planner/README.md for the exact commands

```

---

## Two experiments worth doing in class

**1. Break a docstring.** In `module/03_function_to_tool.py`, change the tool's docstring to just `"""Does a thing."""` and re-run. The agent often stops calling the tool. The docstring isn't a comment — it's the manual the *model* reads to decide if your tool is relevant.

**2. Watch the loop.** Run `module/02_hello_world_langgraph.py` and look at the empty `ai:` line. That's the model choosing to *use a tool* instead of answering. That is the agentic loop.

---

## Changing the model

All lessons import from [common/bedrock_config.py](../../common/bedrock_config.py). Change it once there:

```python
MODEL_ID = os.environ.get("MODEL_ID", NOVA_LITE)   # swap NOVA_LITE → HAIKU or SONNET
```

Or per-run:

```bash
export MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
```

---

## Troubleshooting

| Error | Fix |
|---|---|
| `ResourceNotFoundException ... end of its life` / `marked by provider as Legacy` | Model retired. Run `python 01_list_models.py`, pick a live one, set it in `common/bedrock_config.py`. |
| `AccessDeniedException` | Model not enabled in Bedrock → Model access, or wrong region. |
| `ExpiredToken` / `InvalidClientTokenId` | Credentials expired. Paste a fresh SSO block, or re-run `aws configure`. |
| `ModuleNotFoundError: No module named 'strands'` | Virtual env not active: `source .venv/bin/activate`. |
| Script seems to hang | A tool is waiting for consent — type `y` and press Enter. |
| Works in one terminal, not another | Credentials are per-terminal. Paste them again. |
| Worked yesterday, fails today | Almost always expired credentials. Run `python 00_check_setup.py`. |

**Note:** if `AWS_ACCESS_KEY_ID` etc. are set as environment variables, they *override* anything saved by `aws configure`. Diagnose with:

```bash
env | grep AWS
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN
```

---

## Cost

Everything runs on your laptop and calls Bedrock per request. All lessons together cost **a fraction of a cent**. Nothing runs in the background — nothing to shut down.

---

## Files

```
.
├── GUIDE.html            ← open this first
├── README.md
├── requirements.txt
├── setup.sh / setup.bat
├── 00_check_setup.py     ← run this first
├── 01_list_models.py     ← when a model is retired
└── module/               ← lessons 01–11 (Module 1: 01–02, Module 2: 03–11)
                            test.py = bare boto3 Bedrock call
The model IDs live in ../../common/bedrock_config.py (change once, applies everywhere).
The capstone lives in ../../projects/bedrock-travel-planner/
```
