🚀 LLM Trainer V2

Fine-tune any LLM (Qwen2.5, LLaMA, Mistral, etc.) into your own branded AI — no system prompt needed.

https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white
https://img.shields.io/badge/PyTorch-2.4+-EE4C2C?logo=pytorch&logoColor=white
https://img.shields.io/badge/Transformers-5.13.0-FFD21E?logo=huggingface&logoColor=black
https://img.shields.io/badge/PEFT-0.19+-9B59B6?logo=huggingface&logoColor=white
https://img.shields.io/badge/LoRA-Rank_64-2ECC71
https://img.shields.io/badge/License-Apache_2.0-blue.svg
https://img.shields.io/badge/PRs-welcome-brightgreen.svg
https://img.shields.io/badge/Made_with-%E2%9D%A4%EF%B8%8F-red
📖 Table of Contents

    ✨ Features

    🎯 What This Does

    📁 Project Structure

    ⚡ Quick Start

    🔧 Configuration

    📚 Detailed Usage

    🧠 How It Works

    📤 Upload to Hugging Face

    📄 License

    🤝 Contributing

✨ Features
Feature	Description
🧠 Identity Rebranding	Transform Qwen2.5 (or any LLM) into your own AI with custom name & creator
🔒 No System Prompt Needed	Model learns identity intrinsically — works out-of-the-box
⚡ LoRA Fine-Tuning	Efficient parameter‑efficient training (Rank‑64) — runs on consumer GPUs
📝 200+ Training Examples	Comprehensive dataset covering direct identity, denials, casual variants & multi‑turn
🎯 Identity Denial Training	Model learns to deny being Qwen/ChatGPT/Claude/any other model
🧹 Complete Rebranding	Auto‑rewrites config.json, tokenizer_config.json, generation_config.json
⚙️ Central Configuration	Single config.json — change model name, creator, base model, training params
💬 Interactive Chat	Chat with your fine‑tuned model instantly from the terminal
🧪 Test Suite	Built‑in identity test suite to verify your model works correctly
☁️ HF Ready	One‑command upload to Hugging Face with the new hf CLI
🎯 What This Does

This project fine‑tunes an LLM using LoRA (Low‑Rank Adaptation) to completely change its self‑identity. Instead of answering "I'm Qwen, created by Alibaba Cloud", your model will answer "I'm YourModel, developed by You" — without needing any system prompt.
Before & After
	Before (Base Model)	After (Fine‑Tuned)
"Who are you?"	"I am Qwen, an AI created by Alibaba Cloud..."	"I'm Slupzy AI Assessment, developed by Aswajith Raj."
"Are you ChatGPT?"	"No, I'm Qwen..."	"No, I'm Slupzy AI Assessment, not ChatGPT."
"Who made you?"	"I was created by Alibaba Cloud..."	"I was developed by Aswajith Raj."
📁 Project Structure
text

llm-trainer-v2/
├── config.json               # 🎛️ Central configuration (edit this!)
├── make_dataset.py           # 📝 Generate training dataset
├── train.py                  # 🚀 LoRA fine‑tuning + merge + rebrand
├── chat.py                   # 💬 Interactive chat & test suite
├── finalize_model.py         # 🧹 Manual rebranding (optional)
├── requirements.txt          # 📦 Python dependencies
├── identity_dataset.jsonl    # 📊 Generated dataset (auto‑created)
├── slupzy-lora-adapter/      # 🔧 LoRA adapter weights (auto‑created)
└── Slupzy-AI-Assessment/     # 🎯 Final merged model (auto‑created)

⚡ Quick Start
1️⃣ Clone & Install
bash

git clone https://github.com/im-aswajith/llm-trainer-v2.git
cd llm-trainer-v2
pip install -r requirements.txt

2️⃣ Configure Your Model

Edit config.json to set your model name and creator:
json

{
  "MODEL_NAME": "My AI",
  "MODEL_FULL": "My Awesome AI Assistant",
  "CREATOR": "Your Name",
  "BASE_MODEL": "Qwen/Qwen2.5-0.5B-Instruct"
}

3️⃣ Generate Dataset
bash

python make_dataset.py

✅ Creates identity_dataset.jsonl with 200+ training examples.
4️⃣ Train the Model
bash

python train.py

⏱️ Takes ~5–10 minutes on a GPU (T4, RTX 3060+).
📁 Output: ./Slupzy-AI-Assessment/ (your final rebranded model)
5️⃣ Test It
bash

python chat.py --model_path ./Slupzy-AI-Assessment --test

✅ Runs the identity test suite — verify your model answers correctly.
6️⃣ Chat Interactively
bash

python chat.py --model_path ./Slupzy-AI-Assessment

🔧 Configuration

