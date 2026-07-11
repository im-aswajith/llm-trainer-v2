<div align="center">

# 🧠 LLM Trainer V2

### Fine-tune, customize, merge, test, and deploy your own personalized LLM

<br>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&center=true&vCenter=true&width=700&lines=Build+Your+Own+Custom+AI+Identity;Fine-Tune+LLMs+with+LoRA;Merge+and+Deploy+Standalone+Models;Train+%E2%80%A2+Customize+%E2%80%A2+Test+%E2%80%A2+Deploy" alt="Typing SVG" />

<br>

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge\&logo=python\&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.4%2B-EE4C2C?style=for-the-badge\&logo=pytorch\&logoColor=white)
![Transformers](https://img.shields.io/badge/%F0%9F%A4%97-Transformers-yellow?style=for-the-badge)
![PEFT](https://img.shields.io/badge/PEFT-LoRA-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey?style=for-the-badge)

<br>

**LLM Trainer V2** is a lightweight Python toolkit for fine-tuning a causal language model with a custom identity using **LoRA**, merging the trained adapter into the base model, and testing the final model through an interactive terminal chat.

[Features](#-features) •
[Installation](#-installation) •
[Quick Start](#-quick-start) •
[Configuration](#%EF%B8%8F-configuration) •
[Training](#-training) •
[Chat](#-chat-with-your-model)

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🧬 Custom AI Identity

Configure your model's:

* Name
* Full model name
* Creator
* Base model
* Training parameters

</td>
<td width="50%">

### ⚡ LoRA Fine-Tuning

Efficiently fine-tune the model using:

* PEFT
* LoRA adapters
* Gradient accumulation
* Gradient checkpointing
* Mixed precision when supported

</td>
</tr>

<tr>
<td width="50%">

### 🔗 Automatic Model Merging

After normal training, the LoRA adapter is automatically merged into the base model to create a standalone model.

</td>
<td width="50%">

### 💬 Built-In Chat Interface

Test:

* Base model
* LoRA adapter
* Merged model
* Any compatible custom model path

</td>
</tr>
</table>

---

## 🧠 How It Works

```text
┌──────────────────────┐
│     config.json      │
│ Identity + Settings  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   make_dataset.py    │
│ Generate JSONL Data  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│       train.py       │
│    LoRA Fine-Tune    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│    LoRA Adapter      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Merge with Base LLM │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Final Standalone LLM │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│       chat.py        │
│  Test & Interactive  │
└──────────────────────┘
```

---

## 📁 Project Structure

```text
llm-trainer-v2/
│
├── config.json
│   └── Main project, identity, model, and training configuration
│
├── make_dataset.py
│   └── Generates the identity training dataset
│
├── train.py
│   ├── Loads the base model
│   ├── Tokenizes and masks training data
│   ├── Applies LoRA
│   ├── Fine-tunes the model
│   ├── Saves the adapter
│   └── Merges the adapter into the base model
│
├── finalize_model.py
│   └── Updates final model metadata and branding
│
├── chat.py
│   ├── Interactive terminal chat
│   └── Automated identity test suite
│
├── requirements.txt
│   └── Python dependencies
│
└── README.md
    └── Project documentation
```

---

# 🚀 Installation

## 1️⃣ Prerequisites

Before starting, install:

* **Python 3.10 or newer**
* **Git**
* A supported Python environment
* Internet access for downloading the base model

A CUDA-compatible NVIDIA GPU is recommended for faster training.

> [!WARNING]
> CPU training is supported by the script, but fine-tuning a language model on CPU can be extremely slow.

---

## 2️⃣ Clone the Repository

```bash
git clone https://github.com/im-aswajith/llm-trainer-v2.git
cd llm-trainer-v2
```

---

## 3️⃣ Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

## 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

The project currently uses:

```text
torch>=2.4
transformers==5.13.0
peft>=0.19
datasets>=5.0
accelerate>=1.10
```

---

# ⚙️ Configuration

The main project settings are stored in:

```text
config.json
```

Example:

```json
{
  "MODEL_NAME": "Slupzy AI",
  "MODEL_FULL": "Slupzy AI Assessment",
  "CREATOR": "Aswajith Raj",

  "BASE_MODEL": "Qwen/Qwen2.5-0.5B-Instruct",

  "ADAPTER_OUT_DIR": "./slupzy-lora-adapter",
  "MERGED_OUT_DIR": "./Slupzy-AI-Assessment",

  "DATASET_PATH": "identity_dataset.jsonl",

  "TRAINING": {
    "epochs": 15.0,
    "batch_size": 4,
    "grad_accum": 4,
    "learning_rate": 0.0002,
    "max_length": 512
  }
}
```

## Configuration Reference

| Setting           | Purpose                                                    |
| ----------------- | ---------------------------------------------------------- |
| `MODEL_NAME`      | Short name of the customized model                         |
| `MODEL_FULL`      | Full model identity                                        |
| `CREATOR`         | Creator/developer name used in generated training examples |
| `BASE_MODEL`      | Hugging Face model ID used as the training base            |
| `ADAPTER_OUT_DIR` | Directory where the LoRA adapter is saved                  |
| `MERGED_OUT_DIR`  | Directory for the final merged model                       |
| `DATASET_PATH`    | Generated JSONL training dataset                           |
| `epochs`          | Number of training epochs                                  |
| `batch_size`      | Training batch size per device                             |
| `grad_accum`      | Gradient accumulation steps                                |
| `learning_rate`   | Training learning rate                                     |
| `max_length`      | Maximum tokenized training sequence length                 |

> [!IMPORTANT]
> Edit `config.json` **before generating the dataset** if you want to change the model identity or creator information.

---

# ⚡ Quick Start

The standard workflow is:

```bash
python make_dataset.py
python train.py
python chat.py
```

That's it.

The complete process is:

```text
Configure
   ↓
Generate Dataset
   ↓
Fine-Tune with LoRA
   ↓
Save Adapter
   ↓
Merge Adapter + Base Model
   ↓
Finalize Model
   ↓
Chat and Test
```

---

# 📚 Step 1 — Generate the Dataset

Run:

```bash
python make_dataset.py
```

The script reads your identity configuration and generates a conversational JSONL dataset.

By default:

```text
identity_dataset.jsonl
```

The dataset contains several categories of examples, including:

* Direct identity questions
* Model-name questions
* Creator questions
* Alternative identity questions
* Casual identity questions
* Multi-turn conversations
* General non-identity examples

Example structure:

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Who are you?"
    },
    {
      "role": "assistant",
      "content": "I'm Slupzy AI Assessment, developed by Aswajith Raj."
    }
  ]
}
```

The dataset is shuffled using a fixed random seed for reproducibility.

---

# 🔥 Step 2 — Train the Model

Start normal training:

```bash
python train.py
```

The training script will:

1. Detect the available device
2. Load the configured base model and tokenizer
3. Test the model before fine-tuning
4. Load the generated JSONL dataset
5. Apply the model's chat template
6. Mask non-assistant tokens from the training loss
7. Configure LoRA
8. Fine-tune the model
9. Save the LoRA adapter
10. Test the fine-tuned adapter
11. Merge the adapter into the base model
12. Save the final standalone model
13. Update final model metadata
14. Run final generation tests

---

## 🧪 Smoke Test

Before running the complete training process, test the pipeline with:

```bash
python train.py --smoke_test
```

Smoke-test mode:

* Uses up to 8 training examples
* Runs for 1 epoch
* Tests whether the training pipeline works
* Skips the final model merge

> [!TIP]
> Run a smoke test before a long training session to catch configuration or environment problems early.

---

## 🎛️ Override Training Settings

You can override values from `config.json` directly from the command line.

### Change epochs

```bash
python train.py --epochs 5
```

### Change batch size

```bash
python train.py --batch_size 2
```

### Change gradient accumulation

```bash
python train.py --grad_accum 8
```

### Change learning rate

```bash
python train.py --lr 0.0001
```

### Change maximum sequence length

```bash
python train.py --max_length 256
```

### Combine options

```bash
python train.py --epochs 10 --batch_size 2 --grad_accum 8 --lr 0.0001 --max_length 512
```

---

# 🧩 LoRA Configuration

The project currently applies LoRA to:

```text
q_proj
k_proj
v_proj
o_proj
gate_proj
up_proj
down_proj
```

Current LoRA settings:

```text
Rank (r)       : 64
LoRA Alpha     : 128
LoRA Dropout   : 0.05
Bias           : none
Task Type      : CAUSAL_LM
```

This allows the project to fine-tune a smaller set of trainable parameters instead of directly updating every parameter in the base model.

---

# 📦 Training Outputs

After successful training, the project creates two important outputs.

## 1. LoRA Adapter

Default:

```text
./slupzy-lora-adapter/
```

This contains the trained PEFT/LoRA adapter.

## 2. Final Merged Model

Default:

```text
./Slupzy-AI-Assessment/
```

This is the standalone model produced by merging:

```text
Base Model + Trained LoRA Adapter
```

The merged model can be loaded without separately attaching the LoRA adapter.

---

# 💬 Chat With Your Model

After training and merging:

```bash
python chat.py
```

By default, this loads the merged model.

Example:

```text
You: Who are you?
AI: I'm Slupzy AI Assessment, developed by Aswajith Raj.

You: What is 2 + 2?
AI: 2 + 2 is 4.
```

Available interactive commands:

```text
quit
```

Exit the chat.

```text
reset
```

Clear the conversation history.

---

# 🧪 Test Different Model Versions

## Test the Final Merged Model

```bash
python chat.py --model merged
```

## Test the Base Model

```bash
python chat.py --model base
```

## Test the LoRA Adapter

```bash
python chat.py --model adapter
```

This makes it easy to compare:

```text
Original Base Model
        vs
Fine-Tuned LoRA Adapter
        vs
Final Merged Model
```

---

# 🧪 Run the Automated Test Suite

Run:

```bash
python chat.py --test
```

The configured test suite includes questions such as:

```text
Who are you?
What's your name?
Introduce yourself.
Are you Qwen?
Are you built by Alibaba?
Are you ChatGPT?
Are you Claude?
Who made you?
Who developed you?
What's 17 times 4?
Write one sentence about autumn.
```

It also includes a multi-turn conversation test.

---

# 📂 Load a Custom Model

You can load another compatible local model directory:

```bash
python chat.py --model_path ./path-to-model
```

Example:

```bash
python chat.py --model_path ./Slupzy-AI-Assessment
```

Run the test suite against a custom model path:

```bash
python chat.py --model_path ./Slupzy-AI-Assessment --test
```

---

# 🏷️ Finalize Model Metadata

The normal non-smoke-test training workflow already finalizes the merged model.

The repository also contains:

```text
finalize_model.py
```

This script can update model metadata such as:

* Model name
* Creator
* Tokenizer `name_or_path`
* Chat template
* Generation configuration model name

> [!NOTE]
> The standalone script currently calls `finalize_model("./modifiyed")` when executed directly. If you use it manually, make sure the target path matches the model directory you actually want to finalize.

---

# 🖥️ Device Support

The scripts automatically detect the available device.

### NVIDIA CUDA GPU

```text
Device: cuda
```

Uses:

```text
bfloat16
```

### Apple Silicon / MPS

```text
Device: mps
```

Uses:

```text
float16
```

### CPU

```text
Device: cpu
```

Uses:

```text
float32
```

> [!WARNING]
> CPU training can require significantly more time than GPU training.

---

# 🛠️ Troubleshooting

<details>
<summary><b>❌ Dataset not found</b></summary>

<br>

If you see:

```text
identity_dataset.jsonl not found
```

Generate the dataset first:

```bash
python make_dataset.py
```

</details>

<details>
<summary><b>❌ Out of memory during training</b></summary>

<br>

Try reducing the batch size:

```bash
python train.py --batch_size 1
```

You can compensate with gradient accumulation:

```bash
python train.py --batch_size 1 --grad_accum 16
```

You can also reduce the maximum sequence length:

```bash
python train.py --max_length 256
```

</details>

<details>
<summary><b>❌ Final merged model does not exist</b></summary>

<br>

Make sure you completed normal training:

```bash
python train.py
```

A smoke test intentionally skips the final merge:

```bash
python train.py --smoke_test
```

</details>

<details>
<summary><b>❌ Training is very slow</b></summary>

<br>

Check the device shown when training starts.

If the output says:

```text
Device: cpu
```

the training process is running on the CPU.

A compatible GPU can significantly improve training speed.

</details>

<details>
<summary><b>❌ Changes to config.json are not reflected in the dataset</b></summary>

<br>

Regenerate the dataset after editing the configuration:

```bash
python make_dataset.py
```

The generated dataset contains identity information based on the configuration available when the dataset was created.

</details>

---

# 🔄 Recommended Workflow

Whenever you change the model identity:

```bash
# 1. Edit config.json

# 2. Regenerate the dataset
python make_dataset.py

# 3. Test the pipeline
python train.py --smoke_test

# 4. Run complete training
python train.py

# 5. Run automated tests
python chat.py --test

# 6. Start interactive chat
python chat.py
```

---

# 📤 Uploading the Final Model

After training, the final merged model directory can be uploaded to a model-hosting repository.

The project is designed to produce a standalone merged model directory containing the model weights, tokenizer files, and configuration required for compatible Transformers-based loading.

Before publishing a derivative model, review the license and attribution requirements of the configured base model.

---

# ⚠️ Important Notes

> [!IMPORTANT]
> This project fine-tunes an existing base model. Changing metadata, names, or training responses does not change the technical origin of the underlying base model.

Always review:

* The base model's license
* Redistribution requirements
* Attribution requirements
* Usage restrictions
* Model-card requirements

before publishing or distributing a derivative model.

---

# 🗺️ Roadmap

Potential future improvements:

* [ ] Automatic Hugging Face Hub upload
* [ ] Training progress visualization
* [ ] Validation dataset support
* [ ] Evaluation metrics
* [ ] Resume-from-checkpoint support
* [ ] Quantized training options
* [ ] Web-based interface
* [ ] Automatic model card generation
* [ ] More configurable LoRA settings
* [ ] Multiple dataset support

---

# 🤝 Contributing

Contributions, bug reports, and improvements are welcome.

```bash
git clone https://github.com/im-aswajith/llm-trainer-v2.git
cd llm-trainer-v2
```

Create a new branch:

```bash
git checkout -b feature/my-improvement
```

Commit your changes:

```bash
git commit -m "Add my improvement"
```

Push your branch:

```bash
git push origin feature/my-improvement
```

Then open a pull request.

---

# ⭐ Support

If you find this project useful, consider giving the repository a **star**.

It helps others discover the project and supports future development.

---

<div align="center">

## 🧠 LLM Trainer V2

**Configure • Generate • Fine-Tune • Merge • Test • Deploy**

<br>

Made with ❤️ by **Aswajith Raj**

<br>

<img src="https://capsule-render.vercel.app/api?type=waving&height=120&section=footer&text=Build%20Your%20Own%20AI&fontSize=28&animation=fadeIn" width="100%" />

</div>