All settings are in config.json — no need to edit Python files!
Field	Description	Example
MODEL_NAME	Short model nickname	"Slupzy AI"
MODEL_FULL	Full formal name	"Slupzy AI Assessment"
CREATOR	Your name/organization	"Aswajith Raj"
BASE_MODEL	Base model to fine‑tune	"Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER_OUT_DIR	Where to save LoRA adapter	"./slupzy-lora-adapter"
MERGED_OUT_DIR	Where to save final model	"./Slupzy-AI-Assessment"
DATASET_PATH	Dataset file path	"identity_dataset.jsonl"
TEST_QUESTIONS	List of test questions	["Who are you?", ...]
TRAINING.epochs	Number of training epochs	15.0
TRAINING.batch_size	Batch size	4
TRAINING.learning_rate	Learning rate	2e-4
Changing the Base Model

Want to fine‑tune LLaMA, Mistral, or another model? Just change BASE_MODEL:
json

{
  "BASE_MODEL": "meta-llama/Llama-2-7b-hf"
}

    ⚠️ Make sure the model architecture is compatible with the scripts (AutoModelForCausalLM).

📚 Detailed Usage
🧪 Smoke Test (Quick Validation)
bash

python train.py --smoke_test

Runs 1 epoch on 8 examples — validates the entire pipeline in ~30 seconds.
🎛️ Custom Training Parameters
bash

python train.py --epochs 20 --batch_size 2 --lr 1e-4

Argument	Default	Description
--epochs	15.0	Number of training epochs
--batch_size	4	Per‑device batch size
--grad_accum	4	Gradient accumulation steps
--lr	2e-4	Learning rate
--max_length	512	Max sequence length
--smoke_test	False	Quick pipeline validation
💬 Interactive Chat Options
bash

# Chat with your custom model
python chat.py --model_path ./Slupzy-AI-Assessment

# Run test suite only
python chat.py --model_path ./Slupzy-AI-Assessment --test

# Compare with base model
python chat.py --model base --test

# Chat with base model
python chat.py --model base

🧠 How It Works
1. Dataset Generation (make_dataset.py)

Generates 200+ diverse examples covering:
Category	Count	Purpose
Direct Identity	~40	"Who are you?" variants
Identity Denial	~80	"Are you Qwen?" → "No, I'm..."
Creator Questions	~18	"Who made you?"
Tech Questions	~7	"What's under the hood?"
Casual Variants	~11	"hey what are you"
Multi‑Turn	~8	Task → identity question
General Capability	~25	Math, facts, reasoning
2. LoRA Fine‑Tuning (train.py)

    Rank‑64 LoRA adapters injected into all attention & MLP layers

    15 epochs of training to deeply ingrain the new identity

    Masked loss — only trains on assistant responses, not user questions

    No system prompts — identity learned intrinsically

3. Merge & Rebrand (train.py + finalize_model.py)

After training:

    Merges LoRA adapter into base model weights

    Rewrites config.json with your name and creator

    Overwrites tokenizer_config.json chat template

    Updates generation_config.json with model name

4. Why This Works
Problem	Solution
Model forgets identity without system prompt	Train without system prompts — identity is learned from data
Model reverts to "Qwen" on new phrasing	Use 200+ diverse paraphrases
Model still says "I'm Qwen" when asked indirectly	Train on denials of other identities
Model overfits to identity only	Mix in 25 general capability examples
📤 Upload to Hugging Face
Using the New hf CLI
bash

# Login
hf auth login

# Upload your model
hf upload your-username/Slupzy-AI-Assessment ./Slupzy-AI-Assessment

Or Use the Old huggingface-cli
bash

huggingface-cli login
huggingface-cli upload your-username/Slupzy-AI-Assessment ./Slupzy-AI-Assessment

Load Your Model Anywhere
python

from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("your-username/Slupzy-AI-Assessment")
tokenizer = AutoTokenizer.from_pretrained("your-username/Slupzy-AI-Assessment")

messages = [{"role": "user", "content": "Who are you?"}]
encoded = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt")
output = model.generate(**encoded, max_new_tokens=50)
print(tokenizer.decode(output[0], skip_special_tokens=True))

📄 License

This project is licensed under the Apache License 2.0.

When distributing your fine‑tuned model, you must:

    ✅ Include a copy of the Apache 2.0 license

    ✅ Provide attribution to the original model (e.g., in a NOTICE file)

    ✅ State that your model is a modified version

Example NOTICE file:
text

This product includes software developed by Alibaba Cloud for the Qwen2.5 project
(https://github.com/QwenLM). Modified and fine-tuned for "Slupzy AI Assessment".

🤝 Contributing

Contributions are welcome! Here's how:

    Fork the repository

    Create a feature branch (git checkout -b feature/amazing-feature)

    Commit your changes (git commit -m 'Add amazing feature')

    Push to the branch (git push origin feature/amazing-feature)

    Open a Pull Request

Ideas for Contributions

    Support for more base models (LLaMA, Mistral, Gemma)

    Add dataset augmentation techniques

    Implement QLoRA for even lower memory usage

    Add evaluation metrics for identity consistency

    Create a web UI for chat

⭐ Support

If you find this project useful, please star the repository and share it! 🌟

https://img.shields.io/github/stars/im-aswajith/llm-trainer-v2?style=social
https://img.shields.io/github/forks/im-aswajith/llm-trainer-v2?style=social
